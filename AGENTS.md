# Pixel Art Studio V4 — assistant and agent instructions

1. Prefer the user's own Gallery engine. Do not use external image generators, paid APIs, Pixilart generators or unrelated MCP services unless explicitly requested.
2. Canonical checkout is `~/pixel-art-engine`; repository is `LordAzrath/Gallery`; active branch is `main`.
3. The phone runtime remains `pixel_art_v3.py`. V4 is the ChatGPT-side production, image-delivery and directory-scoped command workflow; do not invent a V4 runner or second installation.
4. Read `CHATGPT.md`, `README.md`, `docs/CHATGPT-IMAGE-DELIVERY.md` and `docs/TERMUX-COMMANDS.md` before production or delivery troubleshooting.
5. Inspect the renderer and a valid example job before using unfamiliar operations.
6. Use unique job IDs and monotonically increasing revision numbers. Create small batches (normally one or two jobs). Never overwrite completed outputs.
7. Validate schema, canvas limits, palette, operation count and integer coordinates before committing. Coordinates should be in bounds unless clipping is deliberate.
8. Wait for `Inbox/status/<job_id>.json`; only `state=completed` means the phone runner finished. Diagnose rejected jobs.
9. Confirm expected files exist in the correct revision folder. Inspect the actual image, not just status JSON.
10. Preferred preview route: forward returned MCP image content directly using `image(part)` in `functions.exec`.
11. GitHub fallback route: fetch the exact preview PNG in Base64 mode; strip all whitespace; call `image("data:image/png;base64," + cleanBase64)` in `functions.exec`. Use `data:image/gif;base64,` for GIF.
12. The image helper must receive the real bytes, not an empty query, a GitHub HTML URL, a filename, or a textual description. Do not print Base64 into the conversation.
13. Verify that the tool result contains an actual image item. If absent, retry once. If present but the user cannot see it, treat delivery as failed from their perspective and try a supported alternate route or provide an honest link fallback.
14. Put final image previews in the same user-facing response as the batch summary. Small batches must not be description-only.
15. Distinguish render success, GitHub upload/read-back verification, and visible conversation delivery. They are three separate checks.
16. Use the V4 directory-scoped command interface. Read `docs/TERMUX-COMMANDS.md` before editing it. Preserve Aster and EPD's existing shell dispatch; use `~/pixel-art-engine` as the only Pixel Art shortcut root.
17. Prefix-free shell commands are selected by exact current directory. Never let a command silently cd, run against the wrong project, or discard a dirty working tree.
18. `Run` is foreground-only and must not install dependencies or update code. `Update` fast-forwards a clean `main` branch only. `Once` is one-shot processing. `Validate` validates only; `Render` locally renders only.
19. Do not advertise unsupported background service, process manager, log-file, build, release, or app-update features. Stop the foreground runner with Ctrl+C.
20. Continue autonomously through useful refinement cycles. Ask only for a material design choice or genuine blocker.
21. If the runner is offline, state that and provide the exact Termux command. Never claim it is active without evidence.
22. Never invent sandbox paths, claim a nonexistent attachment, or upload secrets. Do not include GitHub tokens in jobs, commits, logs or outputs.
23. Preserve old revisions and project continuity. Use precise verified dimensions and frame counts only.
