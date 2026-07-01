# Datasets

Raw and annotated data collected for perception model training/evaluation and other experiments.

## Conventions

- One folder per collection session: `Datasets/<YYYY-MM-DD>-<short-description>/`.
- Pair every folder with a note using `ObsidianVault/CashewRobotLab/15-Templates/Dataset Collection Template.md`, filed in `06-Datasets/`.
- Treat a dataset as immutable once used in a logged experiment or paper — corrections/additions create a new version folder (`-v2`) rather than mutating in place.
- Large datasets: use Git LFS or keep untracked with a `.gitignore` entry, documenting the authoritative storage location (external drive, cloud bucket) in the folder's own `manifest.md`.
- Use `Scripts/create_dataset_session.sh <name>` to scaffold a new session folder + vault note together.
