#!/usr/bin/env bash
# Archive the CashewRobotLab repo to Backups/, excluding heavy/regenerable content.
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BACKUP_DIR="$ROOT_DIR/Backups"
TIMESTAMP="$(date +%Y-%m-%d-%H%M%S)"
ARCHIVE_NAME="cashewrobotlab-backup-${TIMESTAMP}.tar.gz"

mkdir -p "$BACKUP_DIR"

tar \
  --exclude="Backups" \
  --exclude=".git" \
  --exclude="**/.venv" \
  --exclude="**/venv" \
  --exclude="ROS2_WS/build" \
  --exclude="ROS2_WS/install" \
  --exclude="ROS2_WS/log" \
  --exclude="**/__pycache__" \
  -czf "$BACKUP_DIR/$ARCHIVE_NAME" \
  -C "$ROOT_DIR/.." "$(basename "$ROOT_DIR")"

echo "Backup created: $BACKUP_DIR/$ARCHIVE_NAME"
du -h "$BACKUP_DIR/$ARCHIVE_NAME"
