#!/usr/bin/env python3
"""Pixel Art Studio V2: deterministic renderer and GitHub job runner."""
from __future__ import annotations
import argparse, base64, hashlib, json, re, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path
from PIL import Image, ImageDraw

API = "https://api.github.com"
ROOT = Path.home() / ".config" / "pixel-art-studio"
CONFIG = Path(__file__).with_name("config.json")
MAX_SIDE, MAX_FRAMES, MAX_OPS = 512, 60, 10000
SCHEMA = "pixel-art-job/v2"

class JobError(ValueError):
    pass

def slugify(value):
    value = re.sub(r"[^a-zA-Z0-9_-]+", "-", str(value).strip()).strip("-_").lower()
    return value[:64] or "untitled"

def read_config():
    if not CONFIG.exists():
        raise RuntimeError("config.json missing. Run bash setup.sh first.")
    cfg = json.loads(CONFIG.read_text("utf-8"))
    env_file = Path(cfg.get("token_file", str(ROOT / "github.env"))).expanduser()
    if not env_file.exists():
        raise RuntimeError("GitHub credential file missing. Run bash setup.sh.")
    token = ""
    for line in env_file.read_text("utf-8").splitlines():
        if line.startswith("GITHUB_TOKEN="):
            token = line.split("=", 1)[1].strip().strip('"').strip("'")
    if not token:
        raise RuntimeError("GITHUB_TOKEN is empty. Run bash setup.sh.")
    cfg["token"] = token
    cfg.setdefault("owner", "LordAzrath")
    cfg.setdefault("repo", "Gallery")
    cfg["poll_seconds"] = min(2, max(1, int(cfg.get("poll_seconds", 2))))
    return cfg

class GitHub:
    def __init__(self, cfg):
        self.cfg = cfg
        self.repo = cfg["owner"] + "/" + cfg["repo"]
        self.headers = {
            "Authorization": "Bearer " + cfg["token"],
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "Pixel-Art-Studio-V2"
        }
    def request(self, method, path, payload=None):
        url = API + path
        data = None if payload is None else json.dumps(payload).encode()
        req = urllib.request.Request(url, data=data, headers=self.headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=35) as res:
                raw = res.read()
                return json.loads(raw.decode("utf-8")) if raw else {}
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", "replace")[:1200]
            if exc.code == 404:
                return None
            raise RuntimeError("GitHub API " + str(exc.code) + ": " + detail) from exc
    def get_text(self, path):
        q = urllib.parse.quote(path, safe="/")
        item = self.request("GET", "/repos/" + self.repo + "/contents/" + q)
        if not item or item.get("type") != "file":
            return None
        return base64.b64decode(item["content"]).decode("utf-8")
    def put_bytes(self, path, data, message):
        q = urllib.parse.quote(path, safe="/")
        current = self.request("GET", "/repos/" + self.repo + "/contents/" + q)
        if immutable_write_is_noop(current, path, data):
            return
        body = {"message": message, "content": base64.b64encode(data).decode("ascii")}
        if current and current.get("sha"):
            body["sha"] = current["sha"]
        self.request("PUT", "/repos/" + self.repo + "/contents/" + q, body)
    def put_json(self, path, obj, message):
        data = (json.dumps(obj, indent=2, ensure_ascii=False) + "\n").encode()
        self.put_bytes(path, data, message)
    def list_dir(self, path):
        q = urllib.parse.quote(path, safe="/")
        data = self.request("GET", "/repos/" + self.repo + "/contents/" + q)
        return data if isinstance(data, list) else []

IMMUTABLE_PROJECT_PATH = re.compile(
    r"^Projects/[a-z0-9_-]+/(?:revisions/[1-9][0-9]*/[^/]+|source-[1-9][0-9]*\.json)$"
)

def is_immutable_project_path(path):
    """Return true for revision outputs and source jobs, which must never be replaced."""
    return bool(IMMUTABLE_PROJECT_PATH.fullmatch(str(path)))

