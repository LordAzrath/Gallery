# Pixel Art Studio V6 Final — Termux commands, shell shortcuts and widgets

This guide describes the V6 maintenance shortcut system. The engine lives at `~/pixel-art-engine`. Pixel Art commands must always target that checkout, regardless of the directory from which the user invokes them.

## Canonical directory and global entry points

The only supported Pixel Art checkout is `~/pixel-art-engine`.

After installing shortcuts, these entry points work from any current directory:

~~~bash
Pixel Help
Pixel Status
PixelArt Help
PA Status
PAUpdate
PARun
PAIndex
PASearch dragon
PANewProject --name "My Game" --slug my-game
~~~

- `Pixel <command>` is the short, spaced prefix (the word Pixel followed by the command).
- `PixelArt <command>` is the original full prefix.
- `PA <command>` is its short alias.
- Bare `Pixel`, `PixelArt` or `PA` changes the current shell directory to `~/pixel-art-engine`.
- `PAHelp`, `PAUpdate`, `PARun`, etc. are explicit command shortcuts.
- `Pixel`, `PixelArt` and `PA` change the current shell into the canonical checkout before dispatch, so the directory remains open afterwards. The named `PA...` helper shortcuts dispatch in a subshell.
- Older unprefixed commands remain project-directory-scoped to avoid collisions with Aster and other Termux projects.

## Install or refresh

~~~bash
cd ~/pixel-art-engine
bash scripts/install-termux-shortcuts.sh
source ~/.bashrc
~~~

The installer:
- Replaces only its own marked `.bashrc` block (and removes the obsolete shared block from the previous shortcut system), preserving all other project blocks and unrelated content.
- Installs global `Pixel`, `PixelArt`, `pixel`, `pixelart` and `PA` wrappers, plus explicit `PA...` shortcuts.
- Installs Termux:Widget launchers that resolve and enter `~/pixel-art-engine` themselves.
- Does not require Termux or Termux:Widget to start in the project directory.
- Keeps Aster's generated aliases optional; missing Node.js or an Aster registry must not prevent Pixel Art shortcut installation.
- Never deletes arbitrary files from `~/.shortcuts`; it updates only the named `Pixel Art ...` entries.

After installation, refresh the Termux:Widget shortcut list in the app. Then verify:

~~~bash
PixelArt Shortcut-Check
~~~

Or tap the **Pixel Art Shortcuts** widget. It checks the installed widget scripts and global shell entry points.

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
| Status | — | Show branch, worktree and key files |
| Version | — | Show V6 Final workflow, V3 runtime, schema and commit |
| Doctor | Diagnose | Check Python, Pillow, Git, config and credentials presence |
| Shortcuts | — | List global shell entry points |
| Shortcut-Check | Shortcuts-Check | Verify installed shell and widget entries |
| Setup | — | Re-run shortcut installer |
| Stop | — | Explain Ctrl+C |
| Logs | Log | Explain foreground logging |

Use `PixelArt <command>` for every command above when outside the engine folder. Example:

~~~bash
cd ~
PixelArt Status
PixelArt Search dragon
~~~

## Global shell shortcuts

The installer provides:

- `PixelArt <command>` and `PA <command>`
- `PAHelp`, `PAUpdate`, `PARun`, `PAOnce`
- `PAValidate`, `PARender`, `PAIndex`, `PASearch`
- `PAAssets`, `PAAsset`
- `PANewProject`, `PAReference`, `PAReview`, `PAPreflight`, `PAExport`
- `PATest`, `PACheck`, `PAStatus`, `PAVersion`, `PADoctor`
- `PAShortcuts`, `PASetup`, `PAStop`, `PALogs`

Arguments are forwarded unchanged. For example, `PASearch "blue dragon" --project my-game` is passed to the Search command as its original arguments.

## Termux:Widget shortcuts

The installer creates these widgets:

- Pixel Art Help
- Pixel Art Update
- Pixel Art Run
- Pixel Art Once
- Pixel Art Index
- Pixel Art Assets
- Pixel Art Preflight
- Pixel Art Test
- Pixel Art Check
- Pixel Art Status
- Pixel Art Doctor
- Pixel Art Shortcuts

