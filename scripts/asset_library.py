#!/usr/bin/env python3
"""Build and search a deterministic catalogue of Pixel Art Studio exports."""
from __future__ import annotations
import argparse, hashlib, json, re, sys
from datetime import datetime, timezone
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
CATALOG_PATH = ROOT / "Manifest" / "asset-catalog.json"
IMAGE_SUFFIXES = {".png", ".gif", ".webp", ".jpg", ".jpeg"}

def slugify(value: str) -> str:
    value = re.sub(r"[^a-zA-Z0-9]+", "-", str(value).strip()).strip("-").lower()
    return value or "untitled"

def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

@lru_cache(maxsize=2048)
def load_source(project_dir: Path, revision: int) -> dict:
    source = project_dir / f"source-{revision}.json"
    if not source.is_file():
        return {}
    try:
        value = json.loads(source.read_text("utf-8"))
        return value if isinstance(value, dict) else {}
    except (OSError, json.JSONDecodeError):
        return {}

def image_info(path: Path) -> dict:
    info = {"width": None, "height": None, "frames": None, "format": path.suffix.lstrip(".").upper()}
    try:
        from PIL import Image
        with Image.open(path) as image:
            info.update({"width": image.width, "height": image.height,
                         "frames": int(getattr(image, "n_frames", 1)),
                         "format": image.format or info["format"]})
    except Exception as exc:
        info["inspection_error"] = str(exc)[:180]
    return info

def role_for(path: Path) -> str:
    name = path.name.lower()
    if name == "preview.png": return "preview"
    if name == "spritesheet.png": return "spritesheet"
    if name == "animation.gif": return "animation"
    if name.startswith("frame-"): return "frame"
    return "image"

def frame_name_from_path(path: Path) -> str:
    match = re.match(r"frame-\d+-(.+)\.[^.]+$", path.name, re.I)
    return match.group(1).replace("-", " ").strip() if match else ""

def build_asset_record(path: Path, project_dir: Path, project_slug: str, root: Path = ROOT) -> dict:
    relative = path.relative_to(root).as_posix()
    revision_match = re.search(r"/revisions/(\d+)/", relative)
    revision = int(revision_match.group(1)) if revision_match else None
    source = load_source(project_dir, revision) if revision is not None else {}
    project_meta = {}
    try:
        project_meta = json.loads((project_dir / "project.json").read_text("utf-8")) if (project_dir / "project.json").is_file() else {}
    except (OSError, json.JSONDecodeError):
        project_meta = {}
    if not isinstance(project_meta, dict):
        project_meta = {}
    project_name = str(source.get("project") or project_meta.get("name") or project_slug.replace("-", " ").title())
    frame_name = frame_name_from_path(path)
    role = role_for(path)
    asset_label = frame_name or ("Animation" if role == "animation" else role.title())
    metadata = source.get("metadata") if isinstance(source.get("metadata"), dict) else {}
    tags = set()
    for value in (source.get("tags", []), metadata.get("tags", [])):
        if isinstance(value, list):
            tags.update(slugify(tag) for tag in value if str(tag).strip())
    tags.update(part for part in project_slug.split("-") if part)
    tags.update(part for part in slugify(asset_label).split("-") if part)
    asset_type = str(metadata.get("asset_type") or source.get("asset_type") or "")
    status = str(metadata.get("status") or source.get("status") or "unreviewed").strip().lower()
    iteration = metadata.get("iteration") if type(metadata.get("iteration")) is int else None
    mode = str(metadata.get("mode") or "").strip().lower()
    if asset_type: tags.add(slugify(asset_type))
    palette = source.get("palette") if isinstance(source.get("palette"), dict) else {}
    colors = sorted({str(value).upper() for value in palette.values()
                     if isinstance(value, str) and re.fullmatch(r"#[0-9a-fA-F]{6}", value)})
    digest = sha256_file(path)
    stable_key = f"{project_slug}:{revision or 0}:{role}:{path.name}"
    asset_id = hashlib.sha1(stable_key.encode("utf-8")).hexdigest()[:12]
    extension = path.suffix.lower()
    recommended_name = f"{slugify(project_slug)}_{slugify(asset_label)}_{role}_r{revision or 0:02d}{extension}"
    record = {
        "asset_id": asset_id, "name": f"{project_name} — {asset_label}",
        "project": project_name, "project_slug": project_slug, "revision": revision,
        "role": role, "asset_type": asset_type or None, "status": status,
        "iteration": iteration, "mode": mode or None, "tags": sorted(tags),
        "path": relative, "recommended_export_name": recommended_name,
        "bytes": path.stat().st_size, "sha256": digest, "palette": colors,
    }
    review_path = project_dir / "asset-review.json"
    try:
        review_data = json.loads(review_path.read_text("utf-8")) if review_path.is_file() else {}
        review = review_data.get("assets", {}).get(relative, {})
        if isinstance(review, dict):
            record["status"] = str(review.get("status") or record["status"]).lower()
            record["review_note"] = str(review.get("note") or "")
            record["reviewed_at"] = review.get("reviewed_at")
    except (OSError, json.JSONDecodeError, AttributeError):
        record["review_warning"] = "Could not read asset-review.json"
    record.update(image_info(path))
    return record

