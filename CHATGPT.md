# ChatGPT entry point — Pixel Art Studio V4

This is the user's own Android/Termux pixel-art engine and the preferred production tool. Never substitute an external image generator, paid API, Pixel Art Generator plugin, or unrelated MCP server unless the user explicitly asks.

## Canonical locations and versions
- Repository: https://github.com/LordAzrath/Gallery
- Permanent Termux checkout: `~/pixel-art-engine`
- Active branch: `main`
- Phone runner: `pixel_art_v3.py` (V3 renderer/runtime; V4 is the ChatGPT-side delivery and command workflow).
- V2 compatibility renderer: `pixel_art_v2.py`, retained internally. It is not a second installation.
- Do not switch users to the old `v3-development` branch or create a separate V4 checkout.

## Read before production
1. Read `AGENTS.md`, `README.md`, `docs/CHATGPT-IMAGE-DELIVERY.md`, and `docs/TERMUX-COMMANDS.md`.
2. Inspect `pixel_art_v3.py` and at least one valid example job before using unfamiliar operations.
3. Confirm the relevant project and latest completed revision before creating new work.

## Directory-scoped command interface
The user has matching Termux command conventions in Aster and Eternal Pixel Dungeon. Preserve these:
- Prefix-free title-case commands (for example `Update`, `Run`, `Status`, `Doctor`).
- Commands dispatch according to the exact current project directory.
- Commands refuse to run outside recognised roots and never silently change directory.
- Aster's multiword command registry remains authoritative for Aster actions.
- Pixel Art widget labels use the `Pixel Art ` prefix to avoid collisions.

Canonical Pixel Art commands from `~/pixel-art-engine`:
- `Help`, `Update`/`Pull`, `Run`/`Start`, `Once`
- `Validate <job.json>`, `Render <job.json> [--output DIR]`
- `Test`/`Tests`, `Check`/`Verify`
- `Status`, `Version`, `Doctor`/`Diagnose`
- `Shortcuts`, `Setup`, `Stop`, `Logs`

Important semantics:
- `Run` starts the existing `pixel_art_v3.py` runner in the foreground. It does not install dependencies, update code, or create a background service. Stop with Ctrl+C.
- `Update` fast-forwards local `main` only and refuses a dirty working tree or another branch.
- `Once` processes the inbox once.
- `Validate` only validates; `Render` locally renders and does not submit a GitHub job.
- Do not invent daemon, stop-process, logs-file, build, release, or app-update functionality.
- Before changing shortcuts, inspect the current EPD and Aster command installers to preserve shared shell behaviour.
- To install: `cd ~/pixel-art-engine && sh scripts/install-termux-shortcuts.sh && source ~/.bashrc`.

## Production workflow
1. Translate the brief into silhouette, composition, palette, lighting, material clusters, focal details and intended use.
2. Create small batches, normally one or two jobs. Use unique job IDs and increment revisions; never overwrite completed outputs.
3. Validate the `pixel-art-job/v2` schema, canvas limits, palette, operation count and integer coordinates before committing. Keep coordinates within the canvas unless clipping is intentional.
4. The phone runner polls GitHub every second. Wait for `Inbox/status/<job_id>.json`; only `state=completed` means the job finished. Diagnose rejected jobs rather than silently replacing them.
5. Confirm every expected output exists under `Projects/<project-slug>/revisions/<revision>/`.
6. Inspect every actual render, then make targeted refinements. Continue autonomously through meaningful revisions; do not ask for approval after every intermediate step.

## Mandatory image-delivery workflow
The generated image must be visible in the conversation, not merely described or linked. A GitHub URL, filename, status JSON, textual description, empty image component, or successful upload is not a visible image.

Preferred route when the engine preview tool is connected:
- Use its returned MCP image content directly. Forward the actual image content with the host image helper (for an image content part, use `image(part)` in `functions.exec`). Do not convert it into an attachment merely to inspect it.

GitHub inbox/outbox route when preview content is not directly available:
1. Fetch the exact rendered file from `Projects/<project-slug>/revisions/<revision>/preview.png` with the GitHub connector in Base64 mode. Do not fetch a similarly named or older revision.
2. Use the returned Base64 payload, remove all whitespace (newlines, spaces and tabs), and do not include JSON quotes, metadata, or a data-URL prefix twice.
3. In `functions.exec`, construct `"data:image/png;base64," + cleanBase64` and pass it to the host image-output helper: `image(dataUrl)`. For a GIF use `data:image/gif;base64,`.
4. The image helper must be called in the same `functions.exec` invocation that owns the fetched payload. Do not print the Base64 into chat.
5. Inspect the tool result. It must contain an actual image item with the expected image dimensions/content. A text result that says “fetched”, a URL, or a citation marker alone is not proof of image output.
6. If the image item is missing, retry once using a fresh fetch and freshly whitespace-stripped payload. Do not repeat indefinitely.
7. If the tool result contains an image item but the user says the chat still shows no preview, accept that as a delivery failure from the user's perspective. Try a supported alternate visible-image route if one is available; otherwise provide the exact GitHub file link as a fallback and state plainly that the inline preview did not land.
8. Attach every final image in the same user-facing response as the batch summary. For a small batch, do not send only descriptions. For spritesheets, individual frames and GIFs, attach the relevant outputs separately when useful.

## Three independent success checks
- **Render success:** the phone rendered and locally decoded the output.
- **Repository verification:** the runner fetched the uploaded bytes back and verified their SHA-256 before marking the job complete.
- **Conversation delivery:** an actual image item was emitted and the user can see the preview.
Never infer one check from another. In particular, `state=completed` does not prove that the ChatGPT preview is visible.

## Reliability and autonomy
- Continue through meaningful revision cycles while the runner is online. Ask only for material design decisions or genuine blockers.
- If the runner is offline, provide the exact Termux command needed; do not imply remote rendering occurred.
- Keep previous revisions intact. Never invent sandbox paths or claim an attachment that was not created.
- Never claim the user can see an image solely because a tool returned an image item; if they report it is missing, troubleshoot instead of arguing.

## Current projects
- Astral Phoenix Drake
- Celestial Sanctuary Background
- V3 live delivery check

Continue from the latest verified revision and preserve project canon and prior outputs.
