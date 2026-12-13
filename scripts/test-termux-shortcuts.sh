#!/usr/bin/env bash
set -Eeuo pipefail
REPO_ROOT="$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd -P)"
TEST_HOME="$(mktemp -d)"
trap 'rm -rf "$TEST_HOME"' EXIT

mkdir -p "$TEST_HOME/pixel-art-engine/scripts"
cat > "$TEST_HOME/pixel-art-engine/scripts/pixel-art-studio" <<'EOF'
#!/usr/bin/env sh
printf 'PWD=%s\n' "$(pwd -P)"
printf 'ARGS:'
for arg in "$@"; do printf ' <%s>' "$arg"; done
printf '\n'
EOF
chmod +x "$TEST_HOME/pixel-art-engine/scripts/pixel-art-studio"
printf '# user-config-preserve\n' > "$TEST_HOME/.bashrc"

HOME="$TEST_HOME" PREFIX=/tmp bash "$REPO_ROOT/scripts/install-termux-shortcuts.sh" >/dev/null
grep -Fq '# user-config-preserve' "$TEST_HOME/.bashrc"

# Installation is idempotent: a second run must not duplicate the managed block.
HOME="$TEST_HOME" PREFIX=/tmp bash "$REPO_ROOT/scripts/install-termux-shortcuts.sh" >/dev/null
[ "$(grep -Fc '# >>> PROJECT-SCOPED COMMANDS >>>' "$TEST_HOME/.bashrc")" -eq 1 ]
[ "$(grep -Fc '# <<< PROJECT-SCOPED COMMANDS <<<' "$TEST_HOME/.bashrc")" -eq 1 ]
bash -n "$TEST_HOME/.bashrc"

for widget in "$TEST_HOME"/.shortcuts/Pixel\ Art\ *; do
  [ -f "$widget" ]
  bash -n "$widget"
done

# Launch every widget from the home directory, not the engine directory.
# Each one must enter the canonical project checkout before dispatching.
for pair in "Help:help" "Update:update" "Run:run" "Once:once" "Index:index" "Assets:assets" "Preflight:preflight" "Test:test" "Check:check" "Status:status" "Doctor:doctor" "Shortcuts:shortcut-check"; do
  label="${pair%%:*}"
  command="${pair#*:}"
  widget_output="$(cd "$TEST_HOME" && printf '\n' | HOME="$TEST_HOME" bash "$TEST_HOME/.shortcuts/Pixel Art $label")"
  grep -Fq "PWD=$TEST_HOME/pixel-art-engine" <<< "$widget_output"
  grep -Fq "ARGS: <$command>" <<< "$widget_output"
done

# Global shell wrappers must work from an unrelated current directory,
# preserve arguments, and leave the caller's directory unchanged.
shell_output="$(cd "$TEST_HOME" && HOME="$TEST_HOME" bash --noprofile --norc -c 'source "$HOME/.bashrc"; PixelArt search "blue dragon"; printf "CALLER=%s\n" "$(pwd -P)"')"
grep -Fq "PWD=$TEST_HOME/pixel-art-engine" <<< "$shell_output"
grep -Fq 'ARGS: <search> <blue dragon>' <<< "$shell_output"
grep -Fq "CALLER=$TEST_HOME" <<< "$shell_output"

pa_output="$(cd "$TEST_HOME" && HOME="$TEST_HOME" bash --noprofile --norc -c 'source "$HOME/.bashrc"; PA status')"
grep -Fq "PWD=$TEST_HOME/pixel-art-engine" <<< "$pa_output"
grep -Fq 'ARGS: <status>' <<< "$pa_output"

shortcut_functions="$(HOME="$TEST_HOME" bash --noprofile --norc -c 'source "$HOME/.bashrc"; for fn in PAHelp PAUpdate PARun PAOnce PAValidate PARender PAIndex PASearch PAAssets PAAsset PANewProject PAReference PAReview PAPreflight PAExport PATest PACheck PAStatus PAVersion PADoctor PAShortcuts PASetup PAStop PALogs; do declare -F "$fn" >/dev/null || exit 1; done')"

echo "Termux shortcut integration tests passed."
