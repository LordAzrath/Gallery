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

# Launch from the home directory, not the engine directory. The widget must
# enter the canonical project checkout before invoking the dispatcher.
widget_output="$(cd "$TEST_HOME" && printf '\n' | HOME="$TEST_HOME" bash "$TEST_HOME/.shortcuts/Pixel Art Status")"
grep -Fq "PWD=$TEST_HOME/pixel-art-engine" <<< "$widget_output"
grep -Fq 'ARGS: <status>' <<< "$widget_output"

# The global shell wrapper must work from an unrelated current directory,
# preserve arguments, and leave the caller's directory unchanged.
shell_output="$(cd "$TEST_HOME" && HOME="$TEST_HOME" bash --noprofile --norc -c 'source "$HOME/.bashrc"; PixelArt search "blue dragon"; printf "CALLER=%s\n" "$(pwd -P)"')"
grep -Fq "PWD=$TEST_HOME/pixel-art-engine" <<< "$shell_output"
grep -Fq 'ARGS: <search> <blue dragon>' <<< "$shell_output"
grep -Fq "CALLER=$TEST_HOME" <<< "$shell_output"

echo "Termux shortcut integration tests passed."
