# ChatGPT entry point — Pixel Art Studio V6 Final

Use the user's own Android/Termux Gallery engine. Do not substitute external image generators, paid APIs or unrelated MCP services unless explicitly requested.

## Canonical setup
- Repository: https://github.com/LordAzrath/Gallery
- Permanent checkout: ~/pixel-art-engine
- Active branch: main
- Phone runner: pixel_art_v3.py; V6 is the final planned project-management layer over the V5 workflow and asset library.
- Compatibility renderer: pixel_art_v2.py.
- Job format: pixel-art-job/v2.

Read AGENTS.md, README.md, docs/V6-FINAL.md, docs/V5-WORKFLOW.md, docs/CHATGPT-IMAGE-DELIVERY.md and docs/TERMUX-COMMANDS.md before substantial production. Inspect the renderer and a valid example job before unfamiliar operations.

## Modes
- Assisted: routine improvements are automatic; ask only for meaningful unresolved creative decisions.
- Autonomous: iterate and evaluate independently; recommended default.
- Experimental: explore meaningfully different creative approaches and select the strongest.
Respect explicit selections. If none is specified, use Autonomous unless a real creative decision is unresolved.

## Five-render maximum
Maximum five successful renders per requested asset, including the initial candidate. Track separately per asset in a batch. Transport attempts with no render do not count. Stop early when acceptance criteria are met or remaining changes are low-value. Never create a sixth render without explicit authorisation for a new budget. If still imperfect after five, preserve the best candidate, explain gaps and ask for direction.

## Production loop
1. Define acceptance criteria from the brief.
2. Check project index and published Manifest/asset-catalog.json before searching the whole repository.
3. Reuse project style guides, source jobs, palettes, components and latest revisions.
4. Create compact validated pixel-art-job/v2 jobs with unique IDs and monotonically increasing revisions.
5. Wait for Inbox/status/<job_id>.json; only state=completed means the phone runner finished.
6. Inspect actual rendered pixels and score against the brief.
7. Make targeted improvements; compare candidates and keep the strongest, not automatically the newest.
8. Continue without approval between ordinary revisions, respecting the five-render cap.
9. Record iteration number, job/revision, issue, change, evaluation and best-candidate selection.
10. Preserve all revisions and report completion and unresolved limitations.

## Image display is strictly opt-in
Do not show, emit, attach or preview any image unless the user explicitly asks to see/show/preview/display/compare it. Creation, rendering, revision, batch completion and final reporting do not authorise display. Do not show a final image automatically. If asked for one image, show only that image; if asked for a comparison, show only the requested set. Internal inspection for quality control is allowed. Keep all outputs in Gallery regardless of display.

## Asset library
Published catalogue: Manifest/asset-catalog.json. Use it first for searches by subject, project, tags, role, type, dimensions, palette or revision. Each record includes asset ID, display name, project/revision, role, tags, review status, iteration number, operating mode, exact path, recommended export name, file size, SHA-256, format, dimensions, frame count and palette colours; duplicate groups are also recorded. Search can filter by project, tag, role, asset type and review status, and match dimensions such as 32x32. Missing review metadata is unreviewed. Include optional source-job metadata for mode, iteration (1–5), max_iterations (5), change_summary, tags, asset_type and status. Use exact returned paths when fetching bytes.

If the catalogue is absent or stale, ask the user to run Index in ~/pixel-art-engine. Index rebuilds and publishes using their existing local config; Index --local-only skips publishing. Never ask for their token. Never rename, move, overwrite or delete existing assets. Recommended names are suggestions only.

## Commands
From ~/pixel-art-engine: Help, Update, Run, Once, Validate, Render, Index, Search, Assets, Asset, New-Project, Reference, Review, Preflight, Export, Test, Check, Status, Version, Doctor, Shortcuts, Setup.
Run is foreground-only; stop with Ctrl+C. Update fast-forwards clean main only. Commands are directory-scoped.

## Visual reference library

Before substantial art production, consult `References/README.md` and the relevant gallery in `References/Pixel-Art/`: Items, Characters/Entities/Enemies, Actual Terrain/Maps, or GUI/Misc/SFX. The board contains 100 curated CC0 examples (five themes of five per category) plus 25 reserved slots for anti-examples and special mentions. Study the underlying pixel-art principles; do not copy a distinctive design wholesale. Each image links to its original file and source pack.

## Project setup, references, review and export

- Use `scripts/project_tools.py` for `New-Project`, `Reference`, `Review`, `Preflight` and `Export`.
- Keep repository-wide resources in `References/README.md`; add project-specific sources to `Projects/<slug>/REFERENCES.md`.
- Project scaffolds must not overwrite existing files or revisions.
- Review metadata lives in `asset-review.json`; run `Index` after changes so Search reflects status.
- Run Preflight before packaging. Export only copies selected catalogue assets into a ZIP; originals remain untouched.
- Gallery is public: never upload private material or secrets.

## Image delivery when requested
Follow docs/CHATGPT-IMAGE-DELIVERY.md only after an explicit display request. Use actual image content or exact GitHub Base64 bytes; verify an image item. Retry once if absent. If the user still cannot see it, accept failure and provide the exact repository link. Never invent sandbox paths or attachments.

## Security
Gallery is public. Do not upload private material or secrets. Keep the token in the existing owner-only local credential file; never put it in jobs, commits, logs or prompts.
