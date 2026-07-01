# Scripts

Automation scripts for this research operating system.

| Script | Purpose |
|---|---|
| `backup.sh` | Archive the repo (excluding large untracked binaries) to `../Backups/` |
| `create_experiment.sh <name>` | Scaffold a new experiment folder + vault note |
| `create_paper.sh <name>` | Scaffold a new paper folder + vault note |
| `create_dataset_session.sh <name>` | Scaffold a new dataset session folder + vault note |

All scripts are run from the repo root, e.g.:

```bash
./Scripts/create_experiment.sh perception-benchmark-v1
```
