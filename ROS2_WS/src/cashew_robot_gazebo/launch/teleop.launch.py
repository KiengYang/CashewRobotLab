"""Keyboard teleop -> twist_stamper -> diff_drive_controller's cmd_vel.

teleop_twist_keyboard only publishes plain Twist, but this version of
diff_drive_controller (ros2_controllers 4.40.1) only accepts TwistStamped on
its cmd_vel topic (the old use_stamped_vel toggle / cmd_vel_unstamped topic
no longer exists), so twist_stamper bridges the two.

Run in its own terminal (it's interactive) alongside gazebo.launch.py.
"""
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    teleop = Node(
        package="teleop_twist_keyboard",
        executable="teleop_twist_keyboard",
        name="teleop_twist_keyboard",
        remappings=[("/cmd_vel", "/cmd_vel_unstamped")],
        output="screen",
        emulate_tty=True,
    )

    stamper = Node(
        package="twist_stamper",
        executable="twist_stamper",
        name="twist_stamper",
        remappings=[
            ("cmd_vel_in", "/cmd_vel_unstamped"),
            ("cmd_vel_out", "/diff_drive_controller/cmd_vel"),
        ],
        parameters=[{"frame_id": "base_link"}],
    )

    return LaunchDescription([teleop, stamper])
