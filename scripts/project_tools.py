#!/usr/bin/env python3
"""Safe project setup, references, asset review, preflight and export tools."""
from __future__ import annotations
import argparse, json, re, shutil, sys, zipfile
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
PROJECTS = ROOT / "Projects"
CATALOG = ROOT / "Manifest" / "asset-catalog.json"
STATUSES = {"draft", "approved", "archived", "unreviewed"}

def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.strip().lower()).strip("-")
    if not slug or len(slug) > 64:
        raise ValueError("Project slug must contain 1–64 letters/numbers separated by hyphens.")
    return slug

def read_json(path: Path, default=None):
    if not path.exists(): return default
    return json.loads(path.read_text("utf-8"))

def atomic_json(path: Path, data: dict):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", "utf-8")
    temp.replace(path)

def init_project(name: str, slug: str = "", description: str = "", root: Path = ROOT) -> Path:
    if not name.strip(): raise ValueError("Project name cannot be empty.")
    slug = slugify(slug or name)
    folder = root / "Projects" / slug
    folder.mkdir(parents=True, exist_ok=True)
    metadata_path = folder / "project.json"
    if metadata_path.exists():
        existing = read_json(metadata_path, {})
        if not isinstance(existing, dict):
            raise ValueError(f"Invalid project metadata: {metadata_path}")
        if existing.get("name") != name.strip():
            raise FileExistsError(f"{metadata_path} already belongs to {existing.get('name')!r}; refusing to replace it.")
    else:
        atomic_json(metadata_path, {
            "schema": "pixel-art-project/v1", "name": name.strip(), "slug": slug,
            "description": description.strip(), "created_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
            "references_file": "REFERENCES.md", "review_file": "asset-review.json"
        })
    revisions = folder / "revisions"
    revisions.mkdir(exist_ok=True)
    references = folder / "REFERENCES.md"
    if not references.exists():
        references.write_text(
            f"# {name.strip()} — project references\n\n"
            "Keep this file specific to this project's visual direction. Record references as research/inspiration, "
            "not as permission to copy protected artwork. Preserve source URLs and note what is being referenced.\n\n"
            "## Visual direction\n\n_Add the project's visual goals, constraints and original interpretation._\n\n"
            "## Reference log\n\n"
            "| Added (UTC) | Type | Title | URL | Notes / intended use |\n"
            "|---|---|---|---|---|\n", "utf-8")
    return folder

def add_reference(slug: str, title: str, url: str, kind: str = "visual", notes: str = "", root: Path = ROOT):
    folder = root / "Projects" / slugify(slug)
    ref_file = folder / "REFERENCES.md"
    if not folder.is_dir(): raise FileNotFoundError(f"Project does not exist: {folder}")
    if not ref_file.is_file():
        project_meta = read_json(folder / "project.json", {})
        project_name = project_meta.get("name") or folder.name.replace("-", " ").title()
        ref_file.write_text(
            f"# {project_name} — project references\n\n"
            "Project-specific visual inspiration, technical sources and design decisions. "
            "References are not permission to copy protected artwork.\n\n"
            "## Visual direction\n\n_Add the project's goals and original interpretation._\n\n"
            "## Reference log\n\n"
            "| Added (UTC) | Type | Title | URL | Notes / intended use |\n"
            "|---|---|---|---|---|\n", "utf-8")
    parsed = urlparse(url)
    if parsed.scheme not in {"https", "http"} or not parsed.netloc:
        raise ValueError("Reference URL must be an absolute HTTP(S) URL.")
    clean = lambda s: str(s).replace("|", r"\|").replace("\n", " ").strip()
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    with ref_file.open("a", encoding="utf-8") as stream:
        stream.write(f"| {stamp} | {clean(kind)} | {clean(title)} | {clean(url)} | {clean(notes)} |\n")

