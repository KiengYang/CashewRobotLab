---
type: permanent
status: seedling
tags: [ros2, gazebo, simulation, robotics, cashew-robot, graph-view]
created: 2026-06-23
source_notes:
---

# ROS2 Simulation

ROS2 simulation is the use of ROS2 packages, robot descriptions, simulated sensors, and physics environments such as Gazebo to test robot behavior before field deployment.

## In This Project
Simulation should support the CAD/URDF pipeline, orchard navigation, perception experiments, collection-system concepts, and evaluation logging.

## Simulation Elements
- URDF/Xacro robot model
- Gazebo orchard world
- Simulated RGB/RGB-D/LiDAR/IMU/wheel odometry
- Nav2 or navigation stack configuration
- rosbag logging
- Evaluation scenarios

## Connected Notes
- [[Research Roadmap]]
- [[MOC - Methods]]
- [[MOC - Robot System]]
- [[SLAM and Navigation]]
- [[Math Model and State Space]]
- [[Control and Stability]]
- [[Locomotion System]]

## Decision: ROS2 Distribution and Gazebo Version — 2026-07-01
**Decision:** ROS2 Jazzy Jalisco + Gazebo Harmonic (gz-sim), the pairing matching Ubuntu 24.04 Noble (both LTS).
**Rationale:** Jazzy is supported through 2029, matching the dev machine's Ubuntu 24.04; Gazebo Harmonic is its designated companion (modern gz-sim, not Gazebo-classic).
**Alternatives considered:** ROS2 Kilted (newer, non-LTS, shorter support window) — rejected for a multi-year thesis project.
**Consequences:** `ROS2_WS/` now targets Jazzy/Harmonic APIs specifically (e.g. `gz_ros2_control`, `ros_gz_bridge`); resolves the "Choose ROS2 distribution" TODO below.

## First Sim Build — 2026-07-01
A working first-sim ROS2 workspace exists in `ROS2_WS/src/`:
- `cashew_robot_description`: Xacro model matching the frames from `Sensor Mounting and TF Frames.md` and `URDF Xacro Structure Plan.md` (`base_link`, `chassis_link`, 4 wheel links, camera/lidar/imu/estop links, collector mount reservation). Dimensions are provisional (see file header in `properties.xacro`).
- `cashew_robot_bringup`: RViz-only visualization launch (no physics).
- `cashew_robot_gazebo`: gz-sim spawn into a placeholder world (not yet the real orchard world), `ros_gz_bridge` for camera/lidar/imu/clock topics, `diff_drive_controller` via `gz_ros2_control`. Both `camera_front/image_raw` and `camera_down/image_raw` publish real image data (confirmed streaming) -- no perception/detection pipeline reads them yet, that's a separate, not-yet-started roadmap item.

**World update — 2026-07-02:** replaced the flat ground + perfect 3x3 tree grid with flat ground + 13 irregularly placed, varied-size (0.13-0.19m radius, 1.3-1.8m height) tree trunks. Motivated by a suspected SLAM perceptual-aliasing issue from the regular grid (see [[SLAM and Navigation]]); a re-test on the irregular world did not reproduce that issue's specific signature. Still just cylinder placeholders -- no soil texture, canopy, leaves, or slope.

**Locomotion for this first sim is Husky-style 4-wheel skid-steer (regular wheels + `diff_drive_controller`), not the Phase 2 mecanum plan** — see the decision entry in [[Locomotion System]]. Verified end-to-end: wheel joints spin at the commanded rate, `/diff_drive_controller/odom` position advances correctly, keyboard teleop drives it via a `twist_stamper` bridge (this ros2_controllers version only accepts `TwistStamped`, not plain `Twist`).

### Known Gotchas (this sandbox/environment)
- **gz-transport discovery hangs with no topics found** on hosts with multiple network interfaces (docker bridges, etc.) — fixed by pinning `GZ_IP=127.0.0.1` (set in `gazebo.launch.py` via `SetEnvironmentVariable`).
- **`controller_manager` crashes with a `libcontroller_manager.so` symbol lookup error** if `ros2_control`/`ros2_controllers` are installed from a newer apt snapshot than the base ROS2 desktop install — fix is a full `apt upgrade` so all `ros-jazzy-*` packages share one snapshot/ABI.
- `timeout <N> <ros2 cli cmd>` can hang past `<N>` seconds if the rclpy process ignores SIGTERM — always use `timeout -k 2 <N> ...`.
- `gz_ros2_control`'s controller_manager sometimes needs an explicit `controller_manager/spawner` node to actually process its queued `/robot_description` subscription and load controllers from `controllers.yaml`; without any spawner present it can hang indefinitely at "Starting Controller Manager services...". Keep the spawners in `gazebo.launch.py` even though they occasionally race the plugin's own auto-load and print a harmless "Controller already loaded" error.
- **The Gazebo GUI is a major CPU cost on this machine** — measured `real_time_factor` dropped to ~0.33 with it running (via `gz topic -e -t /stats`), which cascaded into a long chain of Nav2 timing-related flakiness (see [[SLAM and Navigation]] "Reliability Hardening Round"). `gazebo.launch.py` now defaults to headless (`headless:=true`, server-only `gz sim -s`), bringing `real_time_factor` to ~1.04. Pass `headless:=false` only when a human needs to actually watch the sim.
- **`pkill -f` unreliably kills background gz-sim/ROS2 processes in this sandbox** — repeatedly left zombie `gz sim` instances running (sometimes 3-5 simultaneously from different test iterations), which by itself explained a lot of the session's flakiness before this was noticed. Verify with `ps aux | grep -E 'gz sim|<other node names>'` after any kill attempt, and fall back to `kill -9 <explicit PIDs>` (with `dangerouslyDisableSandbox: true` if needed) rather than trusting a single `pkill -f` call.

## Open Questions
- TODO: Add official ROS2 and Gazebo documentation notes.
- TODO: Find agricultural ROS2/Gazebo simulation papers.
- TODO: Build the real Gazebo orchard world (soil, trees, leaves, fallen cashews, slope) — current world is a flat-ground placeholder.
- TODO: Decide navigation stack (Nav2/SLAM) — not started, see [[SLAM and Navigation]].
