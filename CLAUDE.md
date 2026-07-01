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

Full detail lives in the Obsidian vault: `ObsidianVault/CashewRobotLab/03_Projects/Project - Cashew Mobile Robot.md`, `04_Maps_of_Content/MOC - Robot System.md`, and `05_Drafts/Research Questions and Gaps.md`.

## Research Goals (this repository's job)

- Be the single source of truth for CAD, code, datasets, experiment logs, and thesis writing.
- Keep every experimental claim traceable to a logged experiment, a dataset version, and a code/hardware revision.
- Keep documentation (Obsidian vault) and artifacts (code, CAD, data) cross-linked so nothing valuable lives only in someone's memory.

## Folder Conventions

```
CashewRobotLab/
├── ObsidianVault/CashewRobotLab/   # Research vault — see its own structure below
├── Projects/                       # Sub-projects / standalone code efforts not part of ROS2_WS
├── ROS2_WS/                        # ROS2 workspace (src/ for packages)
├── CAD/
│   ├── source/                     # Native/exchange CAD files (STEP, SolidWorks, Fusion360) — Git LFS tracked
│   └── exports/                    # Regenerable exports (STL, DXF) — not tracked in git
├── Datasets/                       # Raw + annotated data, versioned by folder name — not tracked in git
├── Simulations/                    # Gazebo worlds, PyBullet scripts, scenario configs
├── Experiments/                    # Experiment run artifacts (logs, plots, raw output)
├── Papers/                         # Paper drafts, LaTeX/Markdown sources, figures
├── Scripts/                        # Automation scripts (backup, scaffolding)
└── Backups/                        # Local backup archives (see backup.sh)
```

### Obsidian vault structure (`ObsidianVault/CashewRobotLab/`)

This is a Zettelkasten-style research vault (not a numbered project-management vault). Its own `AGENTS.md` and `README.md` are authoritative for how to use it day to day; the summary below is just for orientation:

| Folder | Purpose |
|---|---|
| `00_Inbox` | Raw ideas, unsorted notes, pasted sources |
| `01_Literature_Notes` | One note per paper/source (`AuthorYear - Short Title.md`) |
| `02_Permanent_Notes` | Atomic concept notes (`Concept - specific idea.md`) |
| `03_Projects` | Active research projects, phase plans, literature review matrix |
| `04_Maps_of_Content` | Topic hub notes (`MOC - Topic.md`) |
| `05_Drafts` | Manuscript drafts, publication notes, research questions |
| `06_Methods` | Reusable equations, modeling methods, ROS2/CAD/math notes |
| `07_Data` | Experiment logs, result tables, dataset collection notes |
| `08_Templates` | Reusable Obsidian templates (Experiment_Log, Dataset_Collection, Meeting_Notes, Weekly_Progress_Report, Failure_Analysis, Hardware_Test_Report, Publication_Notes, Thesis_Chapter_Notes, Research_Project, Literature_Note) |
| `09_Agents` | Codex/Claude agent prompts for research subtasks |
| `99_Archive` | Old or inactive material |

- Every top-level filesystem folder has its own `README.md` explaining its contents and conventions.
- Filesystem folders (CAD, Datasets, etc.) use plain names, no numeric prefixes. Vault folders keep their existing `00_`–`09_`/`99_` prefixes — don't renumber; extend within an existing folder or add to `99_Archive` for deprecated material.
- Vault notes reference filesystem paths using plain paths (e.g. `Datasets/2026-07-cashew-field-01/`), not vault links, since those folders are outside the vault.

## Documentation Standards

Follow the vault's own `AGENTS.md` (frontmatter schemas, citation rules, note naming, editing rules). Key points:

- Literature notes use `type: literature` frontmatter with `status: unread | reading | summarized | synthesized`.
- Permanent notes use `type: permanent` frontmatter with `status: seedling | growing | evergreen`.
- Never fabricate paper details (authors, dates, DOI, results). Mark missing bibliographic metadata `unknown`.
- Cross-link liberally using `[[Note Name]]` — an unresolved link is fine, it marks a note worth writing later.
- Every experiment, dataset session, hardware test, meeting, and publication gets a note from the matching template in `08_Templates/`. Don't invent ad-hoc formats for things a template already covers.
- Significant design/scope decisions go in the relevant `Project - ...` or `Phase ...` note's Decisions table, dated in ISO format (YYYY-MM-DD).

