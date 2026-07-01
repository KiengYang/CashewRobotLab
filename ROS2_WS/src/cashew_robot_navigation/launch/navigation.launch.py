"""Nav2 bringup, trimmed to only what a SLAM-based (no static map/AMCL,
no docking, no route graph, no collision-monitor polygon) first-sim setup
needs: controller/smoother/planner/behavior servers, bt_navigator,
waypoint_follower, velocity_smoother.

This intentionally does NOT reuse nav2_bringup's navigation_launch.py --
that file hardcodes route_server, collision_monitor, and docking_server into
its lifecycle_manager node list, and a lifecycle_manager whose bringup list
includes a crashed/missing node aborts activating everything else. Leaving
those three out entirely (rather than giving them minimal-but-empty config)
avoids that failure mode.

Run alongside cashew_robot_gazebo/launch/gazebo.launch.py and
slam.launch.py (this stack has no map_server/AMCL of its own).
"""
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    nav_share = get_package_share_directory("cashew_robot_navigation")
    params_path = os.path.join(nav_share, "config", "nav2_params.yaml")

    use_sim_time = LaunchConfiguration("use_sim_time")
    autostart = LaunchConfiguration("autostart")

    lifecycle_nodes = [
        "controller_server",
        "smoother_server",
        "planner_server",
        "behavior_server",
        "velocity_smoother",
        "bt_navigator",
        "waypoint_follower",
    ]

    remappings = [("/tf", "tf"), ("/tf_static", "tf_static")]

    nodes = [
        Node(
            package="nav2_controller",
            executable="controller_server",
            output="screen",
            parameters=[params_path, {"use_sim_time": use_sim_time}],
            remappings=remappings + [("cmd_vel", "cmd_vel_nav")],
        ),
        Node(
            package="nav2_smoother",
            executable="smoother_server",
            name="smoother_server",
            output="screen",
            parameters=[params_path, {"use_sim_time": use_sim_time}],
            remappings=remappings,
        ),
        Node(
            package="nav2_planner",
            executable="planner_server",
            name="planner_server",
            output="screen",
            parameters=[params_path, {"use_sim_time": use_sim_time}],
            remappings=remappings,
        ),
        Node(
            package="nav2_behaviors",
            executable="behavior_server",
            name="behavior_server",
            output="screen",
            parameters=[params_path, {"use_sim_time": use_sim_time}],
            remappings=remappings + [("cmd_vel", "cmd_vel_nav")],
        ),
        Node(
            package="nav2_bt_navigator",
            executable="bt_navigator",
            name="bt_navigator",
            output="screen",
            parameters=[params_path, {"use_sim_time": use_sim_time}],
            remappings=remappings,
        ),
        Node(
            package="nav2_waypoint_follower",
            executable="waypoint_follower",
            name="waypoint_follower",
            output="screen",
            parameters=[params_path, {"use_sim_time": use_sim_time}],
            remappings=remappings,
        ),
        Node(
            package="nav2_velocity_smoother",
            executable="velocity_smoother",
            name="velocity_smoother",
            output="screen",
            parameters=[params_path, {"use_sim_time": use_sim_time}],
            remappings=remappings + [("cmd_vel", "cmd_vel_nav")],
        ),
        Node(
            package="nav2_lifecycle_manager",
            executable="lifecycle_manager",
            name="lifecycle_manager_navigation",
            output="screen",
            parameters=[{"autostart": autostart, "node_names": lifecycle_nodes,
                         "use_sim_time": use_sim_time}],
        ),
    ]

    # controller_server/behavior_server publish on cmd_vel_nav (remapped);
    # velocity_smoother subscribes cmd_vel_nav but its OUTPUT topic is always
    # named cmd_vel_smoothed regardless of the 'cmd_vel' remap (verified via
    # `ros2 node info /velocity_smoother` -- publishing plain Twist there,
    # not on /cmd_vel). Bridge that to the TwistStamped diff_drive_controller
    # needs.
    stamper = Node(
        package="twist_stamper",
        executable="twist_stamper",
        name="nav2_twist_stamper",
        remappings=[
            ("cmd_vel_in", "/cmd_vel_smoothed"),
            ("cmd_vel_out", "/diff_drive_controller/cmd_vel"),
        ],
        parameters=[{"frame_id": "base_link", "use_sim_time": use_sim_time}],
    )

    return LaunchDescription([
        DeclareLaunchArgument("use_sim_time", default_value="true"),
        DeclareLaunchArgument("autostart", default_value="true"),
        *nodes,
        stamper,
    ])
