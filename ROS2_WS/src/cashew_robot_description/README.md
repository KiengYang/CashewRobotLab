# cashew_robot_description

URDF/Xacro robot description for the cashew collection mobile robot.

Corresponds to the vault's `URDF Xacro Structure Plan.md` file layout:

| File | Purpose |
|---|---|
| `urdf/robot.urdf.xacro` | Top-level include |
| `urdf/properties.xacro` | Dimension/mass parameters (provisional, see file header) |
| `urdf/materials.xacro` | RViz/Gazebo colors |
| `urdf/base.xacro` | `base_link`, `chassis_link`, sensor mast |
| `urdf/wheels.xacro` | 4 wheel links/joints — **Husky-style skid-steer** for the first sim (see note in `properties.xacro`), not the Phase 2 mecanum plan |
| `urdf/sensors.xacro` | Front/down cameras, LiDAR, IMU, E-stop placeholders |
| `urdf/collector_mount.xacro` | Reserved visual-only envelope for the future collection mechanism |
| `urdf/transmissions.xacro` | `ros2_control` hardware interface (velocity-commanded wheel joints) |
| `urdf/gazebo_plugins.xacro` | `gz_ros2_control` plugin, points at `cashew_robot_gazebo`'s controller config |

All dimensions not yet finalized in Phase 2 CAD are marked provisional — see the header comment in `properties.xacro` before trusting any number here for real hardware.

## Visualize (no sim)

```bash
ros2 launch cashew_robot_bringup display.launch.py
```
