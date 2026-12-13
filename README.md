# Pixel Art Engine V4

Android/Termux pixel-art production using a GitHub inbox/outbox and a deterministic Pillow renderer. The phone-side runner remains `pixel_art_v3.py`; V4 standardises the ChatGPT-side image-delivery process and adds directory-scoped Termux commands.

## Canonical setup

- Repository: https://github.com/LordAzrath/Gallery
- Permanent Termux checkout: `~/pixel-art-engine`
- Active branch: `main`
- Runner: `pixel_art_v3.py`
- Job format: `pixel-art-job/v2` (backward compatible)
- Poll interval: one second by default

Update and run:

```bash
cd ~/pixel-art-engine
git switch main
git pull --ff-only origin main
python pixel_art_v3.py
```

## V4 Termux shortcuts

Install or refresh the prefix-free, directory-scoped commands:

```bash
cd ~/pixel-art-engine
sh scripts/install-termux-shortcuts.sh
source ~/.bashrc
```

See [docs/TERMUX-COMMANDS.md](docs/TERMUX-COMMANDS.md) for the complete command and widget reference.

Common commands (run from `~/pixel-art-engine`):

| Command | Purpose |
|---|---|
| `Help` | Show available commands |
| `Update` / `Pull` | Fast-forward clean local `main` from origin |
| `Run` / `Start` | Run the V3 inbox poller in the foreground |
| `Once` | Process the inbox once |
| `Validate <job.json>` | Validate a local job |
| `Render <job.json>` | Render a local job |
| `Test` / `Check` | Run unit tests / compile and test |
| `Status` / `Version` / `Doctor` | Inspect project and environment |
| `Shortcuts` / `Setup` | List or reinstall shortcuts |

Run is foreground-only and does not install dependencies or update source. Press Ctrl+C in its Termux session to stop it. Commands refuse to run outside the project root. The shared dispatcher recognises Aster, Eternal Pixel Dungeon, and Pixel Art Studio roots, so the same short command names route to the project selected by the current directory. Pixel Art Termux:Widget entries use a `Pixel Art ` label prefix to avoid name collisions.

## The V4 delivery model

There are three separate success states:

1. **Local render:** Pillow renders and validates the PNG/GIF on the phone.
2. **GitHub verification:** the runner fetches each uploaded file back and compares SHA-256 before publishing a completed status.
3. **ChatGPT image delivery:** the assistant emits the actual preview bytes through the conversation's image-output channel, and the user can see the preview.

The first two do not guarantee the third. A completed job, a GitHub URL, a filename, or a text description is not an image preview.

## End-to-end workflow

1. ChatGPT writes a validated job to `Inbox/jobs/`.
2. Termux polls GitHub, validates and renders the job.
3. The runner uploads outputs to `Projects/<project-slug>/revisions/<revision>/`.
4. It reads each uploaded file back and verifies the bytes before publishing `Inbox/status/<job_id>.json`.
5. ChatGPT waits for `state=completed`, confirms the expected revision files, and fetches the exact `preview.png`.
6. ChatGPT emits the image itself using the preferred MCP preview route or the GitHub Base64 fallback below.
7. ChatGPT verifies that the tool result contains an image item and includes the preview in the same reply as the batch summary.

## Image delivery: reproducible instructions

See [docs/CHATGPT-IMAGE-DELIVERY.md](docs/CHATGPT-IMAGE-DELIVERY.md) for the complete procedure, examples, troubleshooting and honesty requirements.

Quick reference for the GitHub fallback:

- Fetch the exact preview with GitHub `fetch_file` in Base64 mode.
- Strip all whitespace from the returned Base64 string.
- In `functions.exec`, call `image("data:image/png;base64," + cleanBase64)`.
- For GIF, use `data:image/gif;base64,`.
- Verify the tool output actually contains an image item. If not, retry once.
- If the user still cannot see the image, do not claim success. Provide the exact GitHub file link as a fallback and explain the preview failed to appear.

Never use an empty `AsyncImage` query or a GitHub HTML page as the image. Never print raw Base64 into the chat. Never invent a `sandbox:` path.

## Reliability guarantees

- Every local PNG is reopened and decoded with Pillow verification before upload.
- Preview and spritesheet dimensions are checked against the job canvas and frame count.
- GIF frame count and format are checked.
- Every uploaded file is fetched back from GitHub and SHA-256 compared byte-for-byte before the job can be marked complete.
- Failed verification prevents a completed status from being published.
- Existing V2 job schema and folder layout remain compatible.
- The runner never executes Python or shell from job files.

## Renderer compatibility

The V2-compatible renderer remains as `pixel_art_v2.py` because V3 reuses its job schema and drawing code. It is an internal compatibility module, not a separate engine installation.

## Security

Keep the fine-grained GitHub token in `~/.config/pixel-art-studio/github.env` with owner-only permissions. Never put it in jobs, commits, logs or prompts. Gallery is public: do not upload private material or secrets.
