Pixel Art Studio V2
====================

Android-first deterministic pixel-art production with a GitHub cloud handoff. No MCP server, model API, or paid image-generation service is required.

V2 polls Inbox/jobs from Termux, validates declarative jobs, renders pixel art with Pillow, exports PNGs/spritesheets/GIFs, uploads results and status, and uses the published status files as an idempotency ledger. Job files are data only; the runner never executes supplied Python or shell.

Install in Termux:

    pkg update -y
    pkg install git python python-pillow -y
    git clone https://github.com/LordAzrath/Gallery.git ~/pixel-art-v2
    cd ~/pixel-art-v2
    bash setup.sh

Setup asks for a fine-grained GitHub token scoped only to LordAzrath/Gallery with Contents read/write. It is stored in ~/.config/pixel-art-studio/github.env with owner-only permissions. Never commit or share it.

Start continuous polling with bash run.sh (polls every 2 seconds by default; config.json can set poll_seconds to 1 or 2). Process the current queue once with python pixel_art_v2.py --once. Run offline tests with python -m unittest -v test_v2.

Repository layout: Inbox/jobs contains ChatGPT-created JSON jobs; Inbox/status contains phone runner reports; Projects contains source jobs and exported images; Manifest contains the project index.

Job schema: pixel-art-job/v2. Each job has job_id, project, canvas (width, height, background), optional palette, and frames. Each frame contains layers; each layer contains operations. Supported ops: pixel, line, rect, ellipse, polygon, flood_fill. Colours are #RRGGBB or palette references such as $bone. Coordinates are integer pixel coordinates from top-left.

Limits: 512x512 canvas, 60 frames, 10,000 operations per frame, 128 palette entries. No arbitrary code, imports, shell commands, or path parameters are accepted.

Small-batch delivery rule: after each completed batch, ChatGPT must retrieve the actual preview PNG(s) from Projects using Base64 mode and embed the image(s) directly in its user-facing reply. Do not merely describe the result or substitute concept/reference images. If an image cannot be retrieved or embedded, state that limitation explicitly. Always inspect the rendered output before proposing the next revision.

Workflow: ChatGPT writes a job JSON into Inbox/jobs. The phone runner fetches it, validates and renders, uploads preview.png, spritesheet.png, per-frame PNGs and optional animation.gif to Projects/<project>/revisions/<revision>, then publishes status in Inbox/status. ChatGPT reads the status and retrieves preview PNG using the GitHub connector's Base64 file mode for visual inspection, then creates a revision job.

Security: no public tunnel or local server is required. The GitHub token stays on the phone. Gallery is currently public; do not put private artwork or secrets in it. The phone must be awake/networked and Termux running for automatic polling. Android battery optimisation may stop long-running processes; exempt Termux if needed.

V1 is left untouched. V2 is a separate companion. Native Pixelorama .pxo writing is not implemented; PNG, spritesheet and GIF exports can be imported into Pixelorama.