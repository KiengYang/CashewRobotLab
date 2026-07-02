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

## Reliability Hardening Round — 2026-07-01
Chased the "Failed to create a plan" / repeated-recovery flakiness from the previous round to ground. Found and fixed four distinct, real issues:

1. **`real_time_factor` was only ~0.33** with the Gazebo GUI running — measured via `gz topic -e -t /stats`. Every Nav2 timing check (controller/planner frequency, costmap update timeout, TF tolerance) assumes roughly-real-time execution; at 0.33x, the planner's own control loop ran at 2.5-6Hz instead of the configured 20Hz. **Fix:** made headless simulation (`gz sim -s`, no GUI) the default in `cashew_robot_gazebo/launch/gazebo.launch.py` (new `headless` launch arg, default `true`). This alone brought `real_time_factor` to ~1.04 — full real-time, a >3x improvement.
2. **`NavfnPlanner` hit a reproducible internal bug**: "Failed to create a plan from potential when a legal potential was found. This shouldn't happen." for a specific start/goal pair, independent of inflation tuning — a known edge case in that specific planner implementation. **Fix:** swapped `planner_server`'s `GridBased` plugin from `nav2_navfn_planner::NavfnPlanner` to `nav2_smac_planner::SmacPlanner2D` (more actively maintained, fits this holonomic-in-rotation skid-steer base fine). The exact error never recurred after the swap.
3. **`inflation_radius: 0.55` was disproportionate** to the robot (0.3m radius) and the 3m tree spacing — measured 179/3600 (~5%) of local costmap cells near a tree at cost 99 (near-lethal), genuinely blocking RPP's footprint-aware collision check from planning tight maneuvers. **Fix:** reduced to `0.35`, `cost_scaling_factor` raised to `5.0` for a comparably steep falloff.
4. **`transform_tolerance: 0.1` was too tight**, hitting "Lookup would require extrapolation into the future ... Requested time X but the latest data is at time X-0.03" from `RPPPathHandler` even at `real_time_factor` ~1.0. **Fix:** raised to `0.3` in both the RPP controller and `behavior_server`.

**Result:** a full clean trial (fresh sim, safely-positioned start, modest goal) succeeded with **zero recoveries** in 11 seconds — the first fully clean `NavigateToPose` completion this project has had. Confirms the four fixes above were real, not coincidental.

**Remaining failure mode, root-caused rather than chased further:** a second trial (farther goal, more driving/turning accumulated in the same SLAM session first) failed again with persistent "collision ahead" / recoveries — but this time the local costmap showed 21 fully-lethal + 286 near-lethal cells directly around the robot despite being >2.5m from any real tree. This is a **SLAM mapping artifact, not a Nav2 bug**: `slam_toolbox`'s scan matcher likely suffered perceptual aliasing from the 3x3 grid of identical, regularly-spaced tree trunks (a classic failure mode for scan-matching SLAM in repetitive environments), inserting a phantom obstacle near the robot's actual position. This points at the *test world's* repetitive geometry as the next thing to fix, not further Nav2 tuning — see [[ROS2 Simulation]] and the Research Roadmap's still-open "real orchard world" item. An irregular, non-grid obstacle layout should avoid this specific aliasing failure mode.

## Irregular World Re-test — 2026-07-02
Replaced the perfect 3x3 tree grid with 13 irregularly placed, varied-size trees (see [[ROS2 Simulation]]) and re-ran extended-driving + multi-goal trials specifically looking for the earlier phantom "no real tree nearby, but costmap says lethal" signature.

**Result: that specific signature did not recur.** Every "Start occupied" / "collision ahead" event this round traced back to genuine tree proximity (e.g. the robot ending up 0.24m from `tree_trunk_9`'s center — an actual near-collision, not a phantom). One goal made large, real progress across a path that legitimately threaded near two real trees before finally succeeding close to the target. This is consistent with (though doesn't rigorously prove) the perceptual-aliasing hypothesis: a non-repetitive obstacle layout removed the one clean case of "obstacle where nothing exists" observed on the old grid world.

**Caveat:** this was a single re-test session, not an exhaustive multi-trial statistical comparison — worth keeping an eye out for a recurrence before fully closing this out. If it does recur on the irregular world, the next suspect would be timing (real_time_factor dips) rather than world geometry.

## Multi-Trial Test Harness + Costmap-Clearing Bug — 2026-07-02
Built `cashew_robot_navigation/scripts/multi_goal_test.py`: sends a batch of `NavigateToPose` goals in sequence and logs success/failure/error_code/elapsed time for each, instead of manual one-off `ros2 action send_goal` calls. First real use of it surfaced a new, more serious bug than anything found so far.

**Bug found: a single Nav2 failure could permanently wedge the robot.** First batch (6 goals, no goal near any tree): 1/6 succeeded, then trials 2-6 *cascaded* -- each one failing faster than the last (18.9s -> 4.8s -> 9.2s -> instant). Checked the robot's actual position: it was **frozen at the exact same coordinates across 5 straight trials**, at one point only 0.24m from a real tree's center. Nav2's own recovery behaviors (spin/backup) had driven the robot into near-contact with an obstacle while recovering from trial 2's failure, and it never escaped -- every subsequent goal instantly failed with "Start occupied" because the robot genuinely was still wedged there.

