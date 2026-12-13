#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="$HOME/pixel-art-engine"
[ -d "$ROOT" ] || { echo "Pixel Art Studio checkout not found at $ROOT" >&2; exit 2; }
[ -f "$ROOT/scripts/pixel-art-studio" ] || { echo "Command dispatcher is missing." >&2; exit 2; }
[ -n "${PREFIX:-}" ] || { echo "Run this installer from Termux." >&2; exit 2; }

SHORTCUTS="$HOME/.shortcuts"
mkdir -p "$SHORTCUTS"
write_widget() {
  local label="$1" command="$2" target="$SHORTCUTS/Pixel Art $label"
  cat > "$target" <<EOF
#!/data/data/com.termux/files/usr/bin/bash
ROOT="$ROOT"
HERE="$(pwd -P)"
if [ "$HERE" != "$ROOT" ]; then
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
write_widget "Test" test
write_widget "Check" check
write_widget "Status" status
write_widget "Doctor" doctor
write_widget "Shortcuts" shortcuts

# Rebuild only our marked shell block; keep unrelated user shell config intact.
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
  local here
  here="$(pwd -P)"
  if [ "$here" = "$HOME/Aster" ]; then
    node "$HOME/Aster/scripts/aster-command.js" "$@"
  elif [ "$here" = "$HOME/Eternal-Pixel-Dungeon" ]; then
    sh "$HOME/Eternal-Pixel-Dungeon/scripts/epd" "$@"
  elif [ "$here" = "$HOME/pixel-art-engine" ]; then
    sh "$HOME/pixel-art-engine/scripts/pixel-art-studio" "$@"
  else
    echo "Project command refused: enter ~/Aster, ~/Eternal-Pixel-Dungeon, or ~/pixel-art-engine first." >&2
    return 2
  fi
}
Aster() {
  if [ "$#" -eq 0 ]; then cd "$HOME/Aster"; return; fi
  [ "$(pwd -P)" = "$HOME/Aster" ] || { echo "Aster commands only run from $HOME/Aster" >&2; return 2; }
  node "$HOME/Aster/scripts/aster-command.js" "$@"
}
aster() { Aster "$@"; }
EOF
# Common, prefix-free command names. The active project directory selects the handler.
for name in Help Update Pull Run Start Once Validate Render Preview Test Tests Check Verify Status Version Doctor Diagnose Shortcuts Setup Stop Logs Log; do
  lower="$(printf '%s' "$name" | tr '[:upper:]' '[:lower:]')"
  printf '%s() { project_command %q "$@"; }\n' "$name" "$lower" >> "$TMP"
done
# Aster's existing single-word command entry points remain available in ~/Aster.
for name in Backup UpdateApp Dashboard Health Maintenance Publicity AppSetup CompanionSetup BootSetup Notifications Memory Model; do
  lower="$(printf '%s' "$name" | sed -E 's/([a-z])([A-Z])/\1-\L\2/g' | tr '[:upper:]' '[:lower:]')"
  printf '%s() { project_command %q "$@"; }\n' "$name" "$lower" >> "$TMP"
done
cat >> "$TMP" <<'EOF'
# <<< PROJECT-SCOPED COMMANDS <<<
EOF
mv "$TMP" "$BASHRC"
echo "Installed Pixel Art Studio shell shortcuts and Termux:Widget entries."
echo "Shell commands dispatch only from ~/pixel-art-engine (or the existing Aster/EPD project roots)."
echo "Apply changes with: source ~/.bashrc"
echo "Refresh the Termux:Widget shortcut list."
