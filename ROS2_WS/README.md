# ROS2_WS

ROS2 workspace for the robot's middleware, perception, navigation, and control packages.

**Status:** ROS2 is not yet installed on this machine. Install a distro matching Ubuntu 24.04 (Jazzy is the current LTS target) before building this workspace — see `CLAUDE.md` "Known Environment State".

## Layout

```
ROS2_WS/
└── src/          # ROS2 packages live here
```

## Conventions

- One package per subsystem where practical (e.g., `nut_perception`, `orchard_nav`, `pickup_control`, `separation_control`, `supervisor_interface`).
- Each package follows standard ROS2 layout (`package.xml` + `setup.py` for Python packages, or `CMakeLists.txt` for C++).
- Build with `colcon build` from the `ROS2_WS/` root; source `install/setup.bash` before running nodes.
- Keep Gazebo/PyBullet simulation assets in `../Simulations/`, not inside `src/`, unless it's a launch/description file tightly coupled to a package.
- Document the node graph and topic/message contracts in `ObsidianVault/CashewRobotLab/08-Software/System Architecture.md` as the workspace grows.
