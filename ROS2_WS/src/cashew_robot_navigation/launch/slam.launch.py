"""slam_toolbox online-async mapping, configured for cashew_robot's frames
(base_link, no separate base_footprint) and /scan topic.

Includes slam_toolbox's own online_async_launch.py rather than starting
async_slam_toolbox_node directly -- it's a lifecycle node that needs
configure+activate transitions driven by an autostart handler (missing that
leaves it permanently "unconfigured", subscribed to nothing, never
publishing /map).

Run alongside cashew_robot_gazebo/launch/gazebo.launch.py.
"""
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration


def generate_launch_description():
    nav_share = get_package_share_directory("cashew_robot_navigation")
    slam_toolbox_share = get_package_share_directory("slam_toolbox")

    slam_params_path = os.path.join(nav_share, "config", "slam_toolbox.yaml")

    use_sim_time = LaunchConfiguration("use_sim_time")

    slam = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(slam_toolbox_share, "launch", "online_async_launch.py")
        ),
        launch_arguments={
            "use_sim_time": use_sim_time,
            "slam_params_file": slam_params_path,
        }.items(),
    )

    return LaunchDescription([
        DeclareLaunchArgument("use_sim_time", default_value="true"),
        slam,
    ])
