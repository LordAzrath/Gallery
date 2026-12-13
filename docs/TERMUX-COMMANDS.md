# Pixel Art Studio V4 — Termux command and shortcut guide

This guide defines the directory-scoped command interface added in V4. It follows the conventions already used by Eternal Pixel Dungeon and Aster: concise prefix-free commands, a common project dispatcher, guarded execution, and optional Termux:Widget entries.

## Canonical project directory

The only supported checkout path for these shortcuts is:

```text
~/pixel-art-engine
```

The dispatcher verifies the physical current directory (`pwd -P`). Commands refuse to run from another folder. They do not silently `cd` into the project.

The shared shell dispatcher also recognises:
- `~/Aster` → Aster command registry.
- `~/Eternal-Pixel-Dungeon` → EPD dispatcher.
- `~/pixel-art-engine` → Pixel Art Studio V4 dispatcher.

The same command name therefore runs the project-specific action selected by the current directory. Outside these three roots, project commands refuse to run.

## Install or refresh shortcuts

Run from Termux:

```bash
cd ~/pixel-art-engine
sh scripts/install-termux-shortcuts.sh
source ~/.bashrc
```

Then refresh the Termux:Widget list from the widget's refresh action (or restart the widget host if required by the installed version).

The installer:
- installs the shared shell function block between explicit markers in `~/.bashrc`;
- preserves content outside those markers;
- keeps Aster's single-word aliases derived from its live command registry;
- exposes shared EPD/Pixel Art Studio command names;
- creates Pixel Art-specific widget labels prefixed with `Pixel Art ` to avoid collisions;
- checks project roots at command execution time;
- never copies or changes GitHub credentials.

## Shell command reference

Run these from `~/pixel-art-engine`:

| Command | Aliases | Behaviour |
|---|---|---|
| `Help` | `-h`, `--help` | Show usage and supported commands |
| `Update` | `Pull`, `Refresh` | Fetch origin and fast-forward local `main`; refuses another branch or a dirty worktree |
| `Run` | `Start`, `Launch` | Start `pixel_art_v3.py` in the foreground and poll the GitHub inbox |
| `Once` | `Run Once` | Process the current inbox once, then exit |
| `Validate <job.json>` | `Check Job` | Validate a local job against the V2 schema |
| `Render <job.json> [--output DIR]` | `Preview` | Render a local job without queueing it to GitHub |
| `Test` | `Tests` | Run `python -m unittest -v test_v3.py` |
| `Check` | `Verify` | Compile Python modules and run V3 unit tests |
| `Status` | — | Show current branch, worktree, runner/config and credential-file presence |
| `Version` | — | Show V4 workflow, V3 runtime, schema and commit |
| `Doctor` | `Diagnose` | Check Python, Pillow, Git, config and credential-file presence |
| `Shortcuts` | — | Print the shortcut list |
| `Setup` | `Install Shortcuts` | Re-run the shortcut installer |
| `Stop` | — | Explain how to stop the foreground runner |
| `Logs` | `Log` | Explain that live output is in the foreground Termux session |

### Important operational semantics

- **Run is foreground-only.** It does not install dependencies, update source, daemonise, or silently create a background service. Keep the Termux session open. Press Ctrl+C in that session to stop it.
- **Update is source-only.** It fast-forwards the local `main` branch. It refuses to discard local modifications or switch branches automatically.
- **Once** is useful for a quick inbox check without leaving the poller running.
- **Validate** does not render or upload.
- **Render** renders a local JSON file into the selected output directory; it does not submit a GitHub job.
- **Test/Check** run the repository's actual V3 tests. No unimplemented build, release, or Android commands are advertised.

## Termux:Widget shortcuts

The installer creates these entries in `~/.shortcuts`:

| Widget label | Action |
|---|---|
| Pixel Art Help | Help |
| Pixel Art Update | Update |
| Pixel Art Run | Run |
| Pixel Art Once | Once |
| Pixel Art Test | Test |
| Pixel Art Check | Check |
| Pixel Art Status | Status |
| Pixel Art Doctor | Doctor |
| Pixel Art Shortcuts | Shortcuts |

The Pixel Art prefix prevents the widget names from colliding with Aster and EPD entries in the same Termux:Widget list. Widget launchers are also directory-guarded; if the widget host launches them from a different working directory, open Termux in `~/pixel-art-engine` and use the shell command instead.

## Examples

```bash
cd ~/pixel-art-engine
Help
Doctor
Status
Update
Test
Run
```

Validate and locally render a job:

```bash
cd ~/pixel-art-engine
Validate jobs/example.json
Render jobs/example.json --output preview-output
```

One-shot inbox processing:

```bash
cd ~/pixel-art-engine
Once
```

## Troubleshooting

- `command not found`: run `source ~/.bashrc` after Setup, or open a fresh Termux session.
- `commands only run from...`: use `cd ~/pixel-art-engine` and retry. This is intentional protection against running the wrong project's command.
- `config.json missing`: run the repository's existing `bash setup.sh` setup flow; do not place tokens in the command script.
- `Pillow missing`: install the project's Python dependencies using the documented setup process; Doctor reports the missing module.
- `Update` refuses: inspect `git status` and branch first. Commit or stash wanted local work; do not force-reset.
- `Run` stops with a configuration error: check the existing `config.json` and the configured token file at `~/.config/pixel-art-studio/github.env`. Never paste credentials into chat or commit them.
- Widget exits because the current directory differs: Termux:Widget may launch from its own working directory. Use the shell command after entering the project root.

## Architecture and safety

- `scripts/pixel-art-studio` is a small POSIX-shell command dispatcher.
- `scripts/install-termux-shortcuts.sh` installs the shared shell aliases and widget wrappers.
- The V4 command layer calls the existing `pixel_art_v3.py` runtime. It does not introduce a new renderer, job schema, daemon, or service manager.
- Existing V2-compatible renderer code and the V3 verification layer remain unchanged.
- No command deletes revisions, resets Git, rewrites credentials, or installs dependencies as a side effect of Run.
