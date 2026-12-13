#!/usr/bin/env bash
set -Eeuo pipefail

ROOT="$HOME/pixel-art-engine"
[ -d "$ROOT" ] || { echo "Pixel Art Studio checkout not found at $ROOT" >&2; exit 2; }
ROOT="$(CDPATH= cd -- "$ROOT" && pwd -P)"
[ -f "$ROOT/scripts/pixel-art-studio" ] || { echo "Command dispatcher is missing." >&2; exit 2; }
[ -n "${PREFIX:-}" ] || { echo "Run this installer from Termux." >&2; exit 2; }

SHORTCUTS="$HOME/.shortcuts"
mkdir -p "$SHORTCUTS"

# Widgets always resolve and enter the canonical project directory themselves.
# They must never inherit Termux:Widget's arbitrary starting directory.
write_widget() {
  local label="$1" command="$2" target
  target="$SHORTCUTS/Pixel Art $label"
  cat > "$target" <<'EOF'
#!/data/data/com.termux/files/usr/bin/bash
set -u
ROOT="$HOME/pixel-art-engine"
if [ ! -d "$ROOT" ] || [ ! -f "$ROOT/scripts/pixel-art-studio" ]; then
  echo "Pixel Art Studio checkout or dispatcher is missing: $ROOT"
  read -r -p "Press Enter to close... " _
  exit 2
fi
ROOT="$(CDPATH= cd -- "$ROOT" && pwd -P)" || exit 2
cd "$ROOT" || exit 2
if [ "$(pwd -P)" != "$ROOT" ]; then
  echo "Could not enter the Pixel Art Studio directory."
  read -r -p "Press Enter to close... " _
  exit 2
fi
EOF
  printf 'sh "$ROOT/scripts/pixel-art-studio" %q\n' "$command" >> "$target"
  cat >> "$target" <<'EOF'
RESULT=$?
echo
echo "Pixel Art Studio command finished with exit code $RESULT."
read -r -p "Press Enter to close... " _
exit "$RESULT"
EOF
  chmod 700 "$target"
}

write_widget "Help" help
write_widget "Update" update
write_widget "Run" run
write_widget "Once" once
write_widget "Index" index
write_widget "Assets" assets
write_widget "Preflight" preflight
write_widget "Test" test
write_widget "Check" check
write_widget "Status" status
write_widget "Doctor" doctor
write_widget "Shortcuts" shortcut-check

BASHRC="$HOME/.bashrc"
TMP="$(mktemp)"
if [ -f "$BASHRC" ]; then
  awk '
    $0 == "# >>> PROJECT-SCOPED COMMANDS >>>" { skip=1; next }
    $0 == "# <<< PROJECT-SCOPED COMMANDS <<<" { skip=0; next }
    !skip { print }
  ' "$BASHRC" > "$TMP"
fi

cat >> "$TMP" <<'EOF'

# >>> PROJECT-SCOPED COMMANDS >>>
project_command() {
  local here aster_root epd_root pixel_root
  here="$(pwd -P)"
  aster_root="$(CDPATH= cd -- "$HOME/Aster" 2>/dev/null && pwd -P)" || aster_root=""
  epd_root="$(CDPATH= cd -- "$HOME/Eternal-Pixel-Dungeon" 2>/dev/null && pwd -P)" || epd_root=""
  pixel_root="$(CDPATH= cd -- "$HOME/pixel-art-engine" 2>/dev/null && pwd -P)" || pixel_root=""
  if [ -n "$aster_root" ] && [ "$here" = "$aster_root" ]; then
    node "$aster_root/scripts/aster-command.js" "$@"
  elif [ -n "$epd_root" ] && [ "$here" = "$epd_root" ]; then
    sh "$epd_root/scripts/epd" "$@"
  elif [ -n "$pixel_root" ] && [ "$here" = "$pixel_root" ]; then
    sh "$pixel_root/scripts/pixel-art-studio" "$@"
  else
    echo "Project command refused: enter a recognised project directory first." >&2
    return 2
  fi
}

