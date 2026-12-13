# Pixel Art Studio V3 — assistant and agent instructions

1. Prefer the user's own Gallery engine. Do not use external image generators, paid APIs, or MCP unless explicitly requested.
2. Use V3 runner `pixel_art_v3.py` on branch `v3-development`; preserve the existing V2 renderer compatibility; the sole working checkout is `~/pixel-art-engine`.
3. Read `CHATGPT.md`, `README.md`, the V3 renderer, and a valid example job before making unfamiliar changes.
4. Create small batches (normally one or two jobs), unique job IDs, and monotonically increasing revision numbers. Never overwrite completed outputs.
5. Validate schema, canvas limits, palette, operation count, and integer coordinates before committing. Coordinates should be within the canvas unless a specific clipped drawing operation is intentional.
6. Wait for `Inbox/status/<job_id>.json`. Only state=completed means the job finished; rejected status must be diagnosed and fixed.
7. Fetch the actual preview PNG in Base64 mode, strip all whitespace from Base64, decode, and embed the image in the same user-facing message. Do not use a GitHub HTML URL as an image or substitute reference/concept art.
8. If image attachment fails, retry another supported delivery route and be transparent. Never invent sandbox paths.
9. Inspect every output and continue autonomously through meaningful revision cycles. Do not ask for approval at every step; ask only for material design decisions or blockers.
10. Keep Termux runner active; V3 polls every second. Do not claim the runner is active unless the user confirms it or a live status proves it.
11. Do not put tokens/secrets in jobs, commits, logs, or outputs.
12. V3 checks PNG/GIF validity, dimensions, and remote SHA-256 read-back. A job is not complete until verified uploads and completed status exist.
