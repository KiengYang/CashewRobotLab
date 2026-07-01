# cashew_robot_navigation

SLAM (slam_toolbox) and Nav2 bringup for the cashew robot's first-sim
Husky-style skid-steer base, on the placeholder flat-ground world.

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

**Working:** slam_toolbox builds a real occupancy grid from `/scan` while driving (the world has a 3x3 grid of tree-trunk obstacles for it to anchor to); the trimmed Nav2 stack activates cleanly; the `FollowPath` controller is `RegulatedPurePursuitController` (swapped from MPPI, which oscillated near obstacles instead of converging); `NavigateToPose` goals produce real, fast rotation and substantial forward translation toward the target.

**Two real bugs found and fixed along the way** (full details in the vault's `SLAM and Navigation.md`):
1. `SimpleProgressChecker` falsely triggered "Failed to make progress" during RPP's legitimate rotate-to-heading phase (zero translation while turning) -- fixed by switching to `nav2_controller::PoseProgressChecker`, which also counts rotation as progress.
2. `max_angular_accel: 2.0` combined with `bt_navigator` resetting RPP's internal accel-ramp on every path recompute (~1Hz) meant every angular command was capped at exactly `2.0 * (1/20Hz) = 0.1 rad/s`, regardless of the configured `rotate_to_heading_angular_vel: 1.0` -- fixed by raising `max_angular_accel` to 20.0 so a single control cycle reaches target speed outright.

**Not yet fully reliable:** goal *completion*. Hit a case where `NavfnPlanner` failed to compute a path at all mid-navigation ("Failed to create a plan with tolerance of..."), which looks like costmap/TF staleness (possibly specific to this resource-constrained sandbox) rather than a repeat of either fixed bug. See the vault note's Open Questions for the follow-up plan.

## Run

```bash
# terminal 1: sim (from cashew_robot_gazebo)
ros2 launch cashew_robot_gazebo gazebo.launch.py

# terminal 2: SLAM mapping
ros2 launch cashew_robot_navigation slam.launch.py

# terminal 3: Nav2
ros2 launch cashew_robot_navigation navigation.launch.py

# terminal 4: RViz (nav2_bringup's default view works fine)
rviz2 -d $(ros2 pkg prefix nav2_bringup)/share/nav2_bringup/rviz/nav2_default_view.rviz
```

Drive the robot around first (teleop, see `cashew_robot_gazebo`) to build up
the map before sending Nav2 goals -- a goal or robot pose outside the
current `/map` bounds will abort immediately.

## Sanity checks

```bash
ros2 topic hz /map                                   # use hz, not --once -- transient-local QoS is flaky with --once
ros2 control list_controllers
ros2 run tf2_ros tf2_echo map odom                    # slam_toolbox's correction transform
ros2 topic type /cmd_vel_smoothed                     # should be Twist (pre-stamper)
ros2 topic type /diff_drive_controller/cmd_vel        # should be TwistStamped
ros2 action send_goal /navigate_to_pose nav2_msgs/action/NavigateToPose \
  "{pose: {header: {frame_id: map}, pose: {position: {x: 0.0, y: 0.0, z: 0.0}, orientation: {w: 1.0}}}}" --feedback
```
