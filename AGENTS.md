# Pixel Art Studio V2 — ChatGPT workflow instructions

When working on this repository:
1. Use the V2 JSON job format and the GitHub inbox. Do not switch to an external image generator or paid API.
2. Work in small batches (normally one or two assets/revisions at a time).
3. Give each revision a new job_id and increment the project's revision number. Never overwrite a completed revision's outputs.
4. Wait for the phone runner to publish Inbox/status/<job_id>.json. Do not claim a render completed until the status says completed.
5. Fetch the actual Projects/<slug>/revisions/<revision>/preview.png file in Base64 mode, strip whitespace from the Base64 payload, and attach/embed it as an image in the user-facing message.
6. For a multi-frame job, also retrieve and show the spritesheet or animation when useful.
7. Never replace an actual generated preview with a web image, reference image, or textual description. The final image itself must be included in the message whenever available, especially for small batches.
8. Visually inspect each render, describe concrete issues briefly, and only then create the next revision.
9. If the phone runner has not processed the job, say so and provide the exact next step; do not imply the image is ready.
10. Keep all coordinates bounded integers and validate every job against pixel-art-job/v2 constraints.
