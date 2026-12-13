Pixel Art Engine V4
===================

Android/Termux pixel-art production with a GitHub inbox/outbox. The phone runner remains `pixel_art_v3.py` on `main`, backward-compatible with `pixel-art-job/v2` JSON jobs. V4 formalises and enforces the ChatGPT-side image attachment workflow so rendered exports are actually visible in the conversation.

## Install / update

The permanent Termux checkout is `~/pixel-art-engine`. To update:

    cd ~/pixel-art-engine
    git switch main
    git pull --ff-only origin main
    python pixel_art_v3.py

The runner polls every 1 second. Keep Termux running and exempt it from Android battery optimisation. Stop with Ctrl+C. Use `python pixel_art_v3.py --once` to process the current inbox once, `--validate job.json` to validate locally, or `--render job.json --output preview-output` to render locally.

## Three separate delivery checks

1. **Local render:** Pillow creates and validates the PNG/GIF outputs.
2. **GitHub verification:** each uploaded file is fetched back and SHA-256 compared before the job can be marked completed.
3. **ChatGPT attachment:** the assistant fetches the exact preview bytes in Base64 mode, strips whitespace, and emits a data URL through the image-output channel. The tool result must contain an actual image item. A GitHub URL, text description, or successful upload alone is not an attachment.

## Workflow

ChatGPT writes JSON to `Inbox/jobs/`. Termux polls once per second, validates and renders it, uploads to `Projects/<project-slug>/revisions/<revision>/`, and publishes `Inbox/status/<job_id>.json` only after all uploads verify.

After completion, ChatGPT must:
- fetch the exact `preview.png` as Base64 from GitHub;
- remove all whitespace from Base64;
- emit `image("data:image/png;base64," + cleanBase64)` through `functions.exec`;
- verify the tool output includes a rendered image item;
- include that image in the same user-facing response as the batch update.

For GIFs use `data:image/gif;base64,`. If the image item does not appear, retry once and then be transparent; offer the exact GitHub file URL as a fallback. Never invent sandbox paths.

## Reliability guarantees

- Every local PNG is reopened and decoded with Pillow verification before upload.
- Preview and spritesheet dimensions are checked against the job canvas and frame count.
- GIF frame count and format are checked.
- Every uploaded file is fetched back from GitHub and SHA-256 compared byte-for-byte before the job can be marked complete.
- A failed verification prevents a completed status from being published.
- Existing V2 job schema and folder layout remain compatible.
- The runner never executes Python or shell from job files.

## Controls

- `--once`: process inbox once and exit.
- `--poll-seconds 1`: explicit one-second polling (default).
- `--validate FILE`: validate a local job.
- `--render FILE --output DIR`: render a local job without GitHub.
- Ctrl+C: graceful stop.

The V2-compatible renderer remains as `pixel_art_v2.py` because V3 reuses its job schema and drawing code. It is an internal compatibility module, not a separate engine installation.

## Security

Keep the fine-grained GitHub token in `~/.config/pixel-art-studio/github.env` with owner-only permissions. Never put it in GitHub jobs, commits, logs, or prompts. Gallery is public: do not upload private material or secrets.
