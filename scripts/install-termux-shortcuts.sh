#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="$(CDPATH= cd -- "$HOME/pixel-art-engine" && pwd -P)"
[ -d "$ROOT" ] || { echo "Pixel Art Studio checkout not found at $ROOT" >&2; exit 2; }
[ -f "$ROOT/scripts/pixel-art-studio" ] || { echo "Command dispatcher is missing." >&2; exit 2; }
[ -n "${PREFIX:-}" ] || { echo "Run this installer from Termux." >&2; exit 2; }
command -v node >/dev/null 2>&1 || { echo "Node.js is required for the shared Aster command registry." >&2; exit 2; }

SHORTCUTS="$HOME/.shortcuts"
mkdir -p "$SHORTCUTS"
write_widget() {
  local label="$1" command="$2" target
  target="$SHORTCUTS/Pixel Art $label"
  cat > "$target" <<EOF
#!/data/data/com.termux/files/usr/bin/bash
ROOT="$ROOT"
HERE="\$(pwd -P)"
if [ "\$HERE" != "\$ROOT" ]; then
  echo "Pixel Art Studio widget requires the current directory to be $ROOT"
  echo "Open Termux in that directory, then run this widget again."
  read -r -p "Press Enter to close... " _
  exit 2
fi
sh "$ROOT/scripts/pixel-art-studio" "$command"
RESULT=\$?
echo
echo "Pixel Art Studio command finished with exit code \$RESULT."
read -r -p "Press Enter to close... " _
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
write_widget "Shortcuts" shortcuts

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
    echo "Project command refused: enter ~/Aster, ~/Eternal-Pixel-Dungeon, or ~/pixel-art-engine first." >&2
    return 2
  fi
}
Aster() {
  local aster_root here
  aster_root="$(CDPATH= cd -- "$HOME/Aster" 2>/dev/null && pwd -P)" || { echo "Aster checkout not found." >&2; return 2; }
  if [ "$#" -eq 0 ]; then cd "$aster_root"; return; fi
  here="$(pwd -P)"
  [ "$here" = "$aster_root" ] || { echo "Aster commands only run from $aster_root" >&2; return 2; }
  node "$aster_root/scripts/aster-command.js" "$@"
}
aster() { Aster "$@"; }
EOF
WORDS="$(node - "$HOME/Aster/scripts/aster-command-map.json" <<'NODE'
const fs = require('node:fs');
const map = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const words = new Set();
for (const entry of map.commands) {
  for (const phrase of [entry.command, ...(entry.synonyms || []), ...(entry.orientations || [])]) {
    const first = phrase.trim().split(/\s+/)[0].toLowerCase();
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
for name in Help Update Pull Deps Run Start Once Validate Render Preview Index Catalog Search Find-Asset Assets Asset New-Project Project-New Reference References Review Asset-Review Preflight Audit Export Package Test Tests Check Verify Lint Build Android Release Clean Status Version Doctor Diagnose Shortcuts Setup Stop Logs Log; do
  lower="$(printf '%s' "$name" | tr '[:upper:]' '[:lower:]')"
  printf '%s() { project_command %q "$@"; }\n' "$name" "$lower" >> "$TMP"
done
cat >> "$TMP" <<'EOF'
# <<< PROJECT-SCOPED COMMANDS <<<
EOF
mv "$TMP" "$BASHRC"
echo "Installed Pixel Art Studio V6 Final shell shortcuts and Termux:Widget entries."
echo "The shared shell dispatcher recognises ~/Aster, ~/Eternal-Pixel-Dungeon and ~/pixel-art-engine."
echo "Commands refuse to run outside a recognised project directory."
echo "Apply changes with: source ~/.bashrc"
echo "Refresh the Termux:Widget shortcut list."
