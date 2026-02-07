import os
import sys
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, ExecuteProcess, DeclareLaunchArgument
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from launch.substitutions import Command

def generate_launch_description():
    # 현재 파일(launch/폴더 안)의 상위 디렉토리를 루트로 설정
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

    # 1. [Odom] Odometry Publisher (nodes/odom_publisher.py)
    odom_cmd = ExecuteProcess(
        cmd=[sys.executable, os.path.join(root_dir, 'nodes', 'odom_publisher.py')],
        output='screen'
    )

    # 2. [LiDAR] ydlidar_ros2_driver
    lidar_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(get_package_share_directory('ydlidar_ros2_driver'), 'launch', 'ydlidar_launch.py')
        )
    )

    # 3. [IMU] simple_imu (EKF 포함)
    imu_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(get_package_share_directory('simple_imu'), 'launch', 'imu_ekf_launch.py')
        )
    )

    # 4. [Static TF] Laser Frame (base_link -> laser_frame)
    # 위치: 앞 10cm, 위 20cm / 회전: 180도(0)
    # tf_laser_node = Node(
    #     package='tf2_ros',
    #     executable='static_transform_publisher',
    #     name='static_tf_pub_laser',
    #     arguments=['0.1', '0', '0.2', '3.14', '0', '0', 'base_link', 'laser_frame'],
    #     output='screen'
    # )

    # 5. [Camera] USB Camera
    usb_cam_node = Node(
        package='usb_cam',
        executable='usb_cam_node_exe',
        name='usb_cam',
        output='screen',
        parameters=[{
            'video_device': '/dev/video0',
            'framerate': 30.0,
            'image_width': 640,
            'image_height': 480,
            'pixel_format': 'mjpeg2rgb'
        }]
    )

    # 6. [URDF] Robot State Publisher (urdf/D201.urdf)
    urdf_path = os.path.join(root_dir, 'urdf', 'D201.urdf')
    robot_desc = Command(['cat ', urdf_path])

    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[{
            'use_sim_time': False,
            'robot_description': robot_desc
        }]
    )

    return LaunchDescription([
        odom_cmd,
        lidar_cmd if 'lidar_cmd' in locals() else lidar_launch,
        imu_launch,
        # tf_laser_node,
        usb_cam_node,
        robot_state_publisher_node
    ])
