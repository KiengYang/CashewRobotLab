"""Spawn the cashew robot (Husky-style skid-steer, first-sim build) into the
placeholder world, bridge sensor topics to ROS2, and start ros2_control
controllers (joint_state_broadcaster, diff_drive_controller).

gz_ros2_control's controller_manager will often auto-load and activate both
controllers on its own straight from controllers.yaml, but that appears to
depend on something (a service/topic client) nudging its executor to process
the queued /robot_description subscription -- observed hanging forever at
"Starting Controller Manager services..." with no spawners present at all,
but succeeding reliably whenever spawners were running. So keep both spawners
as the reliable path; "Controller already loaded" from a spawner racing the
plugin's own auto-load is a harmless no-op, not a real failure.
"""
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, SetEnvironmentVariable, TimerAction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PythonExpression
from launch_ros.actions import Node


def generate_launch_description():
    # gz-transport's multicast discovery can't find the local IP correctly on
    # hosts with multiple interfaces (e.g. docker bridges) or restricted
    # networking; pinning it to loopback fixes "Requesting list of world
    # names" hanging forever with no gz topics visible.
    set_gz_ip = SetEnvironmentVariable("GZ_IP", "127.0.0.1")

    headless = LaunchConfiguration("headless")

    bringup_share = get_package_share_directory("cashew_robot_bringup")
    gazebo_share = get_package_share_directory("cashew_robot_gazebo")
    ros_gz_sim_share = get_package_share_directory("ros_gz_sim")

    world_path = os.path.join(gazebo_share, "worlds", "orchard_placeholder.sdf")
    bridge_config_path = os.path.join(gazebo_share, "config", "bridge.yaml")

    rsp = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(bringup_share, "launch", "rsp.launch.py")
        ),
        launch_arguments={"use_sim_time": "true"}.items(),
    )

    # The gz-sim GUI (ogre2 rendering) is a major CPU cost on this sandboxed
    # dev machine -- measured real_time_factor was only ~0.33 with the GUI
    # running, which cascades into every Nav2 timing check (controller/planner
    # rate misses, stale costmaps, false "collision ahead" detections from
    # delayed TF). Headless (-s, server only) is the default; pass
    # headless:=false to get the GUI back for visual debugging.
    gz_sim = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(ros_gz_sim_share, "launch", "gz_sim.launch.py")
        ),
        launch_arguments={
            "gz_args": PythonExpression(
                [f"'-s -r {world_path}' if '", headless, f"' == 'true' else '-r {world_path}'"]
            ),
        }.items(),
    )

    spawn_robot = Node(
        package="ros_gz_sim",
        executable="create",
        arguments=[
            "-topic", "robot_description",
            "-name", "cashew_robot",
            "-z", "0.05",
        ],
        output="screen",
    )

    bridge = Node(
        package="ros_gz_bridge",
        executable="parameter_bridge",
        name="gz_ros_bridge",
        arguments=[f"--ros-args", "-p", f"config_file:={bridge_config_path}"],
        output="screen",
    )

    joint_state_broadcaster_spawner = Node(
        package="controller_manager",
        executable="spawner",
        arguments=["joint_state_broadcaster"],
        output="screen",
    )

    diff_drive_controller_spawner = Node(
        package="controller_manager",
        executable="spawner",
        arguments=["diff_drive_controller"],
        output="screen",
    )

    # Give gz_ros2_control's controller_manager (spawned inside the Gazebo
    # plugin) time to come up before requesting controller activation.
    delayed_controller_spawners = TimerAction(
        period=8.0,
        actions=[joint_state_broadcaster_spawner, diff_drive_controller_spawner],
    )

    return LaunchDescription([
        DeclareLaunchArgument(
            "headless",
            default_value="true",
            description="Run gz-sim without the GUI (much lower CPU cost / higher real_time_factor)",
        ),
        set_gz_ip,
        rsp,
        gz_sim,
        spawn_robot,
        bridge,
        delayed_controller_spawners,
    ])
