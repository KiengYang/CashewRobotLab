#!/usr/bin/env bash
# Scaffold a new experiment: artifact folder under Experiments/ + vault note under
# ObsidianVault/CashewRobotLab/07_Data/, from the Experiment_Log template.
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
VAULT_DIR="$ROOT_DIR/ObsidianVault/CashewRobotLab/07_Data"
TEMPLATE="$ROOT_DIR/ObsidianVault/CashewRobotLab/08_Templates/Experiment_Log.md"
NOTE="$VAULT_DIR/$SLUG.md"

mkdir -p "$ARTIFACT_DIR" "$VAULT_DIR"

if [[ -f "$NOTE" ]]; then
  echo "Note already exists: $NOTE" >&2
  exit 1
fi

sed \
  -e "s/# Experiment Title/# $NAME/g" \
  -e "s/{{date}}/$DATE/g" \
  "$TEMPLATE" > "$NOTE"

echo "Created artifact folder: $ARTIFACT_DIR"
echo "Created vault note: $NOTE"
