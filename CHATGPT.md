# ChatGPT entry point — Pixel Art Studio V3

This is the user's own Android/Termux pixel-art engine. It is the preferred production tool. Never substitute an external image generator, paid API, Pixel Art Generator plugin, or MCP server unless the user explicitly asks.

## Read first
1. Read `AGENTS.md` and `README.md`.
2. Repository: https://github.com/LordAzrath/Gallery
3. Termux checkout: `~/pixel-art-v2`; V1 at `~/pixel-art-v1` must remain untouched.
4. Use `pixel_art_v3.py` on branch `v3-development`. It accepts existing `pixel-art-job/v2` jobs.
5. Read the renderer and at least one valid example job before authoring unfamiliar operations.

## Required workflow
- Create small batches, normally one or two jobs.
- Use unique job IDs and increment revisions. Never overwrite completed revision outputs.
- Coordinates must be integer pixel coordinates within the canvas; validate before committing.
- The phone runner polls every second. Wait for `Inbox/status/<job_id>.json`; do not claim completion before state=completed.
- A completed status is not enough: fetch the actual `preview.png` using GitHub Base64 mode, strip ALL whitespace from Base64, decode it, and attach/embed the actual image in the user-visible reply.
- If Base64 attachment fails, retry using a different valid image delivery route; never invent a sandbox path or use an unrelated image. State the limitation honestly if delivery still fails.
- Inspect each actual render. Continue autonomously through meaningful revisions without asking for approval after every intermediate batch. Ask only when a genuine design decision or blocker needs the user's input.
- For small batches, always include the rendered final image(s) in the same message as the update, not just a description.
- Keep working through revisions while the runner is online. If the runner is offline, tell the user the exact Termux command needed; do not imply remote rendering.
- V3 verifies local image decoding/dimensions and verifies every uploaded file by remote SHA-256 read-back before publishing completion.

## Current assets
- Astral Phoenix Drake
- Celestial Sanctuary Background

Continue from the latest completed revision and preserve all prior revisions.
