# CashewRobotLab — Research Operating System

This repository is the operating system for a master's thesis project:

**"Supervised-Autonomous Mobile Robot for Fallen Cashew Nut Collection and Separation in Unstructured Orchards."**

## Thesis Objectives

1. Design and validate a mobile robot capable of detecting, collecting, and separating fallen cashew nuts from debris in unstructured orchard terrain.
2. Develop a perception pipeline that reliably discriminates nuts from leaves, soil, twigs, and stones under variable outdoor lighting.
3. Develop a navigation stack that covers orchard terrain efficiently while handling unstructured/sloped ground and dynamic obstacles.
4. Design and validate a pickup mechanism and a separation mechanism, evaluated on success rate, cycle time, and damage/loss rate.
5. Define and evaluate a supervised-autonomy interaction model that balances operator workload against system reliability.
6. Produce field-trial evidence and at least one publishable contribution from the work.

Full detail lives in the Obsidian vault: `ObsidianVault/CashewRobotLab/01-Thesis/Thesis Master Page.md` and `Research Questions.md`.

## Research Goals (this repository's job)

- Be the single source of truth for CAD, code, datasets, experiment logs, and thesis writing.
- Keep every experimental claim traceable to a logged experiment, a dataset version, and a code/hardware revision.
- Keep documentation (Obsidian vault) and artifacts (code, CAD, data) cross-linked so nothing valuable lives only in someone's memory.

## Folder Conventions

```
CashewRobotLab/
├── ObsidianVault/CashewRobotLab/   # All documentation, notes, dashboards (see vault's own structure)
├── Projects/                       # Sub-projects / standalone code efforts not part of ROS2_WS
├── ROS2_WS/                        # ROS2 workspace (src/ for packages)
├── CAD/                            # CAD source files, exports (STEP/STL), BOM
├── Datasets/                       # Raw + annotated data, versioned by folder name
├── Simulations/                    # Gazebo worlds, PyBullet scripts, scenario configs
├── Experiments/                    # Experiment run artifacts (logs, plots, raw output) — paired with vault Experiment Logs
├── Papers/                         # Paper drafts, LaTeX/Markdown sources, figures
├── Scripts/                        # Automation scripts (backup, scaffolding)
└── Backups/                        # Local backup archives (see backup.sh)
```

- Every top-level folder has its own `README.md` explaining its contents and conventions.
- Vault notes reference filesystem paths using plain paths (e.g. `Datasets/2026-07-cashew-field-01/`), not vault links, since those folders are outside the vault.
- Filesystem folders/files: no numeric prefixes. Vault folders: numeric prefixes (`00-`, `01-`, …) fix sort order in Obsidian's file explorer — don't renumber existing folders; append new ones at the next free number or file under `03-Knowledge` / `16-Archive`.

## Documentation Standards

- Every new topic note gets frontmatter with at least `tags:`.
- Cross-link liberally using `[[Note Name]]` — an unresolved link is fine, it marks a note worth writing later.
- Every experiment, dataset session, hardware test, meeting, and publication gets a note from the matching template in `ObsidianVault/CashewRobotLab/15-Templates/`. Don't invent ad-hoc formats for things a template already covers.
- Significant design/scope decisions go in `13-Decisions/` using the decision entry format in `Risks and Mitigations.md`, dated in ISO format (YYYY-MM-DD).
- Dashboards (`Home Dashboard.md`, `Thesis Dashboard.md`, etc.) use Dataview queries; install the Dataview community plugin in Obsidian for them to render live. Don't hand-maintain duplicate manual lists in dashboards — let Dataview do it.

## Coding Standards

- Python: use a virtual environment per sub-project (`python3 -m venv .venv`) rather than a single global environment; keep `requirements.txt` or `pyproject.toml` in the project/package root.
- ROS2 packages live under `ROS2_WS/src/`; follow standard ROS2 package layout (`package.xml`, `setup.py`/`CMakeLists.txt`).
- No dead code, no speculative abstractions — this is a thesis codebase where every module should map to something in the thesis document.
- Keep simulation code (Gazebo/PyBullet) in `Simulations/`, not scattered inside `ROS2_WS`, unless it's a ROS2 launch/description file that must live alongside its package.

## Experiment Procedures

1. Before running an experiment, create a note from `Experiment Log Template` (or run `Scripts/create_experiment.sh <name>`), filed in `ObsidianVault/CashewRobotLab/05-Experiments/`.
2. Record the exact code commit hash and dataset version used.
3. Store raw output artifacts (logs, plots, videos) in `Experiments/<experiment-name>/`, and link them from the vault note.
4. If something fails unexpectedly, write a `Failure Analysis Template` note rather than just fixing and moving on — root cause matters more than the immediate patch for a thesis.
5. Update the relevant dashboard is automatic (Dataview queries the folder) — no manual dashboard editing needed.

## Dataset Versioning

- Each dataset collection session gets its own folder: `Datasets/<YYYY-MM-DD>-<short-description>/`.
- Each folder contains a `manifest.md` or reuses the `Dataset Collection Template` note (linked, not duplicated) describing collection method, annotation schema, and known limitations.
- Treat datasets as immutable once referenced by a paper/thesis chapter: new annotations or corrections create a new version folder (`-v2`, `-v3`) rather than mutating in place, so old experiment results stay reproducible.
- Large binary data should use Git LFS (`git lfs install` — see `Scripts/` setup) or stay untracked with a `.gitignore` entry plus a note of where the authoritative copy lives (external drive/cloud), since raw sensor data is usually too large for a plain git repo.

## Git Workflow

- `main`/`master` stays in a working state; use short-lived feature branches for CAD-affecting, mechanism-affecting, or breaking software changes.
- Commit messages: imperative mood, explain *why* not just *what* (e.g. "Add exception-based escalation trigger for low-confidence detections" not "update code").
- Large binaries (CAD exports, raw sensor data, video) belong in Git LFS or excluded via `.gitignore` with the authoritative location documented in the relevant README — don't bloat the repo history with multi-GB blobs.
- Only commit when explicitly asked; don't auto-commit generated notes/scaffolding.

## Decision Logging Procedure

1. When a decision changes scope, design, or research direction, write it in `ObsidianVault/CashewRobotLab/13-Decisions/` using the format:
   ```
   ## [Decision Title] — YYYY-MM-DD
   **Decision:**
   **Rationale:**
   **Alternatives Considered:**
   **Consequences:**
   ```
2. Link the decision note from whatever topic note it affects (e.g., a pickup mechanism redesign links from `Pickup Mechanism.md`).
3. Advisor-meeting decisions get logged the same way, cross-referenced from the corresponding `Meeting Notes` entry.

## Known Environment State

- Docker and Docker Compose plugin are installed; user is already in the `docker` group.
- ROS2 and Gazebo are **not yet installed** as of this writing — install a supported distro (Jazzy on Ubuntu 24.04) deliberately, matching the workspace's target ROS2 version, rather than defaulting to whatever's newest.
- Obsidian is installed via snap.
