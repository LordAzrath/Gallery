#!/usr/bin/env bash
set -Eeuo pipefail
REPO_ROOT="$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd -P)"
TEST_HOME="$(mktemp -d)"
trap 'rm -rf "$TEST_HOME"' EXIT

mkdir -p "$TEST_HOME/pixel-art-engine/scripts" "$TEST_HOME/prefix/bin"
cat > "$TEST_HOME/pixel-art-engine/scripts/pixel-art-studio" <<'EOF'
#!/usr/bin/env sh
printf 'PWD=%s\n' "$(pwd -P)"
printf 'ARGS:'
for arg in "$@"; do printf ' <%s>' "$arg"; done
printf '\n'
EOF
cp "$REPO_ROOT/scripts/project-shortcut-dispatch.sh" "$TEST_HOME/pixel-art-engine/scripts/project-shortcut-dispatch.sh"
chmod +x "$TEST_HOME/pixel-art-engine/scripts/pixel-art-studio"
: > "$TEST_HOME/pixel-art-engine/pixel_art_v3.py"
cat > "$TEST_HOME/.bashrc" <<'EOF'
# user-config-preserve
# >>> ASTER PREFIX >>>
aster_test_sentinel() { :; }
# <<< ASTER PREFIX <<<
# >>> ETERNAL PREFIX >>>
eternal_test_sentinel() { :; }
# <<< ETERNAL PREFIX <<<
EOF

HOME="$TEST_HOME" PREFIX="$TEST_HOME/prefix" bash "$REPO_ROOT/scripts/install-termux-shortcuts.sh" >/dev/null
grep -Fq '# user-config-preserve' "$TEST_HOME/.bashrc"
grep -Fq 'aster_test_sentinel' "$TEST_HOME/.bashrc"
grep -Fq 'eternal_test_sentinel' "$TEST_HOME/.bashrc"

# Installation is idempotent and preserves the other projects' prefix blocks.
HOME="$TEST_HOME" PREFIX="$TEST_HOME/prefix" bash "$REPO_ROOT/scripts/install-termux-shortcuts.sh" >/dev/null
[ "$(grep -Fc '# >>> PIXEL ART PREFIX >>>' "$TEST_HOME/.bashrc")" -eq 1 ]
[ "$(grep -Fc '# <<< PIXEL ART PREFIX <<<' "$TEST_HOME/.bashrc")" -eq 1 ]
bash -n "$TEST_HOME/.bashrc"

for widget in "$TEST_HOME"/.shortcuts/Pixel\ Art\ *; do
  [ -f "$widget" ]
  [ -x "$widget" ]
  grep -Fq 'exec bash -l' "$widget"
  bash -n "$widget"
done

for pair in "Help:help" "Update:update" "Run:run" "Once:once" "Index:index" "Assets:assets" "Preflight:preflight" "Test:test" "Check:check" "Status:status" "Doctor:doctor" "Shortcuts:shortcut-check"; do
  label="${pair%%:*}"
  command="${pair#*:}"
  output="$(cd "$TEST_HOME" && printf '\n' | HOME="$TEST_HOME" bash "$TEST_HOME/.shortcuts/Pixel Art $label")"
  grep -Fq "PWD=$TEST_HOME/pixel-art-engine" <<< "$output"
  grep -Fq "ARGS: <$command>" <<< "$output"
done

shell_output="$(cd "$TEST_HOME" && HOME="$TEST_HOME" bash --noprofile --norc -c 'source "$HOME/.bashrc"; PixelArt search "blue dragon"; printf "CALLER=%s\n" "$(pwd -P)"')"
grep -Fq "PWD=$TEST_HOME/pixel-art-engine" <<< "$shell_output"
grep -Fq 'ARGS: <search> <blue dragon>' <<< "$shell_output"
grep -Fq "CALLER=$TEST_HOME/pixel-art-engine" <<< "$shell_output"

pixel_output="$(cd "$TEST_HOME" && HOME="$TEST_HOME" bash --noprofile --norc -c 'source "$HOME/.bashrc"; Pixel search "blue dragon"; printf "CALLER=%s\\n" "$(pwd -P)"')"
grep -Fq "PWD=$TEST_HOME/pixel-art-engine" <<< "$pixel_output"
grep -Fq 'ARGS: <search> <blue dragon>' <<< "$pixel_output"
grep -Fq "CALLER=$TEST_HOME/pixel-art-engine" <<< "$pixel_output"

lower_pixel_output="$(cd "$TEST_HOME" && HOME="$TEST_HOME" bash --noprofile --norc -c 'source "$HOME/.bashrc"; pixel status')"
grep -Fq "PWD=$TEST_HOME/pixel-art-engine" <<< "$lower_pixel_output"
grep -Fq 'ARGS: <status>' <<< "$lower_pixel_output"

pa_output="$(cd "$TEST_HOME" && HOME="$TEST_HOME" bash --noprofile --norc -c 'source "$HOME/.bashrc"; PA status')"
pixel_bare_output="$(cd "$TEST_HOME" && HOME="$TEST_HOME" bash --noprofile --norc -c 'source "$HOME/.bashrc"; Pixel; printf "CALLER=%s\\n" "$(pwd -P)"')"
grep -Fq "CALLER=$TEST_HOME/pixel-art-engine" <<< "$pixel_bare_output"
grep -Fq "PWD=$TEST_HOME/pixel-art-engine" <<< "$pa_output"
grep -Fq 'ARGS: <status>' <<< "$pa_output"

open_output="$(cd "$TEST_HOME" && HOME="$TEST_HOME" bash --noprofile --norc -c 'source "$HOME/.bashrc"; PixelArt; printf "CALLER=%s\n" "$(pwd -P)"')"
grep -Fq "CALLER=$TEST_HOME/pixel-art-engine" <<< "$open_output"

HOME="$TEST_HOME" bash --noprofile --norc -c 'source "$HOME/.bashrc"; for fn in Pixel pixel PixelArt pixelart PA PAHelp PAUpdate PARun PAOnce PAValidate PARender PAIndex PASearch PAAssets PAAsset PANewProject PAReference PAReview PAPreflight PAExport PATest PACheck PAStatus PAVersion PADoctor PAShortcuts PASetup PAStop PALogs; do declare -F "$fn" >/dev/null || exit 1; done'
wrapper_out="$(cd "$TEST_HOME/pixel-art-engine" && HOME="$TEST_HOME" "$TEST_HOME/prefix/bin/Render" sample.json)"
grep -Fq "PWD=$TEST_HOME/pixel-art-engine" <<< "$wrapper_out"
grep -Fq "ARGS: <render> <sample.json>" <<< "$wrapper_out"
wrapper_out="$(cd "$TEST_HOME/pixel-art-engine" && HOME="$TEST_HOME" "$TEST_HOME/prefix/bin/Update")"
grep -Fq "ARGS: <update>" <<< "$wrapper_out"
wrapper_out="$(cd "$TEST_HOME/pixel-art-engine" && HOME="$TEST_HOME" "$TEST_HOME/prefix/bin/Help")"
grep -Fq "ARGS: <help>" <<< "$wrapper_out"

echo "Pixel Art Termux shortcut integration tests passed."