def build_catalog(root: Path = ROOT) -> dict:
    root = root.resolve()
    projects_root = root / "Projects"
    assets = []
    if projects_root.is_dir():
        for path in sorted(projects_root.rglob("*")):
            if not path.is_file() or path.suffix.lower() not in IMAGE_SUFFIXES:
                continue
            try:
                relative = path.relative_to(projects_root)
                project_slug = relative.parts[0]
                project_dir = projects_root / project_slug
                assets.append(build_asset_record(path, project_dir, project_slug, root))
            except (OSError, ValueError, IndexError):
                continue
    by_hash = {}
    for asset in assets:
        by_hash.setdefault(asset["sha256"], []).append(asset["path"])
    duplicates = [{"sha256": digest, "paths": paths}
                  for digest, paths in sorted(by_hash.items()) if len(paths) > 1]
    return {
        "schema": "pixel-art-asset-catalog/v1",
        "generated_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
        "asset_count": len(assets),
        "project_count": len({asset["project_slug"] for asset in assets}),
        "duplicate_groups": len(duplicates), "assets": assets, "duplicates": duplicates,
    }

def load_catalog(path: Path = CATALOG_PATH) -> dict:
    if not path.is_file():
        raise FileNotFoundError(f"Asset catalogue not found: {path}. Run Index first.")
    data = json.loads(path.read_text("utf-8"))
    if data.get("schema") != "pixel-art-asset-catalog/v1" or not isinstance(data.get("assets"), list):
        raise ValueError("Unsupported or invalid asset catalogue")
    return data

def search_assets(catalog: dict, query: str = "", project: str = "", tag: str = "",
                  role: str = "", asset_type: str = "", status: str = "") -> list:
    terms = [term.lower() for term in re.findall(r"[\w-]+", query) if term]
    matches = []
    for asset in catalog.get("assets", []):
        haystack = " ".join([asset.get("name", ""), asset.get("project", ""),
            asset.get("project_slug", ""), asset.get("role", ""), asset.get("asset_type") or "",
            " ".join(asset.get("tags", [])), asset.get("path", ""),
            " ".join(asset.get("palette", [])), str(asset.get("width") or ""),
            str(asset.get("height") or ""), str(asset.get("width") or "") + "x" + str(asset.get("height") or "")]).lower()
        if terms and not all(term in haystack for term in terms): continue
        if project and project.lower() not in (asset.get("project_slug", "") + " " + asset.get("project", "")).lower(): continue
        if tag and tag.lower() not in asset.get("tags", []): continue
        if role and role.lower() != asset.get("role", "").lower(): continue
        if asset_type and asset_type.lower() not in (asset.get("asset_type") or "").lower(): continue
        if status and status.lower() != asset.get("status", "unreviewed").lower(): continue
        matches.append(asset)
    return matches

def print_results(items: list, as_json: bool = False) -> None:
    if as_json:
        print(json.dumps(items, indent=2, ensure_ascii=False)); return
    if not items:
        print("No matching assets."); return
    for item in items:
        dimensions = f"{item.get('width') or '?'}x{item.get('height') or '?'}"
        revision = f"r{item['revision']}" if item.get("revision") is not None else "unversioned"
        print(f"{item['asset_id']}  {item['name']}  [{item['role']}, {dimensions}, {revision}]")
        print(f"  {item['path']}")

def publish_catalog(catalog: dict) -> None:
    import pixel_art_v2
    config = pixel_art_v2.read_config()
    github = pixel_art_v2.GitHub(config)
    github.put_json("Manifest/asset-catalog.json", catalog, "Pixel Art Studio V5: update asset catalogue")
    remote = github.get_text("Manifest/asset-catalog.json")
    if not remote or json.loads(remote) != catalog:
        raise RuntimeError("Published catalogue could not be verified by read-back")
    print("Published and verified Manifest/asset-catalog.json in the configured Gallery repository.")

def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Pixel Art Studio V5 asset library")
    sub = parser.add_subparsers(dest="command", required=True)
    index = sub.add_parser("index", help="scan Projects and rebuild the asset catalogue")
    index.add_argument("--local-only", action="store_true", help="build locally without publishing")
    search = sub.add_parser("search", help="search the local asset catalogue")
    search.add_argument("query", nargs="*", help="words to search across names, projects, tags, paths and palettes")
    search.add_argument("--project", default="")
    search.add_argument("--tag", default="")
    search.add_argument("--role", default="")
    search.add_argument("--type", dest="asset_type", default="")
    search.add_argument("--status", default="", help="filter by draft, approved, archived or unreviewed")
    search.add_argument("--json", action="store_true")
    show = sub.add_parser("show", help="show one asset by its ID")
    show.add_argument("asset_id")
    sub.add_parser("stats", help="show catalogue totals and duplicate groups")
    args = parser.parse_args(argv)
    try:
        if args.command == "index":
            catalog = build_catalog()
            CATALOG_PATH.parent.mkdir(parents=True, exist_ok=True)
            temp = CATALOG_PATH.with_suffix(".json.tmp")
            temp.write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", "utf-8")
            temp.replace(CATALOG_PATH)
            print(f"Indexed {catalog['asset_count']} images across {catalog['project_count']} projects.")
            print(f"Duplicate groups: {catalog['duplicate_groups']}. Catalogue: {CATALOG_PATH.relative_to(ROOT)}")
            if not args.local_only: publish_catalog(catalog)
        elif args.command == "search":
            catalog = load_catalog()
            items = search_assets(catalog, " ".join(args.query), args.project, args.tag, args.role, args.asset_type, args.status)
            print_results(items, args.json)
            print(f"Matches: {len(items)}", file=sys.stderr)
        elif args.command == "show":
            catalog = load_catalog()
            found = [item for item in catalog["assets"] if item["asset_id"] == args.asset_id]
            print_results(found, True)
            if not found: return 1
        elif args.command == "stats":
            catalog = load_catalog()
            print(f"Assets: {catalog['asset_count']}\nProjects: {catalog['project_count']}\nDuplicate groups: {catalog['duplicate_groups']}\nGenerated: {catalog['generated_at']}")
        return 0
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"Asset library error: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