def immutable_write_is_noop(current, path, data):
    """Allow an identical retry, but fail closed if an immutable target differs."""
    if not is_immutable_project_path(path) or not current or not current.get("sha"):
        return False
    encoded = current.get("content")
    if not encoded or current.get("encoding") != "base64":
        raise JobError("Cannot verify existing immutable project file; refusing to overwrite: " + path)
    existing = base64.b64decode(re.sub(r"\s+", "", encoded))
    if existing == data:
        return True
    raise JobError("Refusing to overwrite existing immutable project file: " + path)

def preflight_immutable_targets(gh, targets):
    """Check every immutable destination before the first revision upload."""
    for path, data in targets:
        if not is_immutable_project_path(path):
            continue
        q = urllib.parse.quote(path, safe="/")
        current = gh.request("GET", "/repos/" + gh.repo + "/contents/" + q)
        immutable_write_is_noop(current, path, data)


def resolve_color(value, palette):
    if isinstance(value, str) and value.startswith("$"):
        value = palette.get(value[1:])
    if not isinstance(value, str) or not re.fullmatch(r"#[0-9a-fA-F]{6}", value):
        raise JobError("Invalid colour: " + repr(value))
    return value

def validate_job(job):
    if not isinstance(job, dict) or job.get("schema") != SCHEMA:
        raise JobError("schema must be " + SCHEMA)
    jid = job.get("job_id")
    if not isinstance(jid, str) or not re.fullmatch(r"[a-zA-Z0-9_-]{1,80}", jid):
        raise JobError("job_id must contain 1-80 letters, numbers, _ or -")
    if not isinstance(job.get("project"), str) or not job["project"].strip():
        raise JobError("project name is required")
    canvas = job.get("canvas") or {}
    w, h = canvas.get("width"), canvas.get("height")
    if type(w) is not int or type(h) is not int or not (1 <= w <= MAX_SIDE and 1 <= h <= MAX_SIDE):
        raise JobError("canvas width/height must be integers from 1 to 512")
    palette = job.get("palette") or {}
    if not isinstance(palette, dict) or len(palette) > 128:
        raise JobError("palette must be an object with at most 128 colours")
    for c in palette.values():
        resolve_color(c, {})
    frames = job.get("frames")
    if not isinstance(frames, list) or not (1 <= len(frames) <= MAX_FRAMES):
        raise JobError("frames must contain 1-60 frames")
    for frame in frames:
        if not isinstance(frame, dict) or not isinstance(frame.get("layers"), list) or not frame["layers"]:
            raise JobError("each frame needs at least one layer")
        total = 0
        for layer in frame["layers"]:
            if not isinstance(layer, dict):
                raise JobError("layer must be an object")
            ops = layer.get("operations", [])
            if not isinstance(ops, list):
                raise JobError("layer operations must be a list")
            total += len(ops)
            if total > MAX_OPS:
                raise JobError("frame exceeds 10,000 operations")
            opacity = layer.get("opacity", 255)
            if type(opacity) is not int or not (0 <= opacity <= 255):
                raise JobError("layer opacity must be 0-255")
            for op in ops:
                if not isinstance(op, dict) or op.get("op") not in {"pixel","line","rect","ellipse","polygon","flood_fill"}:
                    raise JobError("unsupported drawing operation")
                resolve_color(op.get("color"), palette)
                if op["op"] == "polygon":
                    pts = op.get("points")
                    if not isinstance(pts, list) or len(pts) < 3 or len(pts) > 256:
                        raise JobError("polygon needs 3-256 points")
                    coords = [v for p in pts if isinstance(p, list) and len(p) == 2 for v in p]
                    if len(coords) != len(pts) * 2:
                        raise JobError("polygon points must be [x,y] pairs")
                elif op["op"] in ("pixel", "flood_fill"):
                    coords = [op.get("x"), op.get("y")]
                else:
                    keys = ("x1","y1","x2","y2")
                    coords = [op.get(k) for k in keys]
                if any(type(v) is not int or abs(v) > MAX_SIDE * 2 for v in coords):
                    raise JobError("coordinates must be bounded integers")
                width = op.get("width", 1)
                if type(width) is not int or not (1 <= width <= 32):
                    raise JobError("stroke width must be 1-32")
    duration = job.get("animation", {}).get("frame_duration_ms", 150)
    if type(duration) is not int or not (20 <= duration <= 5000):
        raise JobError("frame_duration_ms must be 20-5000")
    return job

