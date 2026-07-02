# cashew_robot_navigation

SLAM (slam_toolbox) and Nav2 bringup for the cashew robot's first-sim
Husky-style skid-steer base, on the irregular-tree placeholder world.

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
| `scripts/multi_goal_test.py` | Batch-sends a list of `NavigateToPose` goals and logs success/failure/error_code/elapsed time for each -- the repeatable way to test reliability instead of one-off manual `ros2 action send_goal` calls |
| `rviz/nav2_with_cameras.rviz` | `nav2_bringup`'s default view + the robot's actual `camera_front`/`camera_down` image topics |

## Status (2026-07-02)

Three rounds of real fixes so far (full details, including exact failure logs, in the vault's `SLAM and Navigation.md`):

**Round 1 -- controller swap:** MPPI (Nav2's default) oscillated near obstacles instead of converging. Swapped `FollowPath` to `RegulatedPurePursuitController`, fixing a progress-checker bug (rotate-to-heading falsely flagged as "no progress") and an acceleration-ramp-reset bug (every turn capped at 0.1 rad/s regardless of config).

**Round 2 -- reliability hardening:** headless simulation is now the default (Gazebo's GUI alone dropped `real_time_factor` to ~0.33, breaking Nav2's timing assumptions); swapped the global planner from `NavfnPlanner` to `SmacPlanner2D` (the former hit a reproducible internal bug); reduced `inflation_radius` from 0.55 to 0.35 (was disproportionate to the robot/obstacle scale); raised `transform_tolerance` from 0.1 to 0.3 (was causing TF extrapolation errors).

**Round 3 -- multi-trial batch testing:** built `scripts/multi_goal_test.py` and found a real bug it exposed: a single Nav2 failure could leave the robot **permanently wedged** near a real obstacle (recovery behaviors drove it into near-contact, then every subsequent goal instantly failed since the robot genuinely couldn't move). A first attempted fix (clear both costmaps before every trial) made things *worse* (0/6) -- clearing then immediately querying a plan rejects the robot's own just-cleared, not-yet-repopulated cell. The real fix was clearing *and waiting ~1.5s* for a costmap update cycle before planning. With that fix and goals that don't require tight maneuvering near obstacles: **3/6 (50%) succeeded, with no more cascading failures.**

**Still open:** the wedging-near-obstacle bug itself hasn't been re-tested/fixed (it's a different failure mode than the costmap-clearing one); the world's SLAM-perceptual-aliasing risk was addressed by switching to irregular tree placement but not exhaustively re-verified; ~50% success rate on "easy" goals leaves real room to improve.

## Run

```bash
# terminal 1: sim (from cashew_robot_gazebo) -- headless by default
ros2 launch cashew_robot_gazebo gazebo.launch.py
# add headless:=false to watch it in the gz-sim GUI (much slower real_time_factor)

# terminal 2: SLAM mapping
ros2 launch cashew_robot_navigation slam.launch.py

# terminal 3: Nav2
ros2 launch cashew_robot_navigation navigation.launch.py

# terminal 4: batch-test reliability instead of one-off goals
python3 install/cashew_robot_navigation/lib/cashew_robot_navigation/multi_goal_test.py
```

Drive the robot around first (teleop, see `cashew_robot_gazebo`) to build up
the map before sending Nav2 goals -- a goal or robot pose outside the
current `/map` bounds will abort immediately. Prefer goals close to already-
explored, obstacle-clear space for a first test; edit `GOALS` in
`multi_goal_test.py` to match wherever you've actually driven and mapped.

## Sanity checks

```bash
gz topic -e -t /stats -n 1 | grep real_time_factor       # should be ~1.0 in headless mode; if much lower, something's eating CPU
ros2 topic hz /map                                        # use hz, not --once -- transient-local QoS is flaky with --once
ros2 control list_controllers
ros2 topic hz /diff_drive_controller/odom                 # confirm odom is actually publishing, not just "active"
ros2 run tf2_ros tf2_echo map base_link                   # if this is frozen across trial failures, the robot may be wedged, not misconfigured
ros2 run tf2_ros tf2_echo map odom                        # slam_toolbox's correction transform
ros2 topic type /cmd_vel_smoothed                         # should be Twist (pre-stamper)
ros2 topic type /diff_drive_controller/cmd_vel            # should be TwistStamped
ros2 topic echo /local_costmap/costmap --once --full-length  # check for phantom lethal (100) / near-lethal (99) cells
ros2 action send_goal /navigate_to_pose nav2_msgs/action/NavigateToPose \
  "{pose: {header: {frame_id: map}, pose: {position: {x: 0.0, y: 0.0, z: 0.0}, orientation: {w: 1.0}}}}" --feedback
```
