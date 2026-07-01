# Backups

Local backup archives produced by `Scripts/backup.sh`.

## Conventions

- Backups are timestamped tarballs: `cashewrobotlab-backup-<YYYY-MM-DD-HHMMSS>.tar.gz`.
- This folder is for local convenience only — it is not a substitute for off-machine backups (external drive / cloud) of `Datasets/` and `CAD/exports/`.
- Consider excluding this folder from git (large binary archives) via `.gitignore` if it grows large.
