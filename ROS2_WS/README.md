# ROS2_WS

ROS2 workspace for the robot's middleware, perception, navigation, and control packages.

**Status:** ROS2 Jazzy + Gazebo Harmonic (gz-sim) installed and working. First-sim packages built and verified — see `ObsidianVault/CashewRobotLab/02_Permanent_Notes/ROS2 Simulation.md` for the full writeup (decisions, known gotchas).

## Layout

```
ROS2_WS/
└── src/
    ├── cashew_robot_description/  # Xacro robot model
    ├── cashew_robot_bringup/      # RViz-only visualization launch
    └── cashew_robot_gazebo/       # gz-sim spawn, controllers, teleop
```

## Build & Run

```bash
source /opt/ros/jazzy/setup.bash
cd ROS2_WS
colcon build --symlink-install
source install/setup.bash

# RViz only, no physics
ros2 launch cashew_robot_bringup display.launch.py

# Full sim (terminal 1)
ros2 launch cashew_robot_gazebo gazebo.launch.py
# Keyboard teleop (terminal 2)
ros2 launch cashew_robot_gazebo teleop.launch.py
```

## Conventions

- One package per subsystem where practical (e.g., future `nut_perception`, `orchard_nav`, `pickup_control`, `separation_control`, `supervisor_interface`).
- Each package follows standard ROS2 layout (`package.xml` + `setup.py` for Python packages, or `CMakeLists.txt` for C++).
- Build with `colcon build` from the `ROS2_WS/` root; source `install/setup.bash` before running nodes.
- Keep Gazebo/PyBullet simulation assets in `../Simulations/`, not inside `src/`, unless it's a launch/description file tightly coupled to a package.
- Document the node graph and topic/message contracts in the vault's `02_Permanent_Notes/ROS2 Simulation.md` and `04_Maps_of_Content/MOC - Robot System.md` as the workspace grows.
