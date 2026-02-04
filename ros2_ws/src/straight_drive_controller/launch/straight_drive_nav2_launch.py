from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package="straight_drive_controller",
            executable="straight_drive_nav2",
            name="straight_drive_nav2",
            output="screen",
            parameters=[
                {"cmd_in_topic": "/cmd_vel"},
                {"cmd_out_topic": "/cmd_vel_corrected"},
                {"imu_topic": "/imu/data"},
                {"odom_topic": "/odom"},
                {"scan_topic": "/scan"},
                {"use_imu": True},
                {"use_odom": True},
                {"use_lidar": False},
                {"straight_linear_threshold": 0.05},
                {"straight_angular_threshold": 0.05},
                {"kp": 2.0},
                {"ki": 0.0},
                {"kd": 0.1},
                {"max_correction": 1.0},
            ],
        )
    ])
