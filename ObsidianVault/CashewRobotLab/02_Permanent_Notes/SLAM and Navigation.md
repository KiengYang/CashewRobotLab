---
type: permanent
status: seedling
tags: [slam, navigation, lidar, rgb-d, orchard, robotics, graph-view]
created: 2026-06-23
source_notes:
---

# SLAM and Navigation

SLAM and navigation combine mapping, localization, path planning, obstacle avoidance, and path tracking so a mobile robot can move through its environment.

## In This Project
The robot must navigate an [[Unstructured Orchard Environment]], approach fallen cashew targets, avoid obstacles, and allow operator supervision.

## Method Links
- LiDAR SLAM
- RGB-D navigation
- RTK-GNSS fusion
- IMU and wheel odometry fusion
- A*, DWA, RRT/RRT*
- Pure pursuit
- Row following

## Connected Notes
- [[Autonomous Mobile Robot]]
- [[ROS2 Simulation]]
- [[Control and Stability]]
- [[Math Model and State Space]]
- [[MOC - Methods]]
- [[MOC - Papers]]

## First-Sim SLAM + Nav2 Build — 2026-07-01
Added `cashew_robot_navigation` to `ROS2_WS/src/`: `slam_toolbox` (online async mapping) + a trimmed Nav2 stack (controller/planner/smoother/behavior servers, bt_navigator, waypoint_follower, velocity_smoother — no AMCL/map_server, since SLAM supplies `map`→`odom` and `/map` directly).

**Verified working:** `slam_toolbox` builds a real occupancy grid from `/scan` as the robot drives; the full Nav2 stack activates cleanly; `NavigateToPose` goals actually move the robot (cmd_vel reaches `diff_drive_controller`).

**Initial run, on the fully-empty placeholder world:** goal-completion never worked at all, because `slam_toolbox`'s scan matcher only ever marked a paper-thin corridor tracing the robot's exact driven path (nothing in range to raycast against), and the global costmap's bounds barely exceeded the robot's footprint. Any small movement took the robot outside the mapped area, and `NavfnPlanner` aborted with "Start Coordinates ... was outside bounds."

**Fix, and result — 2026-07-01:** added a 3x3 grid of tree-trunk cylinder obstacles (3m spacing) to `orchard_placeholder.sdf` (see [[ROS2 Simulation]]). This fixed the root cause: the map grew from a 9x6-cell sliver to 180x124 cells with real occupied cells (trees) and hundreds of free cells, and Nav2 could now actually compute a path and move the robot substantially toward a goal (previously it never moved at all). However, goal completion itself is still unreliable — the MPPI controller repeatedly triggers recovery behaviors and oscillates near obstacles rather than converging, with `distance_remaining` going up and down rather than steadily shrinking. This looks like default MPPI critic tuning not suited to this skid-steer chassis, a distinct and separate problem from the earlier map-bounds blocker.

**Engineering gotchas worth remembering:**
- `async_slam_toolbox_node` is a lifecycle node — launching it as a plain `Node` (not `LifecycleNode` + autostart events) leaves it permanently `unconfigured`, subscribed to nothing. Reuse `slam_toolbox`'s own `online_async_launch.py` rather than reimplementing the lifecycle dance.
- `nav2_bringup`'s `navigation_launch.py` hardcodes `route_server`, `collision_monitor`, and `docking_server` into its lifecycle node list; giving them empty/minimal config to avoid needing them crashes them outright (SIGABRT) rather than no-op'ing, which aborts the *entire* lifecycle bringup. Simplest fix: write a custom launch file listing only the servers actually needed.
- `nav2_velocity_smoother`'s output topic is hardcoded `cmd_vel_smoothed` regardless of any `cmd_vel` remap (only its *input* subscriber is named `cmd_vel` by default) — a `twist_stamper` bridging Nav2's final output to `diff_drive_controller`'s `TwistStamped` topic must subscribe to `cmd_vel_smoothed`, not `cmd_vel`.
- `ros2 topic echo <topic> --once` silently truncates large arrays (e.g. `LaserScan.ranges`, `OccupancyGrid.data`) with a trailing `...` unless called with `--full-length` — cost real debugging time concluding "no obstacles detected" when the scan was actually fine, just truncated in the printout.

## Open Questions
- TODO: Decide whether full SLAM, row-following, waypoint navigation, or a hybrid method is most realistic.
- TODO: Compare orchard navigation papers from [[Paper Search - Cashew Mobile Robot]].
- TODO: Define failure recovery behavior.
- TODO: Tune or replace the MPPI controller (`cashew_robot_navigation/config/nav2_params.yaml`) for this skid-steer chassis — recovers repeatedly instead of converging on a goal, even with a proper obstacle-anchored map. `nav2_regulated_pure_pursuit_controller` (simpler, well-suited to diff-drive) is a candidate alternative worth trying before deep-tuning MPPI's critics.
