#!/usr/bin/env python3
"""Pixel Art Studio V3: V2-compatible renderer with strict local/remote image verification."""
import argparse, base64, hashlib, re, sys
from pathlib import Path
from PIL import Image
import pixel_art_v2 as core

def verified_put_bytes(self, path, data, message):
    q = core.urllib.parse.quote(path, safe='/')
    current = self.request('GET', '/repos/' + self.repo + '/contents/' + q)
    body = {'message': message, 'content': base64.b64encode(data).decode('ascii')}
    if current and current.get('sha'): body['sha'] = current['sha']
    self.request('PUT', '/repos/' + self.repo + '/contents/' + q, body)
    check = self.request('GET', '/repos/' + self.repo + '/contents/' + q)
    if not check or not check.get('content'): raise RuntimeError('Remote verification failed: ' + path)
    remote = base64.b64decode(re.sub(r'\\s+', '', check['content']))
    if hashlib.sha256(remote).digest() != hashlib.sha256(data).digest():
        raise RuntimeError('Remote checksum mismatch: ' + path)

def verified_render_job(job, output_dir):
    result = core.render_job(job, output_dir)
    directory = Path(output_dir)
    for name in result['files']:
        path = directory / name
        if name.endswith('.png'):
            with Image.open(path) as im: im.verify()
            with Image.open(path) as im:
                expected = (result['width'] * (result['frames'] if name == 'spritesheet.png' else 1), result['height'])
                if im.format != 'PNG' or im.size != expected: raise RuntimeError('PNG integrity/dimension failure: ' + name)
        elif name.endswith('.gif'):
            with Image.open(path) as im:
                im.verify()
            with Image.open(path) as im:
                if im.format != 'GIF' or getattr(im, 'n_frames', 1) != result['frames']:
                    raise RuntimeError('GIF integrity/frame failure: ' + name)
    if 'preview.png' not in result['files'] or 'spritesheet.png' not in result['files']:
        raise RuntimeError('Required preview or spritesheet is missing')
    return result

core.GitHub.put_bytes = verified_put_bytes
core.render_job = verified_render_job

def main():
    parser = argparse.ArgumentParser(description='Pixel Art Studio V3')
    parser.add_argument('--once', action='store_true', help='process inbox once')
    parser.add_argument('--validate', help='validate a local job JSON')
    parser.add_argument('--render', help='render a local job JSON')
    parser.add_argument('--output', default='preview-output')
    parser.add_argument('--poll-seconds', type=int, choices=[1], default=1)
    args = parser.parse_args()
    if args.validate or args.render:
        p = args.validate or args.render
        job = core.json.loads(Path(p).read_text('utf-8'))
        core.validate_job(job)
        if args.render: print(core.json.dumps(verified_render_job(job, args.output), indent=2))
        else: print('Valid:', job['job_id'])
        return
    cfg = core.read_config()
    cfg['poll_seconds'] = args.poll_seconds
    gh = core.GitHub(cfg)
    print('Pixel Art Studio V3 —', gh.repo, '— polling every 1 second', flush=True)
    core.process_queue(gh, once=args.once)

if __name__ == '__main__':
    try: main()
    except KeyboardInterrupt: print('\\nStopped.', flush=True)
