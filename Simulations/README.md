# Simulations

Gazebo worlds, PyBullet scripts, and simulation scenario configs.

## Suggested Layout

```
Simulations/
├── gazebo/
│   ├── worlds/       # .world / .sdf orchard environment files
│   └── models/       # Robot and prop models
└── pybullet/
    └── scenarios/    # PyBullet scripts for rapid mechanism prototyping
```

## Conventions

- Gazebo is used for full robot + orchard environment simulation (physics, sensor sim, navigation testing).
- PyBullet is used for rapid manipulation/pickup mechanism prototyping.
- Reference CAD exports from `../CAD/exports/` rather than duplicating mesh files.
- Document each scenario's purpose in `ObsidianVault/CashewRobotLab/09-Simulation/`.
