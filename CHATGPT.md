# ChatGPT entry point — Pixel Art Studio V4

This is the user's own Android/Termux pixel-art engine. It is the preferred production tool. Never substitute an external image generator, paid API, Pixel Art Generator plugin, or MCP server unless the user explicitly asks.

## Read first
1. Read `AGENTS.md` and `README.md`.
2. Repository: https://github.com/LordAzrath/Gallery
3. Termux checkout: `~/pixel-art-engine` (permanent checkout path).
4. Use `pixel_art_v3.py` on branch `main`. V4 is the ChatGPT delivery workflow layered over the verified V3 phone runner; do not invent a separate runner or checkout.
5. Read the renderer and at least one valid example job before authoring unfamiliar operations.

## Required production workflow
- Create small batches, normally one or two jobs.
- Use unique job IDs and increment revisions. Never overwrite completed revision outputs.
- Coordinates must be integer pixel coordinates within the canvas; validate before committing.
- The phone runner polls every second. Wait for `Inbox/status/<job_id>.json`; do not claim completion before state=completed.
- A completed status is not enough. Confirm the expected output files exist in the revision folder.
- Inspect every rendered image, not just the status JSON.

## Mandatory ChatGPT image attachment protocol
A GitHub URL, a file name, a textual description, an empty image component, or a successful upload is NOT an image attachment in the conversation.

For each finished preview:
1. Retrieve the exact `preview.png` bytes from `Projects/<project-slug>/revisions/<revision>/preview.png` using the GitHub connector's file fetch in Base64 mode.
2. Remove ALL whitespace from the returned Base64 string.
3. Emit the image itself through the ChatGPT tool image-output channel, using a data URL of the form `data:image/png;base64,<clean-base64>`. In Code Mode this is the `image(dataUrl)` helper inside `functions.exec`.
4. Confirm that the tool output actually contains a rendered image item. Do not mistake a text message saying an image was fetched for an attachment.
5. If the image item is missing, retry retrieval/attachment once. If it still fails, state clearly that the image is not visible and provide the exact GitHub file link as a fallback; never claim successful in-chat delivery.
6. Attach all final images in the same user-facing response as the batch summary. For small batches, do not send only descriptions.

For animated outputs, attach the GIF bytes as `data:image/gif;base64,...` using the same method. For spritesheets and individual frames, attach the relevant PNGs separately when useful.

## Revision and autonomy rules
- Inspect each actual render. Continue autonomously through meaningful revisions without asking for approval after every intermediate batch. Ask only when a genuine design decision or blocker needs the user's input.
- Keep working through revisions while the runner is online. If the runner is offline, tell the user the exact Termux command needed; do not imply remote rendering.
- Never invent a sandbox path or attach unrelated/concept art.
- Be precise about what was verified: local render, GitHub upload/read-back, and visible chat attachment are three distinct checks.

## Current assets
- Astral Phoenix Drake
- Celestial Sanctuary Background
- V3 live delivery check

Continue from the latest completed revision and preserve all prior revisions.
