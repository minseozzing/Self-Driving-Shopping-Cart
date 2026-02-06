from launch import LaunchDescription
from launch_ros.actions import Node
import os
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    # 설정 파일 경로 찾기
    pkg_path = get_package_share_directory('simple_imu')
    ekf_config_path = os.path.join(pkg_path, 'simple_imu', 'ekf.yaml')

    return LaunchDescription([
        # 1. 아까 만든 IMU 드라이버 실행
        Node(
            package='simple_imu',
            executable='driver',
            name='imu_driver'
        ),

        # 2. 로봇 위치 추정(EKF) 실행
        Node(
            package='robot_localization',
            executable='ekf_node',
            name='ekf_filter_node',
            output='screen',
            parameters=[ekf_config_path]
        )
    ])
