# cashew_robot_gazebo

First-sim Gazebo (gz-sim / Gazebo Harmonic) integration: Husky-style 4-wheel
skid-steer, `diff_drive_controller` via `gz_ros2_control`, a flat-ground
world with 13 irregularly placed tree-trunk obstacles for SLAM/Nav2 to map
and plan around (see `cashew_robot_navigation`).

| File | Purpose |
|---|---|
| `worlds/orchard_placeholder.sdf` | Flat ground + 13 irregularly placed, varied-size tree-trunk cylinders (2026-07-02; originally a perfect 3x3 grid, replaced after it was suspected of causing SLAM perceptual aliasing -- see `cashew_robot_navigation`'s README). The real orchard world (soil texture, actual tree/canopy models, slope, fallen cashews) is a later Phase 4 deliverable. |
| `config/controllers.yaml` | `controller_manager` + `diff_drive_controller` params, loaded by the `gz_ros2_control` plugin in `cashew_robot_description`. |
| `config/bridge.yaml` | `ros_gz_bridge` topic map: `/clock` and the camera/LiDAR/IMU sensor topics (Gazebo -> ROS2 only; `/cmd_vel` and `/odom` are already native ROS2 via `gz_ros2_control`). |
| `launch/gazebo.launch.py` | Starts gz-sim with the world, spawns the robot from `/robot_description`, starts the bridge, spawns `joint_state_broadcaster` + `diff_drive_controller`. Sets `GZ_IP=127.0.0.1` (gz-transport discovery fix, see below). Runs **headless by default** (`headless:=true`) -- the gz-sim GUI alone dropped `real_time_factor` to ~0.33 on this machine, which broke a long chain of Nav2 timing assumptions (see `cashew_robot_navigation`'s README). Pass `headless:=false` to get the GUI back for visual debugging. |
| `launch/teleop.launch.py` | `teleop_twist_keyboard` -> `twist_stamper` -> `/diff_drive_controller/cmd_vel` (this `diff_drive_controller` version only accepts `TwistStamped`, not plain `Twist`). Run in a separate terminal (it needs an interactive TTY). |

## Run

```bash
# terminal 1
ros2 launch cashew_robot_gazebo gazebo.launch.py

# terminal 2, once the robot has spawned and controllers are active
ros2 launch cashew_robot_gazebo teleop.launch.py
```

## Sanity checks

```bash
ros2 control list_controllers
ros2 topic echo /scan --once --full-length   # --full-length matters: default echo truncates the ranges array
ros2 topic hz /camera_front/image_raw
ros2 run tf2_tools view_frames   # confirm TF tree matches Sensor Mounting and TF Frames.md
```