## Coding Standards

- Python: use a virtual environment per sub-project (`python3 -m venv .venv`) rather than a single global environment; keep `requirements.txt` or `pyproject.toml` in the project/package root.
- ROS2 packages live under `ROS2_WS/src/`; follow standard ROS2 package layout (`package.xml`, `setup.py`/`CMakeLists.txt`).
- No dead code, no speculative abstractions — this is a thesis codebase where every module should map to something in the thesis document.
- Keep simulation code (Gazebo/PyBullet) in `Simulations/`, not scattered inside `ROS2_WS`, unless it's a ROS2 launch/description file that must live alongside its package.

## Experiment Procedures

1. Before running an experiment, create a note from the `Experiment_Log` template (or run `Scripts/create_experiment.sh <name>`), filed in `ObsidianVault/CashewRobotLab/07_Data/`.
2. Record the exact code commit hash and dataset version used.
3. Store raw output artifacts (logs, plots, videos) in `Experiments/<date>-<experiment-name>/`, and link them from the vault note.
4. If something fails unexpectedly, write a `Failure_Analysis` note rather than just fixing and moving on — root cause matters more than the immediate patch for a thesis.

## Dataset Versioning

- Each dataset collection session gets its own folder: `Datasets/<YYYY-MM-DD>-<short-description>/`, scaffolded via `Scripts/create_dataset_session.sh <name>` alongside a matching `Dataset_Collection`-based note in `07_Data/`.
- Treat datasets as immutable once referenced by a paper/thesis chapter: new annotations or corrections create a new version folder (`-v2`, `-v3`) rather than mutating in place, so old experiment results stay reproducible.
- `Datasets/` is git-ignored (raw sensor data is too large for plain git); the authoritative copy's location (external drive/cloud) should be documented in the dataset's vault note.

## Git Workflow

- `master` stays in a working state; use short-lived feature branches for CAD-affecting, mechanism-affecting, or breaking software changes.
- Commit messages: imperative mood, explain *why* not just *what* (e.g. "Add exception-based escalation trigger for low-confidence detections" not "update code").
- Large binaries: CAD files under `CAD/source/` (STEP, SolidWorks, Fusion360) are tracked via **Git LFS** (see `.gitattributes`). `CAD/exports/`, `Datasets/`, and `Backups/*.tar.gz` are git-ignored instead — they're regenerable or too large even for LFS.
- Only commit when explicitly asked; don't auto-commit generated notes/scaffolding.

## Decision Logging Procedure

1. When a decision changes scope, design, or research direction, add a row to the Decisions table in the relevant `Project - ...` note (e.g. `03_Projects/Project - Cashew Mobile Robot.md`) or the active Phase note, dated in ISO format (YYYY-MM-DD): Decision / Reason.
2. Link the decision from whatever topic note it affects (e.g., a separation-mechanism redesign links from `02_Permanent_Notes/Cashew Nut Separation Mechanism.md`).
3. Advisor-meeting decisions get logged the same way, cross-referenced from the corresponding `Meeting_Notes`-based entry.

## Known Environment State

- Docker and Docker Compose plugin are installed; user is already in the `docker` group.
- ROS2 Jazzy + Gazebo Harmonic (gz-sim) are installed. `ROS2_WS/` has a working first-sim build (Husky-style skid-steer) — see `ObsidianVault/CashewRobotLab/02_Permanent_Notes/ROS2 Simulation.md` for the full decision log and known gotchas (GZ_IP, ABI-mismatch-after-partial-apt-upgrade, `timeout -k`, spawner-vs-auto-load).
- Keep all `ros-jazzy-*` packages on the same apt snapshot — installing new ROS2 packages without also running a full `apt upgrade` can reintroduce an ABI mismatch (symbol lookup errors) between the base desktop install and newly-added packages.
- This network blocks apt's default User-Agent (`Debian APT-HTTP/1.3`) with 403s on some mirrors while identical requests with a browser UA succeed; `/etc/apt/apt.conf.d/99custom-user-agent` overrides it to a browser-like string. If apt update starts failing with 403s again, check that file is still in place.
- Obsidian is installed via snap. Community plugins already configured in the vault: Dataview, Excalidraw, ExcaliBrain.
- CAD source lives at `CAD/source/robot-cashew.step` (Git LFS tracked).
