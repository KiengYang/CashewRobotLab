# cashew_robot_bringup

Launch files for visualizing and bringing up the cashew robot.

| Launch file | What it does |
|---|---|
| `rsp.launch.py` | `robot_state_publisher` only, publishing `/robot_description` and `/tf` from the xacro model. Included by both `display.launch.py` and `cashew_robot_gazebo`'s sim launch. |
| `display.launch.py` | RViz-only visualization: `rsp` + `joint_state_publisher_gui` (manual wheel-joint sliders) + RViz, no physics/Gazebo. |

```bash
ros2 launch cashew_robot_bringup display.launch.py
```