**First fix attempt (wrong): clear both costmaps before every trial.** Manually clearing the local costmap mid-session had roughly halved its lethal-cell count, so the harness was changed to call `/local_costmap/clear_entirely_local_costmap` and `/global_costmap/clear_entirely_global_costmap` before each goal. Result: **worse**, 0/6, with every trial after the first instantly failing "Start occupied" -- including goals in completely open space (2.6m+ from any tree). Root cause: clearing the costmap makes the robot's own current cell briefly *unpopulated* (no fresh sensor data has re-marked it), and querying a plan immediately afterward gets rejected before that data arrives. Confirmed directly in the logs: "Received request to clear entirely the local_costmap" immediately followed by "Start occupied" on the very next planning attempt, repeatedly.

**Real fix: clear, then wait ~1.5s before sending the goal**, letting at least one costmap update cycle repopulate the robot's own cell first. Re-ran with obstacle-clear goals only (deliberately avoiding the wedging scenario to isolate this specific fix): **3/6 succeeded**, and critically the cascade pattern was gone -- the one failure that did happen (trial 5, error_code 104, "controller patience exceeded") took 40.5s of genuine effort rather than an instant reject, and trial 6 after it also took real time (39.6s) rather than cascading.

**Current honest status:** ~50% success rate on goals that don't require tight maneuvering near obstacles, no more cascading-to-zero failures. The wedging-near-an-obstacle bug (root cause of the first cascade) is still open -- it wasn't re-tested after the costmap-clearing fix, since that fix targets a different failure mode. Worth a dedicated follow-up: likely needs recovery-behavior tuning (backup/spin distances, obstacle-awareness during recovery) for this orchard-scale environment where real trees can be within a couple meters of a geometrically direct route.

**Engineering gotchas worth remembering:**
- `async_slam_toolbox_node` is a lifecycle node — launching it as a plain `Node` (not `LifecycleNode` + autostart events) leaves it permanently `unconfigured`, subscribed to nothing. Reuse `slam_toolbox`'s own `online_async_launch.py` rather than reimplementing the lifecycle dance.
- `nav2_bringup`'s `navigation_launch.py` hardcodes `route_server`, `collision_monitor`, and `docking_server` into its lifecycle node list; giving them empty/minimal config to avoid needing them crashes them outright (SIGABRT) rather than no-op'ing, which aborts the *entire* lifecycle bringup. Simplest fix: write a custom launch file listing only the servers actually needed.
- `nav2_velocity_smoother`'s output topic is hardcoded `cmd_vel_smoothed` regardless of any `cmd_vel` remap (only its *input* subscriber is named `cmd_vel` by default) — a `twist_stamper` bridging Nav2's final output to `diff_drive_controller`'s `TwistStamped` topic must subscribe to `cmd_vel_smoothed`, not `cmd_vel`.
- `ros2 topic echo <topic> --once` silently truncates large arrays (e.g. `LaserScan.ranges`, `OccupancyGrid.data`) with a trailing `...` unless called with `--full-length` — cost real debugging time concluding "no obstacles detected" when the scan was actually fine, just truncated in the printout.
- To debug whether a slow/wrong velocity command originates in the controller or in `velocity_smoother`, check `/cmd_vel_nav` (controller_server's raw output) vs `/cmd_vel_smoothed` (post-smoothing) separately — conflating the two wastes time chasing the wrong node.
- **Check `gz topic -e -t /stats` for `real_time_factor` before debugging any Nav2 timing-related flakiness on this machine.** The Gazebo GUI alone dropped it to ~0.33x; nearly every "reliability" issue chased this session traced back to that one fact. Default to headless (`headless:=true`, already the default) for all automated testing; only pass `headless:=false` when a human needs to actually watch.
- `ros2 topic echo /local_costmap/costmap --once --full-length` + counting cost values (99 = near-lethal, 100 = lethal) is the fastest way to check "is there really an obstacle here" vs. guessing from controller warnings alone.
- If a robot's position is frozen across multiple trial failures in a batch test, check `tf2_echo map base_link` between trials before assuming a config bug -- it may be physically wedged near a real obstacle from a bad recovery maneuver, which no amount of costmap/planner tuning will fix.
- Never clear a costmap and immediately request a plan in the same breath -- give it at least one update cycle (~1-1.5s) to repopulate from live sensor data first, or the robot's own just-cleared cell reads as unpopulated and gets rejected.

## Open Questions
- TODO: Decide whether full SLAM, row-following, waypoint navigation, or a hybrid method is most realistic.
- TODO: Compare orchard navigation papers from [[Paper Search - Cashew Mobile Robot]].
- ~~Give the test world irregular obstacle placement...~~ Done 2026-07-02, see "Irregular World Re-test" above -- the specific phantom-obstacle signature didn't recur, but keep watching for it.
- TODO: Investigate and fix the recovery-behavior wedging bug (robot can get driven into near-contact with a real obstacle during spin/backup recovery and never escape) -- found via `multi_goal_test.py`, not yet re-tested after the costmap-clearing fix since it targets a different failure mode.
- TODO: Once goal completion is reliable across a repeatable set of trials, define failure recovery behavior for the actual orchard use case (not just generic Nav2 recoveries).
- TODO: Start the perception pipeline -- `camera_front`/`camera_down` publish real images (confirmed streaming, viewable in `cashew_robot_navigation/rviz/nav2_with_cameras.rviz`) but nothing processes them yet. No cashew-nut/debris detector exists.