# Explicit Pixel Art entry points work from ANY current directory.
pixel_art_command() {
  local root
  root="$(CDPATH= cd -- "$HOME/pixel-art-engine" 2>/dev/null && pwd -P)" || {
    echo "Pixel Art Studio checkout not found at $HOME/pixel-art-engine" >&2
    return 2
  }
  [ -f "$root/scripts/pixel-art-studio" ] || {
    echo "Pixel Art Studio dispatcher is missing." >&2
    return 2
  }
  ( cd "$root" && sh "$root/scripts/pixel-art-studio" "$@" )
}
PixelArt() { pixel_art_command "$@"; }
pixelart() { PixelArt "$@"; }
PA() { PixelArt "$@"; }

# Unambiguous, globally usable Pixel Art shortcuts.
PAHelp() { PixelArt help "$@"; }
PAUpdate() { PixelArt update "$@"; }
PARun() { PixelArt run "$@"; }
PAOnce() { PixelArt once "$@"; }
PAValidate() { PixelArt validate "$@"; }
PARender() { PixelArt render "$@"; }
PAIndex() { PixelArt index "$@"; }
PASearch() { PixelArt search "$@"; }
PAAssets() { PixelArt assets "$@"; }
PAAsset() { PixelArt asset "$@"; }
PANewProject() { PixelArt new-project "$@"; }
PAReference() { PixelArt reference "$@"; }
PAReview() { PixelArt review "$@"; }
PAPreflight() { PixelArt preflight "$@"; }
PAExport() { PixelArt export "$@"; }
PATest() { PixelArt test "$@"; }
PACheck() { PixelArt check "$@"; }
PAStatus() { PixelArt status "$@"; }
PAVersion() { PixelArt version "$@"; }
PADoctor() { PixelArt doctor "$@"; }
PAShortcuts() { PixelArt shortcut-check "$@"; }
PASetup() { PixelArt setup "$@"; }
PAStop() { PixelArt stop "$@"; }
PALogs() { PixelArt logs "$@"; }

# Keep the older unprefixed aliases project-scoped to avoid collisions with
# Aster and other Termux projects. Use PixelArt/PA-prefixed shortcuts globally.
EOF

# Generate legacy unprefixed aliases from the existing Aster command registry
# when available; this is optional and must not block Pixel Art installation.
ASTER_MAP="$HOME/Aster/scripts/aster-command-map.json"
if command -v node >/dev/null 2>&1 && [ -f "$ASTER_MAP" ]; then
  WORDS="$(node - "$ASTER_MAP" <<'NODE'
const fs = require('node:fs');
const map = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const words = new Set();
for (const entry of map.commands || []) {
  for (const phrase of [entry.command, ...(entry.synonyms || []), ...(entry.orientations || [])]) {
    const first = String(phrase).trim().split(/\s+/)[0].toLowerCase();
    if (/^[a-z][a-z0-9_]*$/.test(first)) words.add(first);
  }
}
for (const word of [...words].sort()) console.log(word);
NODE
)"
  while IFS= read -r word; do
    [ -n "$word" ] || continue
    title="$(printf '%s' "$word" | awk '{print toupper(substr($0,1,1)) substr($0,2)}')"
    printf '%s() { project_command %q "$@"; }\n' "$title" "$word" >> "$TMP"
  done <<EOF
$WORDS
EOF
fi

for name in Help Update Pull Run Start Once Validate Render Preview Index Catalog Search Find-Asset Assets Asset New-Project Project-New Reference References Review Asset-Review Preflight Audit Export Package Test Tests Check Verify Lint Build Android Release Clean Status Version Doctor Diagnose Shortcuts Setup Stop Logs; do
  lower="$(printf '%s' "$name" | tr '[:upper:]' '[:lower:]')"
  printf '%s() { project_command %q "$@"; }\n' "$name" "$lower" >> "$TMP"
done

cat >> "$TMP" <<'EOF'
# <<< PROJECT-SCOPED COMMANDS <<<
EOF

bash -n "$TMP"
mv "$TMP" "$BASHRC"
chmod 600 "$BASHRC"

echo "Installed Pixel Art Studio shell shortcuts and Termux:Widget entries."
echo "Global entry points: PixelArt <command>, PA <command>, or PAUpdate/PARun/etc."
echo "Widgets now enter $ROOT themselves; they do not depend on Termux's starting directory."
echo "Legacy unprefixed commands remain project-directory-scoped."
echo "Apply changes with: source ~/.bashrc"
echo "Refresh the Termux:Widget shortcut list."
