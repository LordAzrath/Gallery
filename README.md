Pixel Art Studio V3
====================

Android/Termux pixel-art production with a GitHub inbox/outbox. V3 is backward-compatible with existing `pixel-art-job/v2` JSON jobs and uses the same Pillow renderer, but adds strict image validation and read-after-write verification.

## Install / update

The permanent Termux checkout is `~/pixel-art-engine`. To update:

    cd ~/pixel-art-engine
    git fetch origin
    git switch v3-development
    git pull --ff-only origin v3-development
    python pixel_art_v3.py

V3 polls every 1 second. Keep Termux running and exempt it from Android battery optimisation. Stop with Ctrl+C. Use `python pixel_art_v3.py --once` to process the current inbox once, `--validate job.json` to validate locally, or `--render job.json --output preview-output` to render locally.

## Reliability guarantees

- Every local PNG is reopened and decoded with Pillow verification before upload.
- Preview and spritesheet dimensions are checked against the job canvas and frame count.
- GIF frame count and format are checked.
- Every uploaded file is fetched back from GitHub and SHA-256 compared byte-for-byte before the job can be marked complete.
- A failed verification prevents a completed status from being published.
- Existing V2 job schema and folder layout remain compatible.
- The runner never executes Python or shell from job files.

## Workflow

ChatGPT writes JSON to `Inbox/jobs/`. Termux polls once per second, validates and renders it, uploads to `Projects/<project-slug>/revisions/<revision>/`, and publishes `Inbox/status/<job_id>.json` only after all uploads verify. ChatGPT must retrieve the actual preview PNG as Base64, strip whitespace, decode/attach it as an image, inspect it, and continue revisions autonomously in meaningful cycles. Never substitute a description, HTML page, or concept image for the generated export.

## Controls

- `--once`: process inbox once and exit.
- `--poll-seconds 1`: explicit one-second polling (default).
- `--validate FILE`: validate a local job.
- `--render FILE --output DIR`: render a local job without GitHub.
- Ctrl+C: graceful stop.

The V2-compatible renderer remains as `pixel_art_v2.py` because V3 reuses its job schema and drawing code. It is an internal compatibility module, not a separate engine installation.

## Security

Keep the fine-grained GitHub token in `~/.config/pixel-art-studio/github.env` with owner-only permissions. Never put it in GitHub jobs, commits, logs, or prompts. Gallery is public: do not upload private material or secrets.
