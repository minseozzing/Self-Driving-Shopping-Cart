# ROS2 Workspace (ros2_ws)

이 워크스페이스는 ROS2 패키지들을 빌드/실행하기 위한 공간입니다.  
현재 포함된 주요 패키지:

- `simple_imu`: MPU6050 IMU 데이터를 `/imu/data`로 퍼블리시
- `ydlidar_ros2_driver`: YDLIDAR LiDAR 드라이버 (LaserScan `/scan`)
- `YDLidar-SDK`: YDLIDAR SDK 라이브러리
- `straight_drive_controller`: IMU 기반 직진 보정용 ROS2 파이썬 패키지

## 빌드
```bash
cd ~/S14P11D201/jetson/ros2_ws
colcon build --symlink-install
source install/setup.bash
```

## 실행 예시
```bash
# IMU 퍼블리셔 (simple_imu)
ros2 run simple_imu driver

# YDLIDAR 드라이버
ros2 launch ydlidar_ros2_driver ydlidar_launch.py

# 직진 보정 노드 (수동/매핑용)
ros2 launch straight_drive_controller straight_drive_launch.py

# 직진 보정 노드 (자율주행/Nav2용)
ros2 launch straight_drive_controller straight_drive_nav2_launch.py
```

## 토픽 기본값
- IMU: `/imu/data`
- LiDAR: `/scan`
- Odom: `/odom`
- 속도 명령: `/cmd_vel`

## 자율주행(Nav2) 연결 방법
자율주행에서는 **보정 노드와 Nav2를 함께 실행**합니다.

권장 흐름:
1. Nav2 출력: `/cmd_vel_raw`
2. 보정 노드 입력: `/cmd_vel_raw`
3. 보정 노드 출력: `/cmd_vel`
4. 베이스는 `/cmd_vel`을 구독

launch 파일에서 토픽을 바꿀 수 있습니다:
`C:\SSAFY\S14P11D201\jetson\ros2_ws\src\straight_drive_controller\launch\straight_drive_nav2_launch.py`
