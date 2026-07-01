# cashew_robot_navigation

SLAM (slam_toolbox) and Nav2 bringup for the cashew robot's first-sim
Husky-style skid-steer base, on the placeholder tree-grid world.

No AMCL/map_server here -- this is SLAM-based navigation: `slam.launch.py`
supplies `/map` and the `map -> odom` TF directly, `navigation.launch.py`
brings up a trimmed Nav2 stack (planner, controller, smoother, behaviors,
bt_navigator, waypoint follower, velocity_smoother) against that live map.

| File | Purpose |
|---|---|
| `config/slam_toolbox.yaml` | Trimmed from slam_toolbox's `mapper_params_online_async.yaml`, `base_frame: base_link` (no separate `base_footprint`) |
| `config/nav2_params.yaml` | Trimmed from `nav2_bringup`'s default params; drops amcl/docking_server/loopback_simulator/route_server/collision_monitor entirely (see `navigation.launch.py` docstring for why route_server/collision_monitor aren't just given empty config) |
| `launch/slam.launch.py` | Includes slam_toolbox's own `online_async_launch.py` (handles the lifecycle configure/activate dance) |
| `launch/navigation.launch.py` | Custom-written Nav2 bringup (not a reuse of `nav2_bringup`'s `navigation_launch.py` -- that hardcodes route_server/collision_monitor/docking_server into its lifecycle node list) + a `twist_stamper` bridge from Nav2's `cmd_vel_smoothed` output (plain `Twist`) to `diff_drive_controller`'s `TwistStamped` topic |

## Status (2026-07-01)

**A full clean `NavigateToPose` trial has succeeded with zero recoveries.** Getting there took two rounds of real fixes (full details in the vault's `SLAM and Navigation.md`):

**Round 1 -- controller swap:** MPPI (Nav2's default) oscillated near obstacles instead of converging. Swapped `FollowPath` to `RegulatedPurePursuitController` and fixed two bugs surfaced by the swap: `SimpleProgressChecker` falsely triggered during RPP's legitimate rotate-to-heading phase (switched to `PoseProgressChecker`), and `max_angular_accel: 2.0` capped every turn at 0.1 rad/s regardless of config due to `bt_navigator`'s ~1Hz path-recompute resetting RPP's internal accel ramp (raised to 20.0).

**Round 2 -- reliability hardening:** four more real fixes:
1. Gazebo's GUI dropped `real_time_factor` to ~0.33, breaking every Nav2 timing assumption -- made headless (`headless:=true`, now the default in `cashew_robot_gazebo`) the norm; `real_time_factor` is now ~1.04.
2. `NavfnPlanner` hit a reproducible internal bug ("Failed to create a plan from potential... This shouldn't happen.") -- swapped the global planner to `nav2_smac_planner::SmacPlanner2D`.
3. `inflation_radius: 0.55` was disproportionate to the robot/obstacle scale, blocking tight maneuvers -- reduced to `0.35`.
4. `transform_tolerance: 0.1` was too tight, causing TF extrapolation errors -- raised to `0.3`.

**Known remaining issue, root-caused but not yet fixed:** a second trial (more driving/turning accumulated first) failed with a phantom near-robot obstacle in the local costmap despite being nowhere near a real tree. This looks like `slam_toolbox` scan-matching perceptual aliasing from the world's perfectly regular 3x3 tree grid, not a Nav2 bug -- an irregular obstacle layout is the natural next fix (see the Research Roadmap's "real orchard world" item).

## Run

```bash
# terminal 1: sim (from cashew_robot_gazebo) -- headless by default
ros2 launch cashew_robot_gazebo gazebo.launch.py
# add headless:=false to watch it in the gz-sim GUI (much slower real_time_factor)

# terminal 2: SLAM mapping
ros2 launch cashew_robot_navigation slam.launch.py

# terminal 3: Nav2
ros2 launch cashew_robot_navigation navigation.launch.py
```

Drive the robot around first (teleop, see `cashew_robot_gazebo`) to build up
the map before sending Nav2 goals -- a goal or robot pose outside the
current `/map` bounds will abort immediately. Prefer goals close to already-
explored, obstacle-clear space for a first test.

## Sanity checks

```bash
gz topic -e -t /stats -n 1 | grep real_time_factor       # should be ~1.0 in headless mode; if much lower, something's eating CPU
ros2 topic hz /map                                        # use hz, not --once -- transient-local QoS is flaky with --once
ros2 control list_controllers
ros2 topic hz /diff_drive_controller/odom                 # confirm odom is actually publishing, not just "active"
ros2 run tf2_ros tf2_echo map odom                        # slam_toolbox's correction transform
ros2 topic type /cmd_vel_smoothed                         # should be Twist (pre-stamper)
ros2 topic type /diff_drive_controller/cmd_vel            # should be TwistStamped
ros2 topic echo /local_costmap/costmap --once --full-length  # check for phantom lethal (100) / near-lethal (99) cells
ros2 action send_goal /navigate_to_pose nav2_msgs/action/NavigateToPose \
  "{pose: {header: {frame_id: map}, pose: {position: {x: 0.0, y: 0.0, z: 0.0}, orientation: {w: 1.0}}}}" --feedback
```
