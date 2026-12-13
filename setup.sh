#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
pkg install python python-pillow -y
mkdir -p "$HOME/.config/pixel-art-studio"
chmod 700 "$HOME/.config/pixel-art-studio"
TOKEN_FILE="$HOME/.config/pixel-art-studio/github.env"
if [ ! -s "$TOKEN_FILE" ]; then
  printf 'Fine-grained GitHub token (Contents: Read and write for LordAzrath/Gallery): '
  read -rs TOKEN
  printf '\n'
  if [ -z "$TOKEN" ]; then echo "No token entered; setup cancelled."; exit 1; fi
  umask 077
  printf 'GITHUB_TOKEN=%s\n' "$TOKEN" > "$TOKEN_FILE"
  unset TOKEN
  chmod 600 "$TOKEN_FILE"
else
  echo "Existing GitHub credential file found; leaving it untouched."
fi
cat > config.json <<EOF
{
  "owner": "LordAzrath",
  "repo": "Gallery",
  "poll_seconds": 30,
  "token_file": "$TOKEN_FILE"
}
EOF
chmod 600 config.json
mkdir -p Inbox/jobs Inbox/status Projects Manifest
echo "Setup complete. Run ./run.sh to start the job runner."
