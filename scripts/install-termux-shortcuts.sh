#!/usr/bin/env bash
set -Eeuo pipefail

ROOT="$HOME/pixel-art-engine"
[ -d "$ROOT" ] || { echo "Pixel Art Studio checkout not found at $ROOT" >&2; exit 2; }
ROOT="$(CDPATH= cd -- "$ROOT" && pwd -P)"
[ -f "$ROOT/scripts/pixel-art-studio" ] || { echo "Pixel Art Studio dispatcher is missing." >&2; exit 2; }
[ -n "${PREFIX:-}" ] || { echo "Run this installer from Termux." >&2; exit 2; }

SHORTCUTS="$HOME/.shortcuts"
mkdir -p "$SHORTCUTS"
write_widget() {
  local label="$1" command="$2" target
  target="$SHORTCUTS/Pixel Art $label"
  cat > "$target" <<'WIDGET'
#!/data/data/com.termux/files/usr/bin/bash
set -u
ROOT="$HOME/pixel-art-engine"
if [ ! -d "$ROOT" ] || [ ! -f "$ROOT/scripts/pixel-art-studio" ]; then
  echo "Pixel Art Studio checkout or dispatcher is missing: $ROOT"
  read -r -p "Press Enter to close... " _; exit 2
fi
ROOT="$(CDPATH= cd -- "$ROOT" && pwd -P)" || exit 2
cd "$ROOT" || exit 2
WIDGET
  printf 'sh "$ROOT/scripts/pixel-art-studio" %q\n' "$command" >> "$target"
  cat >> "$target" <<'WIDGET'
RESULT=$?
echo
echo "Pixel Art command finished with exit code $RESULT."
echo "Leaving an interactive Termux shell in $ROOT."
exec bash -l
WIDGET
  chmod 700 "$target"
}
for label in Help Update Run Once Index Assets Preflight Test Check Status Doctor Shortcuts; do
  case "$label" in
    Help) cmd=help;; Update) cmd=update;; Run) cmd=run;; Once) cmd=once;;
    Index) cmd=index;; Assets) cmd=assets;; Preflight) cmd=preflight;;
    Test) cmd=test;; Check) cmd=check;; Status) cmd=status;;
    Doctor) cmd=doctor;; Shortcuts) cmd=shortcut-check;;
  esac
  write_widget "$label" "$cmd"
done

BASHRC="$HOME/.bashrc"
TMP="$(mktemp)"
if [ -f "$BASHRC" ]; then
  awk '
    $0 == "# >>> PROJECT-SCOPED COMMANDS >>>" || $0 == "# >>> PIXEL ART PREFIX >>>" { skip=1; next }
    $0 == "# <<< PROJECT-SCOPED COMMANDS <<<" || $0 == "# <<< PIXEL ART PREFIX <<<" { skip=0; next }
    !skip { print }
  ' "$BASHRC" > "$TMP"
fi
cat >> "$TMP" <<'BLOCK'

# >>> PIXEL ART PREFIX >>>
pixel_art_command() {
  local root
  root="$(CDPATH= cd -- "$HOME/pixel-art-engine" 2>/dev/null && pwd -P)" || {
    echo "Pixel Art Studio checkout not found at $HOME/pixel-art-engine" >&2; return 2;
  }
  [ -f "$root/scripts/pixel-art-studio" ] || { echo "Pixel Art Studio dispatcher is missing." >&2; return 2; }
  ( cd "$root" && sh "$root/scripts/pixel-art-studio" "$@" )
}
Pixel() {
  local root
  root="$(CDPATH= cd -- "$HOME/pixel-art-engine" 2>/dev/null && pwd -P)" || {
    echo "Pixel Art Studio checkout not found at $HOME/pixel-art-engine" >&2; return 2;
  }
  [ -f "$root/scripts/pixel-art-studio" ] || { echo "Pixel Art Studio dispatcher is missing." >&2; return 2; }
  cd "$root" || return 2
  if [ "$#" -gt 0 ]; then sh "$root/scripts/pixel-art-studio" "$@"; fi
}
pixel() { Pixel "$@"; }
PixelArt() { Pixel "$@"; }
pixelart() { Pixel "$@"; }
PA() { Pixel "$@"; }
PAHelp() { pixel_art_command help "$@"; }
PAUpdate() { pixel_art_command update "$@"; }
PARun() { pixel_art_command run "$@"; }
PAOnce() { pixel_art_command once "$@"; }
PAValidate() { pixel_art_command validate "$@"; }
PARender() { pixel_art_command render "$@"; }
PAIndex() { pixel_art_command index "$@"; }
PASearch() { pixel_art_command search "$@"; }
PAAssets() { pixel_art_command assets "$@"; }
PAAsset() { pixel_art_command asset "$@"; }
PANewProject() { pixel_art_command new-project "$@"; }
PAReference() { pixel_art_command reference "$@"; }
PAReview() { pixel_art_command review "$@"; }
PAPreflight() { pixel_art_command preflight "$@"; }
PAExport() { pixel_art_command export "$@"; }
PATest() { pixel_art_command test "$@"; }
PACheck() { pixel_art_command check "$@"; }
PAStatus() { pixel_art_command status "$@"; }
PAVersion() { pixel_art_command version "$@"; }
PADoctor() { pixel_art_command doctor "$@"; }
PAShortcuts() { pixel_art_command shortcut-check "$@"; }
PASetup() { pixel_art_command setup "$@"; }
PAStop() { pixel_art_command stop "$@"; }
PALogs() { pixel_art_command logs "$@"; }
# <<< PIXEL ART PREFIX <<<
BLOCK
bash -n "$TMP"
mv "$TMP" "$BASHRC"

# Install shared, directory-aware command names. These route to whichever supported
# repository contains the current working directory.
if [ -n "${PREFIX:-}" ] && [ -d "$PREFIX/bin" ] && [ -w "$PREFIX/bin" ]; then BIN="$PREFIX/bin"; else BIN="$HOME/.local/bin"; mkdir -p "$BIN"; fi
install -m 755 "$ROOT/scripts/project-shortcut-dispatch.sh" "$BIN/project-shortcut-dispatch"
for name in Help Backup Update Pull UpdateApp Run Start Stop Restart Status Logs Log Dashboard Diagnose Doctor HealthCheckup Check Test Tests Maintenance Publicity Shortcuts AppSetup CompanionSetup BootSetup NotificationsTest NotificationsSetup Model MemoryStatus MemoryVerify MemoryOptimize MemorySearch MemoryReindex MemoryEvents MemoryMessages MemorySnapshot MemoryRecordHistory Version Once Index Assets Preflight Validate Render Search Asset NewProject Reference Review Export Deps Lint Build Install BuildInstall SigningSetup SetupSigning Signing App Companion Boot Health Notifications Memory APK APKBackup Release Clean Upstream Branch Setup ShortcutsCheck; do
  ln -sf "$BIN/project-shortcut-dispatch" "$BIN/$name"
done

echo "Installed directory-scoped shortcuts in $BIN. Commands route by the current project directory, without a project prefix."
echo "Installed Pixel Art Studio global prefixes: Pixel, PixelArt, pixel, pixelart, PA, and PA* helpers."
echo "Prefixed commands change into $ROOT before dispatch; Pixel Art widgets enter it before dispatch."
echo "Apply shell changes with: source ~/.bashrc"
echo "Refresh the Termux:Widget shortcut list."