def flood_fill(image, x, y, color):
    pixels = image.load()
    target = pixels[x, y]
    replacement = Image.new(image.mode, (1,1), color).getpixel((0,0))
    if target == replacement:
        return
    stack = [(x,y)]
    while stack:
        px, py = stack.pop()
        if not (0 <= px < image.width and 0 <= py < image.height):
            continue
        if pixels[px,py] != target:
            continue
        pixels[px,py] = replacement
        stack.extend(((px+1,py),(px-1,py),(px,py+1),(px,py-1)))

def draw_operation(draw, image, op, palette):
    color = resolve_color(op["color"], palette)
    kind = op["op"]
    if kind in ("pixel", "flood_fill"):
        x, y = op["x"], op["y"]
        if not (0 <= x < image.width and 0 <= y < image.height):
            raise JobError("pixel/flood-fill coordinate outside canvas")
        if kind == "pixel":
            draw.point((x,y), fill=color)
        else:
            flood_fill(image, x, y, color)
    elif kind == "line":
        draw.line((op["x1"],op["y1"],op["x2"],op["y2"]), fill=color, width=op.get("width",1))
    elif kind in ("rect", "ellipse"):
        box = (op["x1"],op["y1"],op["x2"],op["y2"])
        fn = draw.rectangle if kind == "rect" else draw.ellipse
        if op.get("fill", False):
            fn(box, fill=color)
        else:
            fn(box, outline=color, width=op.get("width",1))
    elif kind == "polygon":
        pts = [tuple(p) for p in op["points"]]
        if op.get("fill", False):
            draw.polygon(pts, fill=color)
        else:
            draw.line(pts + [pts[0]], fill=color, width=op.get("width",1))

