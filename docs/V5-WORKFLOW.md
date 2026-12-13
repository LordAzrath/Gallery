# Pixel Art Studio V5 — autonomous workbench

V5 adds an assistant-led iteration policy and searchable asset library while preserving the proven V3 phone renderer, V2 job schema, GitHub inbox/outbox, and V4 image-byte delivery mechanism.

## Three operating modes

- **Assisted:** automatically handle routine technical and artistic refinements. Ask only when a meaningful creative decision cannot be resolved from the brief or established project direction.
- **Autonomous:** plan, render, inspect, revise, compare and select the best candidate without asking approval between ordinary iterations. Recommended default.
- **Experimental:** explore meaningfully different compositions, silhouettes, palettes or styles, then evaluate and select the strongest.

Respect the mode selected for each task/project. Do not change an explicit selection.

## Hard five-render budget

- Maximum **five successful render iterations per requested asset**, including the initial render.
- Iteration 1 is the first candidate; iterations 2–5 are refinements or experiments.
- Track a separate counter for each asset in a batch.
- Transport failures that produce no render do not count. Any successfully rendered candidate counts, even if rejected during quality review.
- Stop early when acceptance criteria are met or remaining changes would be low-value.
- Never start a sixth render for the same asset without explicit user authorisation for a new task/budget.
- If the best candidate still misses requirements after iteration 5, preserve it, explain the remaining gaps, and ask for direction.

## Autonomous iteration loop

1. Resolve the brief into acceptance criteria: subject, silhouette, proportions, pose, composition, palette, lighting, focal details, canvas, transparency, animation and intended use.
2. Inspect the latest project/revision and reuse established style guides, palettes, source jobs and components.
3. Produce the first candidate using a compact, validated pixel-art-job/v2 job.
4. Wait for the completed status and verify exact output paths and repository read-back checks.
5. Inspect the actual rendered pixels. Evaluate each acceptance criterion, not just JSON validity or render success.
6. Identify the highest-impact defect and make a targeted change.
7. Compare the new render against the previous candidate. Keep the strongest candidate; the newest revision is not automatically best.
8. Repeat only while meaningful improvements remain and the per-asset budget is below five.
9. Record iteration number, job/revision, observed issue, change, evaluation and selected/best flag.
10. Preserve all revisions and report completion and remaining limitations.

Quality review should consider readability at native scale, silhouette, shape language, anatomy, pose, pixel clustering, outline consistency, palette harmony, contrast, lighting, transparency, canvas bounds, animation consistency and brief compliance as relevant.

## Image display is opt-in

- Creating, rendering, revising, completing a batch, or reporting completion does **not** authorise displaying an image.
- Do not emit image content, previews, thumbnails, spritesheets, GIFs, or image attachments unless the user explicitly asks to see, show, preview, display, or compare them.
- Do not show a final image automatically at task completion.
- If the user asks to see one image, show only that asset/revision. If they ask for all revisions or a comparison, show only the requested set.
- Internal visual inspection is required for quality control and is allowed without display permission.
- Keep all outputs stored in Gallery even when none are displayed in chat.

## Speed and efficiency

- Prefer one job per asset revision and small batches for unrelated assets.
- Use the asset catalogue instead of repeatedly listing the full repository.
- Reuse style guides, source jobs, palettes and prior layers.
- Fetch only exact image bytes needed for visual inspection or requested display.
- Avoid low-value cosmetic iterations.
- Gallery remains the production renderer; do not substitute external image generators or paid APIs unless explicitly requested.

## Asset library and catalogue

The local asset library indexes image files under Projects/ and writes Manifest/asset-catalog.json. Each record includes a stable asset ID, display name, project, revision, output role, tags, asset type, review status, iteration number and operating mode when supplied, exact path, recommended export name, file size, SHA-256, format, dimensions, frame count and source palette colours. The catalogue also groups exact duplicate files by SHA-256.

From ~/pixel-art-engine:

~~~bash
Index                 # rebuild locally and publish/verify in Gallery
Index --local-only    # rebuild without publishing
Search dragon
Search blue --role preview
Search phoenix --project astral-phoenix-drake
Search creature --tag creature
Search 32x32 --status approved
Assets
Asset <asset-id>
~~~

Source jobs may include optional metadata fields for mode, iteration (1–5), max_iterations (5), change_summary, tags, asset_type and status (draft/approved/archived). The catalogue reads these fields; missing status defaults to unreviewed. Index uses the existing local GitHub config/token and verifies the published catalogue by reading it back. Index --local-only works without publishing credentials. Optional review status can be draft, approved, archived or unreviewed; missing metadata defaults to unreviewed. Search also matches dimensions such as 32x32. Search uses the local catalogue; ChatGPT can query the published manifest. Re-run Index after syncing new assets or changing metadata.

### Naming and preservation

- Recommended names combine project, frame/asset label, output role and revision, e.g. astral-phoenix-drake_idle_frame_r02.png.
- Recommended export names are metadata only; original revision files are not renamed.
- Never automatically rename, move, overwrite or delete existing assets.
- Never overwrite approved assets. New output belongs in a new revision.
- Duplicate detection is informational; it never deletes files.
- The catalogue is derived and rebuildable; source jobs and repository files remain authoritative.

## Compatibility and safety

- Phone runtime remains pixel_art_v3.py; V2-compatible renderer remains pixel_art_v2.py.
- Job schema remains pixel-art-job/v2.
- No daemon, service or background process is introduced.
- Run remains foreground-only; stop with Ctrl+C.
- Update fast-forwards clean main only.
- Gallery is public: do not upload private material or secrets.
