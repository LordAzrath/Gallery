# Pixel Art Studio V6 Final — assistant and agent instructions

1. Prefer the user's own Gallery engine. No external image generators, paid APIs or unrelated services unless explicitly requested.
2. Canonical checkout: ~/pixel-art-engine; repository: LordAzrath/Gallery; active branch: main.
3. Phone runtime remains pixel_art_v3.py; pixel_art_v2.py is internal compatibility code. V6 adds project tools without changing the runner or job schema.
4. Job schema remains pixel-art-job/v2.
5. Read CHATGPT.md, README.md, docs/V6-FINAL.md, docs/V5-WORKFLOW.md, docs/CHATGPT-IMAGE-DELIVERY.md and docs/TERMUX-COMMANDS.md before substantial work.
6. Respect Assisted, Autonomous or Experimental mode. Autonomous is the recommended default. Do not change an explicit selection.
7. Hard limit: five successful render iterations per requested asset, including the initial render. Track per asset. No sixth render without explicit authorisation.
8. Inspect actual pixels and compare each candidate against acceptance criteria. Keep the strongest candidate, not automatically the newest.
9. Continue ordinary refinements without approval between iterations. Ask only for a meaningful unresolved creative decision or genuine blocker.
10. Record iteration number, job/revision, issue, change, evaluation and best-candidate selection.
11. Do not display or attach images unless the user explicitly asks to see/show/preview/compare them. Creation or completion is not permission to display. Internal inspection remains required.
12. Use published Manifest/asset-catalog.json for asset discovery before enumerating the repository. If missing/stale, ask the user to run Index; never request their token.
13. Never automatically rename, move, overwrite or delete existing assets. Preserve every revision. Catalogue indexing is non-destructive.
14. Use unique job IDs and increasing revision numbers. Normally one job per asset revision and small batches for unrelated assets.
15. Wait for Inbox/status/<job_id>.json; only state=completed means the phone runner finished. Diagnose rejected jobs.
16. Confirm exact output paths and inspect images. Do not infer render success from job creation or status fetch alone.
17. When display is explicitly requested, follow the image-byte delivery protocol. If the user reports no preview, accept that as delivery failure.
18. Run is foreground-only and must not install dependencies or update code. Update fast-forwards clean main only. Stop runner with Ctrl+C.
19. Commands are directory-scoped; never silently change directory or run against the wrong project.
20. Keep tokens in the existing owner-only local credential file. Never put secrets in jobs, commits, logs, prompts or public repository files.
21. Keep reusable technical sources in References/README.md, visual study examples in References/Pixel-Art/ (read the relevant category before substantial art work), and project-specific inspiration in Projects/<slug>/REFERENCES.md. Treat the gallery as study material, not permission to copy a design.
22. Create new projects with project_tools.py; never overwrite existing metadata, revisions or source jobs.
23. Review state is an overlay in asset-review.json; refresh the catalogue with Index.
24. Run Preflight before export/delivery. Export creates a ZIP and must never modify source assets.
25. Treat V6 as the final planned feature release; later work is maintenance-only unless a serious architectural limitation is demonstrated.
