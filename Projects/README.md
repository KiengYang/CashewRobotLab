# Projects

Standalone sub-projects and code efforts that support the thesis but aren't part of the main ROS2 workspace (e.g., dataset tooling, standalone perception model training scripts, analysis notebooks).

## Conventions

- One subdirectory per project: `Projects/<project-name>/`.
- Each project gets its own Python virtual environment (`python3 -m venv .venv`) and `requirements.txt`.
- If a project matures into a ROS2 package, move it into `../ROS2_WS/src/` rather than duplicating it.
- Link each project from its relevant vault note (e.g., a perception training project links from `Perception System.md`).
