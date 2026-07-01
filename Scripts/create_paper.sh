#!/usr/bin/env bash
# Scaffold a new paper: folder under Papers/ + vault note under
# ObsidianVault/CashewRobotLab/05_Drafts/, from the Publication_Notes template.
set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 <paper-short-name>" >&2
  exit 1
fi

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
NAME="$1"
DATE="$(date +%Y-%m-%d)"

PAPER_DIR="$ROOT_DIR/Papers/$NAME"
VAULT_DIR="$ROOT_DIR/ObsidianVault/CashewRobotLab/05_Drafts"
TEMPLATE="$ROOT_DIR/ObsidianVault/CashewRobotLab/08_Templates/Publication_Notes.md"
NOTE="$VAULT_DIR/$NAME.md"

mkdir -p "$PAPER_DIR"/{src,figures,submission} "$VAULT_DIR"

if [[ -f "$NOTE" ]]; then
  echo "Note already exists: $NOTE" >&2
  exit 1
fi

sed \
  -e "s/# Publication Notes: Title/# Publication Notes: $NAME/g" \
  -e "s/{{date}}/$DATE/g" \
  "$TEMPLATE" > "$NOTE"

echo "Created paper folder: $PAPER_DIR"
echo "Created vault note: $NOTE"
