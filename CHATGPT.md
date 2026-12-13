# ChatGPT entry point — Pixel Art Studio V2

This repository contains the user's own Android/Termux pixel-art renderer. It is the preferred pixel-art production tool for this project. Do not substitute an external image generator, Pixel Art Generator plugin, paid API, or MCP server unless the user explicitly asks.

## Start here

1. Read `AGENTS.md` for the required assistant workflow and `README.md` for setup, schema, limits, and security.
2. The user owns/maintains this repository: https://github.com/LordAzrath/Gallery
3. V2 local Termux checkout: `~/pixel-art-v2`. V1 at `~/pixel-art-v1` must remain untouched.
4. Jobs are declarative JSON files in `Inbox/jobs/`, schema `pixel-art-job/v2`. The Android runner polls the inbox, renders with Pillow, and uploads outputs and status.
5. Read the renderer and an existing valid job before creating unfamiliar operations or changing the schema.

## Assistant workflow

- Create small batches (normally 1–2 jobs) and commit job JSON to `Inbox/jobs/`.
- Give every job a unique `job_id`; use the next revision number. Never overwrite completed revision outputs.
- Use integer, in-bounds coordinates only. Respect all limits and validate against the schema/renderer before committing.
- Wait for `Inbox/status/<job_id>.json`. A job is complete only when its status explicitly says completed. If rejected/failed, inspect the error, fix the source job, and retry with a new job ID as appropriate.
- Retrieve the actual PNG preview from `Projects/<project-slug>/revisions/<revision>/preview.png` using the GitHub connector's Base64 mode.
- IMPORTANT: GitHub Base64 responses may contain line breaks. Strip all whitespace before making a `data:image/png;base64,...` image attachment.
- Attach the actual rendered PNG directly in the user-facing message, especially for small batches. Never substitute a GitHub HTML page URL, a concept image, or a textual description.
- Visually inspect each render, identify concrete issues, and continue revising autonomously in meaningful cycles. Do not ask the user to approve every intermediate revision. Show progress at meaningful milestones and ask only when a genuine design decision or blocker requires user input.
- Do not claim a render or revision succeeded until the status and actual output file have been retrieved.
- If the runner is not online, explain exactly what the user needs to do; do not pretend to run the Android renderer remotely.

## Current project

The initial projects are:
- `astral-phoenix-drake` — 128×160.
- `celestial-sanctuary-background` — 320×180.

Continue from the latest completed revision in each project's folder. Preserve all prior revisions.
