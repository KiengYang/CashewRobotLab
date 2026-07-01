"""Visualize the cashew robot model in RViz with a joint_state_publisher_gui
slider to manually exercise the wheel joints -- no Gazebo, no ros2_control.
"""
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node


def generate_launch_description():
    bringup_share = get_package_share_directory("cashew_robot_bringup")

    rsp = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(bringup_share, "launch", "rsp.launch.py")
        )
    )

    joint_state_publisher_gui = Node(
        package="joint_state_publisher_gui",
        executable="joint_state_publisher_gui",
        name="joint_state_publisher_gui",
    )

    rviz = Node(
        package="rviz2",
        executable="rviz2",
        name="rviz2",
        arguments=["-d", os.path.join(bringup_share, "rviz", "bringup.rviz")],
        output="screen",
    )

    return LaunchDescription([rsp, joint_state_publisher_gui, rviz])
