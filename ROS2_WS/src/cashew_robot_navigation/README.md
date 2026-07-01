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

**Working:** slam_toolbox builds a real occupancy grid from `/scan` while driving (the world now has a 3x3 grid of tree-trunk obstacles for it to anchor to); the trimmed Nav2 stack activates cleanly; `NavigateToPose` goals move the robot substantially toward the target (cmd_vel reaches the wheels, real path planning happens).

**Not yet reliable:** full goal *completion*. The MPPI controller (default Nav2 tutorial tuning, `config/nav2_params.yaml`) triggers recovery behaviors repeatedly and oscillates near obstacles instead of converging -- `distance_remaining` goes up and down rather than steadily shrinking. This is a controller-tuning problem, separate from (and downstream of) the earlier "empty world -> no map -> can't even start" blocker, which the obstacle world fixed. See the vault's `SLAM and Navigation.md` for the full writeup, other gotchas (lifecycle nodes, hardcoded route_server/collision_monitor, the `cmd_vel_smoothed` topic name, `ros2 topic echo --full-length`), and a candidate next step (try `nav2_regulated_pure_pursuit_controller` instead of MPPI).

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
