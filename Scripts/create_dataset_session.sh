#!/usr/bin/env bash
# Scaffold a new dataset collection session: folder under Datasets/ + vault note
# under ObsidianVault/CashewRobotLab/06-Datasets/, from Dataset Collection Template.
set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 <dataset-short-description>" >&2
  exit 1
fi

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
NAME="$1"
DATE="$(date +%Y-%m-%d)"
SLUG="${DATE}-${NAME}"

DATA_DIR="$ROOT_DIR/Datasets/$SLUG"
VAULT_DIR="$ROOT_DIR/ObsidianVault/CashewRobotLab/06-Datasets"
TEMPLATE="$ROOT_DIR/ObsidianVault/CashewRobotLab/15-Templates/Dataset Collection Template.md"
NOTE="$VAULT_DIR/$SLUG.md"

mkdir -p "$DATA_DIR"/{raw,annotated}

if [[ -f "$NOTE" ]]; then
  echo "Note already exists: $NOTE" >&2
  exit 1
fi

sed \
  -e "s/{{dataset_name}}/$SLUG/g" \
  "$TEMPLATE" > "$NOTE"

echo "Created dataset folder: $DATA_DIR"
echo "Created vault note: $NOTE"