Every widget resolves `$HOME/pixel-art-engine` at launch, checks that the dispatcher exists, changes into that directory, verifies the resulting working directory, and only then invokes the command. It does not trust the working directory supplied by Termux:Widget. The widget displays the command's exit code and waits before closing so errors remain visible.

Widgets are optional convenience launchers. The global shell entry points are the primary interface.

## Project and reference examples

~~~bash
PixelArt New-Project --name "My New Game" --slug my-new-game
PixelArt Reference --project my-new-game --title "Palette study" --url https://example.com/palette --type visual --notes "Warm/cool separation"
PixelArt Preflight --project my-new-game
PixelArt Review <asset-id> approved --note "Accepted for build"
PixelArt Index
PixelArt Search my-new-game --status approved
PixelArt Export --project my-new-game
~~~

Repository references live in `References/README.md`; project-specific references live in `Projects/<slug>/REFERENCES.md`. New project scaffolds include `project.json`, `REFERENCES.md` and `revisions/`.

## Asset library examples

~~~bash
PixelArt Index
PixelArt Index --local-only
PixelArt Search dragon
PixelArt Search blue --role preview
PixelArt Search phoenix --project astral-phoenix-drake
PixelArt Search creature --tag creature
PixelArt Search 32x32 --status approved
PixelArt Assets
PixelArt Asset 012345abcdef
~~~

Index scans image files under Projects, reads source-job metadata where available, calculates dimensions/frame count/size/SHA-256, suggests descriptive export names, and groups exact duplicates. It publishes Manifest/asset-catalog.json using the existing configured credentials and verifies it by reading it back. Index --local-only skips publication.

## Operational semantics

- Run is foreground-only; it does not install dependencies, update source or create a service. Stop with Ctrl+C.
- Update fast-forwards clean local main only and never discards changes.
- Once processes the inbox once.
- Validate validates only; Render renders locally only.
- Index requires the existing config/token file to publish; use --local-only without publishing credentials.
- Search requires a built catalogue.
- No command deletes or renames existing assets. Review status is stored separately from source jobs. Export copies selected files and never changes originals. Preflight is read-only.
- `Pixel`, `PixelArt` and `PA` change the current shell into the project directory before dispatch. The named `PA...` helper shortcuts use a subshell.
- Legacy unprefixed aliases still depend on being inside their owning project directory; use `PixelArt` / `PA` to avoid ambiguity.

## Troubleshooting

- Command not found after installation: run `source ~/.bashrc` or open a new Termux session.
- Global `Pixel` / `PixelArt` command missing: run `bash ~/pixel-art-engine/scripts/install-termux-shortcuts.sh`, then source `~/.bashrc`.
- Widget missing from list: refresh Termux:Widget's shortcut list after installation.
- Widget reports missing checkout: confirm the canonical folder is `~/pixel-art-engine`.
- Shortcut check fails: run `PixelArt Setup`, source `~/.bashrc`, refresh widgets, then run `PixelArt Shortcut-Check` again.
- config.json missing: use the existing bash setup.sh flow.
- Pillow missing: install project dependencies using the documented setup.
- Search says catalogue missing: run `PixelArt Index` or `PixelArt Index --local-only`.
- Index publication fails: check config/token file and network; do not paste credentials into chat. Local index remains available after `Index --local-only`.
- Update refuses: inspect branch and git status; commit or stash wanted work, never force-reset.
- If an old widget still runs from the wrong directory, remove/reinstall only that named Pixel Art widget using the installer; do not delete the entire `~/.shortcuts` folder.

## Architecture and safety

- `scripts/pixel-art-studio` is the engine dispatcher and intentionally verifies its current directory.
- `scripts/install-termux-shortcuts.sh` installs the global shell wrappers and self-locating widget launchers.
- `Shortcut-Check` verifies expected widget scripts, their launch paths and shell syntax, plus the Pixel Art-specific managed shell block.
- `scripts/test-termux-shortcuts.sh` integration-tests repeat installation, preservation of unrelated `.bashrc` content, every widget's launch directory, and global shell argument forwarding. It runs in GitHub Actions.
- `scripts/asset_library.py` builds/searches the derived catalogue.
- Runtime remains `pixel_art_v3.py`; schema remains `pixel-art-job/v2`.
- Catalogue operations never modify existing assets.