def render_job(job, output_dir):
    validate_job(job)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    w, h = job["canvas"]["width"], job["canvas"]["height"]
    bg = resolve_color(job["canvas"].get("background", "#000000"), job.get("palette",{}))
    rendered = []
    for index, frame in enumerate(job["frames"]):
        composite = Image.new("RGBA", (w,h), bg)
        for layer in frame["layers"]:
            if layer.get("visible", True) is False:
                continue
            layer_img = Image.new("RGBA", (w,h), (0,0,0,0))
            draw = ImageDraw.Draw(layer_img)
            for op in layer.get("operations", []):
                draw_operation(draw, layer_img, op, job.get("palette",{}))
            opacity = layer.get("opacity", 255)
            if opacity != 255:
                alpha = layer_img.getchannel("A").point(lambda a: a * opacity // 255)
                layer_img.putalpha(alpha)
            composite.alpha_composite(layer_img)
        img = composite.convert("RGBA")
        rendered.append(img)
        frame_name = slugify(frame.get("name", "frame-" + str(index+1)))
        img.save(output_dir / ("frame-" + str(index+1).zfill(3) + "-" + frame_name + ".png"))
    rendered[0].save(output_dir / "preview.png")
    sheet = Image.new("RGBA", (w * len(rendered), h), (0,0,0,0))
    for i, img in enumerate(rendered):
        sheet.alpha_composite(img, (i*w,0))
    sheet.save(output_dir / "spritesheet.png")
    if len(rendered) > 1:
        rendered[0].save(output_dir / "animation.gif", save_all=True,
                          append_images=rendered[1:], duration=job.get("animation",{}).get("frame_duration_ms",150),
                          loop=0, disposal=2)
    return {"width":w,"height":h,"frames":len(rendered),"files":[p.name for p in sorted(output_dir.iterdir())]}

def process_one(gh, job):
    validate_job(job)
    jid = job["job_id"]
    project_slug = slugify(job["project"])
    revision = job.get("revision", 1)
    if type(revision) is not int or not (1 <= revision <= 999999):
        raise JobError("revision must be an integer from 1 to 999999")
    fingerprint = hashlib.sha256(json.dumps(job, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()[:12]
    local = ROOT / "work" / (jid + "-" + fingerprint)
    result = render_job(job, local)
    base = "Projects/" + project_slug + "/revisions/" + str(revision)
    outputs = [(base + "/" + file.name, file.read_bytes()) for file in sorted(local.iterdir()) if file.is_file()]
    source_path = "Projects/" + project_slug + "/source-" + str(revision) + ".json"
    source_data = (json.dumps(job, indent=2, ensure_ascii=False) + "\n").encode()
    preflight_immutable_targets(gh, outputs + [(source_path, source_data)])
    for path, data in outputs:
        gh.put_bytes(path, data, "Pixel Art V2: " + jid + " " + Path(path).name)
    gh.put_bytes(source_path, source_data, "Pixel Art V2: save source job " + jid)
    status = {"schema":"pixel-art-status/v2","job_id":jid,"state":"completed",
              "project":job["project"],"revision":revision,"output":base,"render":result,
              "completed_at":time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    gh.put_json("Inbox/status/" + jid + ".json", status, "Pixel Art V2: completed " + jid)
    # Maintain a compact index for gallery browsing and project discovery.
    index_path = "Manifest/project-index.json"
    try:
        index = json.loads(gh.get_text(index_path) or '{"schema":"pixel-art-project-index/v2","projects":[]}')
    except json.JSONDecodeError:
        index = {"schema":"pixel-art-project-index/v2","projects":[]}
    projects = index.setdefault("projects", [])
    entry = {"slug":project_slug,"name":job["project"],"last_job":jid,
             "last_revision":revision,"output":base,
             "updated_at":status["completed_at"]}
    projects[:] = [p for p in projects if p.get("slug") != project_slug]
    projects.append(entry)
    gh.put_json(index_path, index, "Pixel Art V2: update project index")
    return status

def process_queue(gh, once=False):
    while True:
        for item in gh.list_dir("Inbox/jobs"):
            if item.get("type") != "file" or not item.get("name","").endswith(".json"):
                continue
            name = item["name"]
            try:
                raw = gh.get_text("Inbox/jobs/" + name)
                if not raw:
                    continue
                job = json.loads(raw)
                jid = job.get("job_id", Path(name).stem)
                existing = gh.get_text("Inbox/status/" + str(jid) + ".json")
                if existing:
                    try:
                        if json.loads(existing).get("state") in {"completed","rejected"}:
                            continue
                    except json.JSONDecodeError:
                        pass
                status = process_one(gh, job)
                print("Completed", status["job_id"], "->", status["output"], flush=True)
            except Exception as exc:
                jid = slugify(Path(name).stem)
                status = {"schema":"pixel-art-status/v2","job_id":jid,"state":"rejected",
                          "error":str(exc)[:1000],
                          "completed_at":time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
                try:
                    gh.put_json("Inbox/status/" + jid + ".json", status, "Pixel Art V2: rejected " + jid)
                except Exception as write_exc:
                    print("Could not publish failure status:", write_exc, file=sys.stderr)
                print("Rejected", name, ":", exc, file=sys.stderr, flush=True)
        if once:
            return
        time.sleep(max(1, int(gh.cfg.get("poll_seconds",2))))

def main():
    parser = argparse.ArgumentParser(description="Pixel Art Studio V2")
    parser.add_argument("--once", action="store_true", help="process current GitHub inbox once")
    parser.add_argument("--validate", help="validate a local JSON job")
    parser.add_argument("--render", help="render a local JSON job to --output")
    parser.add_argument("--output", default="preview-output")
    args = parser.parse_args()
    if args.validate or args.render:
        path = args.validate or args.render
        job = json.loads(Path(path).read_text("utf-8"))
        validate_job(job)
        if args.render:
            print(json.dumps(render_job(job,args.output),indent=2))
        else:
            print("Valid:", job["job_id"])
        return
    cfg = read_config()
    gh = GitHub(cfg)
    print("Pixel Art Studio V2 —", gh.repo, "— polling every", cfg["poll_seconds"], "seconds", flush=True)
    try:
        process_queue(gh, once=args.once)
    except KeyboardInterrupt:
        print("\nStopped.", flush=True)

if __name__ == "__main__":
    main()
