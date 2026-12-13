# Pixel Art Studio V6 Final

Android/Termux pixel-art production using the Gallery GitHub inbox/outbox and deterministic Pillow renderer. V6 Final adds project scaffolding, repository and project references, asset review, image preflight and safe ZIP export. It preserves V5 operating modes, the five-render cap, opt-in image display, searchable asset catalogue, V3 phone runner and V2 job schema.

## Canonical setup

- Repository: https://github.com/LordAzrath/Gallery
- Permanent Termux checkout: ~/pixel-art-engine
- Active branch: main
- Runner: pixel_art_v3.py
- Job format: pixel-art-job/v2

~~~bash
cd ~/pixel-art-engine
git switch main
git pull --ff-only origin main
python pixel_art_v3.py
~~~

## Production workflow

Modes: Assisted, Autonomous (recommended), Experimental. Maximum five successful render iterations per requested asset, including the first. Inspect and compare actual outputs and keep the best candidate, not automatically the newest. Never display images unless the user explicitly asks to see them.

See docs/V6-FINAL.md for project setup, references, review, preflight and export. The production workflow remains documented in docs/V5-WORKFLOW.md.

## Asset library

~~~bash
cd ~/pixel-art-engine
Index
Index --local-only
Search dragon
Search phoenix --project astral-phoenix-drake
Assets
Asset <asset-id>
~~~

The index is Manifest/asset-catalog.json. Reusable resources live in References/README.md; each project has its own REFERENCES.md. It records names, project/revision, tags, dimensions, palette, review status, iteration/mode, hashes, paths, recommended export names and duplicate groups. Indexing never renames, moves or deletes existing files. ChatGPT uses the published catalogue to find assets without repeatedly scanning the repository.

## Termux shortcuts

~~~bash
cd ~/pixel-art-engine
bash scripts/install-termux-shortcuts.sh
source ~/.bashrc
~~~

Global shell entry points are `Pixel <command>`, `PixelArt <command>` and `PA <command>` from any directory; each prefix by itself opens `~/pixel-art-engine` in the current shell. Explicit shortcuts include `PAUpdate`, `PARun`, `PAIndex` and `PASearch`. Termux:Widget launchers enter `~/pixel-art-engine` themselves instead of inheriting the widget host's working directory. Run `PixelArt Shortcut-Check` to verify installation. See docs/TERMUX-COMMANDS.md for the full command/widget reference.

## Image delivery

The V4 byte-delivery mechanism remains available only when the user explicitly requests a preview. Rendering, repository verification and visible conversation delivery are separate outcomes. See docs/CHATGPT-IMAGE-DELIVERY.md.

## V6 project workflow

- Create a project with `New-Project --name "My Game"`.
- Add project-specific references with `Reference --project <slug> --title <title> --url <https-url>`.
- Use `Review <asset-id> approved|draft|archived|unreviewed`, then `Index` to refresh catalogue status.
- Run `Preflight` or `Preflight --project <slug>` before packaging.
- Use `Export --project <slug>` or select asset IDs to create a ZIP under `Exports/`.
- Repository-wide reference index: `References/README.md`; project-specific reference log: `Projects/<slug>/REFERENCES.md`.

## Reliability and security

PNG/GIF outputs are decoded and checked before upload. The runner reads uploaded files back and verifies SHA-256 before publishing completed status. Failed verification prevents completion. The runner never executes code from job files. Keep the fine-grained GitHub token in ~/.config/pixel-art-studio/github.env with owner-only permissions. Gallery is public: never upload private material or secrets.

## Compatibility

V6 does not replace the phone renderer, job schema or inbox/outbox layout. pixel_art_v2.py remains an internal compatibility module.
