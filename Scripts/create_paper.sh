#!/usr/bin/env bash
# Scaffold a new paper: folder under Papers/ + vault note under
# ObsidianVault/CashewRobotLab/10-Publications/, from Publication Notes Template.
set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 <paper-short-name>" >&2
  exit 1
fi

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
NAME="$1"

PAPER_DIR="$ROOT_DIR/Papers/$NAME"
VAULT_DIR="$ROOT_DIR/ObsidianVault/CashewRobotLab/10-Publications"
TEMPLATE="$ROOT_DIR/ObsidianVault/CashewRobotLab/15-Templates/Publication Notes Template.md"
NOTE="$VAULT_DIR/$NAME.md"

mkdir -p "$PAPER_DIR"/{src,figures,submission}

if [[ -f "$NOTE" ]]; then
  echo "Note already exists: $NOTE" >&2
  exit 1
fi

sed \
  -e "s/{{paper_title}}/$NAME/g" \
  "$TEMPLATE" > "$NOTE"

echo "Created paper folder: $PAPER_DIR"
echo "Created vault note: $NOTE"
