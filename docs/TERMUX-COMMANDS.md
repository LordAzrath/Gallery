# Pixel Art Studio V6 Final — Termux command and shortcut guide

V6 Final keeps the directory-scoped command interface and adds project setup, references, asset review, preflight and export. Commands are prefix-free and selected by the current project directory.

## Canonical directory
The only supported Pixel Art checkout is ~/pixel-art-engine. Commands verify pwd -P and refuse to run elsewhere. The shared dispatcher also recognises ~/Aster and ~/Eternal-Pixel-Dungeon.

## Install or refresh
~~~bash
cd ~/pixel-art-engine
bash scripts/install-termux-shortcuts.sh
source ~/.bashrc
~~~
Refresh Termux:Widget after installation. The installer preserves shell content outside its marked block, derives Aster aliases from its live registry, and adds Pixel Art widgets with the Pixel Art prefix.

## Command reference

| Command | Aliases | Behaviour |
|---|---|---|
| Help | -h, --help | Show commands |
| Update | Pull, Refresh | Fast-forward clean local main only |
| Run | Start, Launch | Start V3 inbox runner in foreground |
| Once | Run-Once | Process inbox once |
| Validate <job.json> | Check-Job | Validate a local V2 job |
| Render <job.json> [--output DIR] | Preview | Render locally only |
| Index | Catalog, Catalogue | Rebuild and publish/verify asset catalogue |
| Index --local-only | — | Rebuild without publishing |
| Search <terms> | Find-Asset | Search names, projects, tags, paths and palette values |
| Assets | Asset-Library | Show catalogue totals and duplicate groups |
| Asset <asset-id> | Show-Asset | Print one record as JSON |
| New-Project --name ... | Project-New | Create project scaffold and REFERENCES.md |
| Reference --project ... --title ... --url ... | References | Append a project reference |
| Review <asset-id> <status> | Asset-Review | Set review status without changing source jobs |
| Preflight [--project slug] | Audit | Validate project metadata and every image frame |
| Export [--project slug] [--asset id] [--query text] | Package | Create a ZIP from catalogue assets |
| Test | Tests | Run all discovered unit tests |
| Check | Verify | Compile Python modules and run all tests |
| Status | — | Show branch, worktree, runner, catalogue and config |
| Version | — | Show V6 Final workflow, V3 runtime, schema and commit |
| Doctor | Diagnose | Check Python, Pillow, Git, config and credentials presence |
| Shortcuts | — | List commands/widgets |
| Setup | — | Re-run shortcut installer |
| Stop | — | Explain Ctrl+C |
| Logs | Log | Explain foreground logging |

## Project and reference examples

~~~bash
New-Project --name "My New Game" --slug my-new-game
Reference --project my-new-game --title "Palette study" --url https://example.com/palette --type visual --notes "Warm/cool separation"
Preflight --project my-new-game
Review <asset-id> approved --note "Accepted for build"
Index
Search my-new-game --status approved
Export --project my-new-game
~~~

Repository references live in `References/README.md`; project-specific references live in `Projects/<slug>/REFERENCES.md`. New project scaffolds include `project.json`, `REFERENCES.md` and `revisions/`.

## Asset library examples
~~~bash
cd ~/pixel-art-engine
Index
Search dragon
Search blue --role preview
Search phoenix --project astral-phoenix-drake
Search creature --tag creature
Search 32x32 --status approved
Assets
Asset 012345abcdef
~~~

Index scans image files under Projects, reads source-job metadata where available, calculates dimensions/frame count/size/SHA-256, suggests descriptive export names, and groups exact duplicates. It publishes Manifest/asset-catalog.json using the existing configured credentials and verifies it by reading it back. Index --local-only skips publication.

Search supports --project, --tag, --role, --type and --status filters, and matches dimensions such as 32x32. Review status combines source-job metadata with the per-project asset-review.json overlay; missing review data defaults to unreviewed. Run Index after Review to publish the latest status. ChatGPT uses the published catalogue to find assets without repeatedly enumerating the full repository. Re-run Index after syncing new assets or changing metadata.

Recommended export names combine project, frame/asset label, output role and revision. They are suggestions only: indexing never renames, moves, overwrites or deletes files. Historical revision paths remain stable.

## Operational semantics
- Run is foreground-only; it does not install dependencies, update source or create a service. Stop with Ctrl+C.
- Update fast-forwards clean local main only and never discards changes.
- Once processes the inbox once.
- Validate validates only; Render renders locally only.
- Index requires the existing config/token file to publish; use --local-only without publishing credentials.
- Search requires a built catalogue.
- No command deletes or renames existing assets. Review status is stored separately from source jobs. Export copies selected files and never changes originals. Preflight is read-only.

## Termux:Widget shortcuts
Pixel Art Help, Pixel Art Update, Pixel Art Run, Pixel Art Once, Pixel Art Index, Pixel Art Assets, Pixel Art Preflight, Pixel Art Test, Pixel Art Check, Pixel Art Status, Pixel Art Doctor, Pixel Art Shortcuts.

Widgets are directory-guarded. If the widget host launches from another directory, use the shell command after entering ~/pixel-art-engine.

## Troubleshooting
- Command not found: source ~/.bashrc or open a new session.
- Wrong-directory refusal: enter ~/pixel-art-engine.
- config.json missing: use the existing bash setup.sh flow.
- Pillow missing: install project dependencies using the documented setup.
- Search says catalogue missing: run Index or Index --local-only.
- Index publication fails: check config/token file and network; do not paste credentials into chat. Local index remains available after Index --local-only.
- Update refuses: inspect branch and git status; commit or stash wanted work, never force-reset.

## Architecture and safety
scripts/pixel-art-studio is the shell dispatcher. scripts/asset_library.py builds/searches the derived catalogue. scripts/install-termux-shortcuts.sh installs aliases and widgets. Runtime remains pixel_art_v3.py; schema remains pixel-art-job/v2. Catalogue operations never modify existing assets.
