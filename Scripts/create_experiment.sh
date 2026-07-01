#!/usr/bin/env bash
# Scaffold a new experiment: artifact folder under Experiments/ + vault note under
# ObsidianVault/CashewRobotLab/05-Experiments/, from Experiment Log Template.
set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 <experiment-name>" >&2
  exit 1
fi

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
NAME="$1"
DATE="$(date +%Y-%m-%d)"
SLUG="${DATE}-${NAME}"

ARTIFACT_DIR="$ROOT_DIR/Experiments/$SLUG"
VAULT_DIR="$ROOT_DIR/ObsidianVault/CashewRobotLab/05-Experiments"
TEMPLATE="$ROOT_DIR/ObsidianVault/CashewRobotLab/15-Templates/Experiment Log Template.md"
NOTE="$VAULT_DIR/$SLUG.md"

mkdir -p "$ARTIFACT_DIR"

if [[ -f "$NOTE" ]]; then
  echo "Note already exists: $NOTE" >&2
  exit 1
fi

sed \
  -e "s/{{title}}/$NAME/g" \
  -e "s/{{date}}/$DATE/g" \
  "$TEMPLATE" > "$NOTE"

echo "Created artifact folder: $ARTIFACT_DIR"
echo "Created vault note: $NOTE"
