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
from launch.actions import IncludeLaunchDescription, SetEnvironmentVariable, TimerAction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node


def generate_launch_description():
    # gz-transport's multicast discovery can't find the local IP correctly on
    # hosts with multiple interfaces (e.g. docker bridges) or restricted
    # networking; pinning it to loopback fixes "Requesting list of world
    # names" hanging forever with no gz topics visible.
    set_gz_ip = SetEnvironmentVariable("GZ_IP", "127.0.0.1")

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

    gz_sim = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(ros_gz_sim_share, "launch", "gz_sim.launch.py")
        ),
        launch_arguments={"gz_args": f"-r {world_path}"}.items(),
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
        set_gz_ip,
        rsp,
        gz_sim,
        spawn_robot,
        bridge,
        delayed_controller_spawners,
    ])
