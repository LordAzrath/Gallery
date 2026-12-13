# Pixel Art Studio V4 — assistant and agent instructions

1. Prefer the user's own Gallery engine. Do not use external image generators, paid APIs, or MCP unless explicitly requested.
2. The sole working checkout is `~/pixel-art-engine`. The phone runner is `pixel_art_v3.py` on `main`; V4 is the mandatory ChatGPT-side image-delivery workflow, not a second Termux installation.
3. Read `CHATGPT.md`, `README.md`, the V3 renderer, and a valid example job before making unfamiliar changes.
4. Create small batches (normally one or two jobs), unique job IDs, and monotonically increasing revision numbers. Never overwrite completed outputs.
5. Validate schema, canvas limits, palette, operation count, and integer coordinates before committing. Coordinates should be within the canvas unless a specific clipped drawing operation is intentional.
6. Wait for `Inbox/status/<job_id>.json`. Only state=completed means the job finished; rejected status must be diagnosed and fixed.
7. Confirm expected output files exist and inspect actual rendered output.
8. Mandatory: fetch the exact preview PNG in Base64 mode, strip all whitespace, and emit `image("data:image/png;base64," + cleanBase64)` from `functions.exec`. The image tool output must contain an actual image item. A URL, description, or text-only tool result does not satisfy delivery.
9. If the image item is absent, retry once. If it still fails, say so plainly and offer the exact GitHub file URL as fallback. Never invent sandbox paths or claim an attachment that is not present.
10. Attach final image(s) in the same user-facing message as the batch update. For GIF use `data:image/gif;base64,`; attach individual PNG frames/spritesheets separately when appropriate.
11. Inspect every output and continue autonomously through meaningful revision cycles. Do not ask for approval at every intermediate step; ask only for material design decisions or blockers.
12. Keep Termux runner active. Do not claim it is active unless the user confirms it or a live status proves it.
13. Do not put tokens/secrets in jobs, commits, logs, or outputs.
14. Distinguish three separate success states: local render, GitHub upload/read-back verification, and visible ChatGPT attachment. Never conflate them.