def review_asset(asset_id: str, status: str, note: str = "", root: Path = ROOT):
    if status not in STATUSES: raise ValueError(f"Status must be one of: {', '.join(sorted(STATUSES))}")
    catalog = read_json(root / "Manifest" / "asset-catalog.json")
    if not isinstance(catalog, dict): raise FileNotFoundError("Asset catalogue missing. Run Index first.")
    matches = [a for a in catalog.get("assets", []) if a.get("asset_id") == asset_id]
    if len(matches) != 1: raise KeyError(f"Expected one asset with ID {asset_id}; found {len(matches)}.")
    asset = matches[0]
    project_slug = slugify(str(asset.get("project_slug", "")))
    project = (root / "Projects" / project_slug).resolve()
    projects_root = (root / "Projects").resolve()
    path = (root / asset["path"]).resolve()
    if (projects_root not in project.parents or project not in path.parents
            or root.resolve() not in path.parents or not path.is_file()):
        raise ValueError("Asset path must resolve to an existing file inside its own project folder.")
    review_path = project / "asset-review.json"
    data = read_json(review_path, {"schema": "pixel-art-review/v1", "assets": {}})
    if data.get("schema") != "pixel-art-review/v1" or not isinstance(data.get("assets"), dict):
        raise ValueError(f"Invalid review file: {review_path}")
    data["assets"][asset["path"]] = {
        "status": status, "note": note.strip(),
        "reviewed_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    }
    atomic_json(review_path, data)

def preflight(project_slug: str = "", root: Path = ROOT) -> list[str]:
    errors, warnings = [], []
    projects_root = root / "Projects"
    folders = [projects_root / slugify(project_slug)] if project_slug else sorted(p for p in projects_root.iterdir() if p.is_dir())
    try:
        from PIL import Image
    except ImportError:
        return ["ERROR: Pillow is unavailable; install project dependencies before preflight."]
    for folder in folders:
        if not folder.is_dir():
            errors.append(f"ERROR: project folder missing: {folder.name}")
            continue
        meta_path = folder / "project.json"
        if meta_path.exists():
            try:
                meta = read_json(meta_path)
                if meta.get("schema") != "pixel-art-project/v1" or not meta.get("name"):
                    errors.append(f"ERROR: {folder.name}: invalid project.json")
            except (OSError, ValueError, AttributeError):
                errors.append(f"ERROR: {folder.name}: unreadable project.json")
        else:
            warnings.append(f"WARN: {folder.name}: legacy project has no project.json")
        if not (folder / "REFERENCES.md").is_file():
            warnings.append(f"WARN: {folder.name}: no REFERENCES.md")
        for path in sorted(folder.rglob("*")):
            if not path.is_file() or path.suffix.lower() not in {".png", ".gif", ".webp", ".jpg", ".jpeg"}:
                continue
            try:
                with Image.open(path) as image:
                    image.verify()
                with Image.open(path) as image:
                    width, height = image.size
                    frames = int(getattr(image, "n_frames", 1))
                    if width < 1 or height < 1:
                        errors.append(f"ERROR: {path.relative_to(root)}: invalid dimensions")
                    if frames < 1: errors.append(f"ERROR: {path.relative_to(root)}: no frames")
                    for frame_index in range(frames):
                        image.seek(frame_index)
                        image.load()
                        if image.size != (width, height):
                            errors.append(f"ERROR: {path.relative_to(root)}: frame {frame_index} dimensions differ")
            except Exception as exc:
                errors.append(f"ERROR: {path.relative_to(root)}: unreadable image ({exc})")
    return errors + warnings + ([f"PASS: inspected {len(folders)} project(s)."] if not errors else [])

def export_assets(asset_ids: list[str], project_slug: str = "", query: str = "", root: Path = ROOT, output: Path | None = None) -> Path:
    catalog = read_json(root / "Manifest" / "asset-catalog.json")
    if not isinstance(catalog, dict): raise FileNotFoundError("Asset catalogue missing. Run Index first.")
    selected = catalog.get("assets", [])
    if project_slug: selected = [a for a in selected if a.get("project_slug") == slugify(project_slug)]
    if query:
        words = query.lower().split()
        selected = [a for a in selected if all(w in (a.get("name","") + " " + a.get("path","") + " " + " ".join(a.get("tags",[]))).lower() for w in words)]
    if asset_ids:
        wanted = set(asset_ids)
        selected = [a for a in selected if a.get("asset_id") in wanted]
        missing = wanted - {a.get("asset_id") for a in selected}
        if missing: raise KeyError("Unknown asset IDs: " + ", ".join(sorted(missing)))
    if not selected: raise ValueError("No assets matched the export selection.")
    output_root = output or (root / "Exports")
    output_root.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S-%f")
    staging = output_root / f"pixel-art-export-{stamp}"
    staging.mkdir()
    archive = output_root / f"pixel-art-export-{stamp}.zip"
    try:
        used = set()
        exported = []
        projects_root = (root / "Projects").resolve()
        for asset in selected:
            source = (root / asset["path"]).resolve()
            if projects_root not in source.parents or not source.is_file():
                raise FileNotFoundError(f"Missing or unsafe project asset path: {asset['path']}")
            name = Path(asset.get("recommended_export_name") or source.name).name
            if name in used:
                name = f"{asset['asset_id']}_{name}"
            if name in used:
                raise ValueError(f"Export filename collision: {name}")
            used.add(name)
            shutil.copy2(source, staging / name)
            exported.append({"asset_id": asset["asset_id"], "name": asset["name"],
                             "source_path": asset["path"], "export_name": name})
        manifest = {"schema":"pixel-art-export/v1","created_at":stamp,
                    "asset_count":len(exported), "assets":exported}
        atomic_json(staging / "export-manifest.json", manifest)
        with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as zf:
            for path in sorted(staging.iterdir()):
                zf.write(path, path.name)
        return archive
    except Exception:
        archive.unlink(missing_ok=True)
        raise
    finally:
        shutil.rmtree(staging, ignore_errors=True)

def main(argv=None):
    parser = argparse.ArgumentParser(description="Pixel Art Studio V6 project tools")
    sub = parser.add_subparsers(dest="command", required=True)
    new = sub.add_parser("new", help="create a project scaffold")
    new.add_argument("--name", required=True); new.add_argument("--slug", default=""); new.add_argument("--description", default="")
    ref = sub.add_parser("reference", help="add a project reference")
    ref.add_argument("--project", required=True); ref.add_argument("--title", required=True); ref.add_argument("--url", required=True); ref.add_argument("--type", default="visual"); ref.add_argument("--notes", default="")
    review = sub.add_parser("review", help="set an asset's review status")
    review.add_argument("asset_id"); review.add_argument("status", choices=sorted(STATUSES)); review.add_argument("--note", default="")
    pf = sub.add_parser("preflight", help="check project metadata and image integrity")
    pf.add_argument("--project", default="")
    export = sub.add_parser("export", help="package selected catalogue assets as ZIP")
    export.add_argument("--asset", action="append", default=[]); export.add_argument("--project", default=""); export.add_argument("--query", default="")
    args = parser.parse_args(argv)
    try:
        if args.command == "new":
            folder = init_project(args.name, args.slug, args.description)
            print(f"Created project scaffold: {folder.relative_to(ROOT)}")
            print("Added project.json, REFERENCES.md and revisions/. No existing files were changed.")
        elif args.command == "reference":
            add_reference(args.project, args.title, args.url, args.type, args.notes)
            print(f"Added reference to Projects/{args.project}/REFERENCES.md")
        elif args.command == "review":
            review_asset(args.asset_id, args.status, args.note)
            print(f"Updated review status for {args.asset_id}: {args.status}. Run Index to refresh Search.")
        elif args.command == "preflight":
            results = preflight(args.project)
            print("\n".join(results) if results else "PASS: no project assets found.")
            return 1 if any(line.startswith("ERROR:") for line in results) else 0
        elif args.command == "export":
            archive = export_assets(args.asset, args.project, args.query)
            print(f"Exported ZIP: {archive.relative_to(ROOT)}")
        return 0
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        print(f"Project tools error: {exc}", file=sys.stderr); return 2

if __name__ == "__main__":
    raise SystemExit(main())
