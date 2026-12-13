# Pixel Art Studio V6 Final — project workbench

V6 is the final planned feature release. It adds project scaffolding, two-level references, asset review metadata, image preflight checks and safe ZIP exports. It preserves the proven V3 phone runner, V2 compatibility renderer, `pixel-art-job/v2` schema, GitHub inbox/outbox and V5 five-render workflow.

## New project

From `~/pixel-art-engine`:

```bash
New-Project --name "My New Game" --slug my-new-game --description "Optional project summary"
```

Creates `Projects/<slug>/project.json`, `Projects/<slug>/REFERENCES.md` and `Projects/<slug>/revisions/`. Existing files are never overwritten. If the slug already belongs to a differently named project, the command refuses.

## References

- Repository-wide reusable resources: `References/README.md`.
- Curated visual study board: `References/Pixel-Art/` (100 positive examples across four categories, plus 25 reserved slots). Read the relevant category before substantial art production; study principles rather than copying distinctive designs.
- Project-specific inspirations and source notes: `Projects/<slug>/REFERENCES.md`.
- Add a project reference:

```bash
Reference --project my-new-game --title "Palette study" --url https://example.com/reference --type visual --notes "Study warm/cool separation"
```

The URL must be absolute HTTP(S). Keep source attribution and usage notes. References are not licences or permission to copy.

## Asset review

```bash
Review <asset-id> approved --note "Accepted for the current build"
Review <asset-id> draft
Review <asset-id> archived
Review <asset-id> unreviewed
Index
Search phoenix --status approved
```

Review decisions are stored separately in each project's `asset-review.json`, not by rewriting source jobs or historical revisions. Run `Index` to apply the overlay to the searchable catalogue. Review status is metadata; it does not move or delete an asset.

## Preflight

```bash
Preflight
Preflight --project my-new-game
```

Checks project metadata and decodes every supported image under the selected project(s). It reports unreadable files as errors and missing metadata/reference files as warnings. It does not alter assets. A successful preflight is a structural/integrity check, not an artistic approval.

## Export

```bash
Export --project my-new-game
Export --asset <asset-id> --asset <another-id>
Export --query "phoenix"
```

Packages matching catalogue assets into `Exports/pixel-art-export-<timestamp>.zip`, with an export manifest. Original project files and revisions remain untouched. Refresh the catalogue with `Index` before exporting newly created or changed assets. Avoid exporting private material: Gallery is public.

## Immutable revision protection

Revision outputs under `Projects/<slug>/revisions/<revision>/` and source jobs named `Projects/<slug>/source-<revision>.json` are immutable. A new render must use a new revision number. Re-submitting identical bytes to an already-written path is treated as an idempotent retry; different bytes are rejected. The runner preflights every target before the first upload so a collision is rejected before a partial revision can be written. Mutable status, inbox and manifest files remain updateable.

Local render workspaces are fingerprinted by job content so changing a job while reusing its job ID cannot accidentally mix old local output files into a new render.

## Existing workflow retained

- Assisted, Autonomous and Experimental modes.
- Maximum five successful renders per requested asset, including the first.
- Inspect actual pixels, compare candidates and preserve the best revision.
- Images are displayed only when explicitly requested.
- V3 phone runner, V2 compatibility renderer and V2 job schema remain unchanged.
- Run remains foreground-only; Update fast-forwards clean main.
- Existing project folders without `project.json` remain valid legacy projects.

## Final release policy

V6 is the final planned feature release. Subsequent changes should be maintenance-only: bug fixes, security fixes, compatibility fixes, documentation corrections and small non-breaking improvements. A future major version is justified only by a demonstrated architectural limitation.
