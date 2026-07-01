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

**Fix 1, and result — 2026-07-01:** added a 3x3 grid of tree-trunk cylinder obstacles (3m spacing) to `orchard_placeholder.sdf` (see [[ROS2 Simulation]]). This fixed the root cause: the map grew from a 9x6-cell sliver to 180x124 cells with real occupied cells (trees) and hundreds of free cells, and Nav2 could now actually compute a path and move the robot substantially toward a goal (previously it never moved at all). However, goal completion itself was still unreliable — the MPPI controller repeatedly triggered recovery behaviors and oscillated near obstacles rather than converging, with `distance_remaining` going up and down rather than steadily shrinking. Looked like default MPPI critic tuning not suited to this skid-steer chassis.

**Fix 2 — swapped MPPI for RegulatedPurePursuitController (2026-07-01):** simpler, purpose-built for diff-drive-style bases (rotate to face the path, then drive along it) rather than MPPI's general sampling approach. Found and fixed two real bugs in the process:
1. **`SimpleProgressChecker` false-triggers during RPP's rotate-to-heading phase.** That phase legitimately produces zero translation for a few seconds while the robot turns in place, but `SimpleProgressChecker` only tracks XY displacement, so it declared "Failed to make progress" mid-rotation and forced a `spin` recovery loop that never let the robot finish turning. Fixed by switching to `nav2_controller::PoseProgressChecker` (`required_movement_radius` + `required_movement_angle`, either counts as progress).
2. **`max_angular_accel` reset every path recompute.** With `max_angular_accel: 2.0` and a 20Hz control loop (dt=0.05s), every commanded angular velocity was capped at exactly `2.0*0.05=0.1 rad/s` regardless of `rotate_to_heading_angular_vel: 1.0` — confirmed by reading `/cmd_vel_nav` (controller_server's raw pre-smoothing output) directly. `bt_navigator` recomputes the global plan roughly once a second, which appears to reset RPP's internal acceleration-ramp state each time, so the ramp only ever got one small increment from zero before being reset. Fixed by raising `max_angular_accel` to 20.0 so a single control-cycle ramp reaches the target speed outright; confirmed via `/cmd_vel_nav` showing a full `1.0 rad/s` afterward.

**Current status:** with both fixes, the robot does real, fast in-place rotation and drives substantially toward a goal (confirmed real XY translation, not just heading change). Full goal *completion* is still not consistently reliable — hit a case where `NavfnPlanner` failed to compute a path at all from the robot's current (mid-navigation) position ("Failed to create a plan with tolerance of: 0.500000"), which looks more like costmap staleness/timing (consistent with general resource-contention flakiness observed all session on this sandboxed dev machine, not necessarily a config bug) than a repeat of either fixed issue. Good stopping point for this session — see Open Questions.

**Engineering gotchas worth remembering:**
- `async_slam_toolbox_node` is a lifecycle node — launching it as a plain `Node` (not `LifecycleNode` + autostart events) leaves it permanently `unconfigured`, subscribed to nothing. Reuse `slam_toolbox`'s own `online_async_launch.py` rather than reimplementing the lifecycle dance.
- `nav2_bringup`'s `navigation_launch.py` hardcodes `route_server`, `collision_monitor`, and `docking_server` into its lifecycle node list; giving them empty/minimal config to avoid needing them crashes them outright (SIGABRT) rather than no-op'ing, which aborts the *entire* lifecycle bringup. Simplest fix: write a custom launch file listing only the servers actually needed.
- `nav2_velocity_smoother`'s output topic is hardcoded `cmd_vel_smoothed` regardless of any `cmd_vel` remap (only its *input* subscriber is named `cmd_vel` by default) — a `twist_stamper` bridging Nav2's final output to `diff_drive_controller`'s `TwistStamped` topic must subscribe to `cmd_vel_smoothed`, not `cmd_vel`.
- `ros2 topic echo <topic> --once` silently truncates large arrays (e.g. `LaserScan.ranges`, `OccupancyGrid.data`) with a trailing `...` unless called with `--full-length` — cost real debugging time concluding "no obstacles detected" when the scan was actually fine, just truncated in the printout.
- To debug whether a slow/wrong velocity command originates in the controller or in `velocity_smoother`, check `/cmd_vel_nav` (controller_server's raw output) vs `/cmd_vel_smoothed` (post-smoothing) separately — conflating the two wastes time chasing the wrong node.

## Open Questions
- TODO: Decide whether full SLAM, row-following, waypoint navigation, or a hybrid method is most realistic.
- TODO: Compare orchard navigation papers from [[Paper Search - Cashew Mobile Robot]].
- TODO: Investigate the "Failed to create a plan with tolerance" planner failure mid-navigation — determine if it's genuine costmap/TF staleness (possibly specific to this resource-constrained dev sandbox) or a real config issue, by re-testing on a less loaded machine or adding costmap/TF timing diagnostics.
- TODO: Once goal completion is reliable, define failure recovery behavior for the actual orchard use case (not just generic Nav2 recoveries).
