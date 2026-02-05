# orin_car_yujin_2

Jetson Orin Nano에서 사용하는 자율주행 카트 제어 코드 모음입니다.  
ROS2 노드(imu/odom)와 모터 제어, LiDAR를 함께 사용합니다.

## 주요 파일
- `1_keyboard_control.py`: 키보드로 모터 직접 제어 (ROS 토픽 미사용)
- `4_autonomous_drive.py`: LiDAR + 카메라(YOLO) 기반 주행
- `5_odom_publisher.py`: 엔코더 기반 `/odom` 퍼블리셔
- `6_imu_publisher.py`: MPU6050 기반 `/imu/data` 퍼블리셔
- `7_straight_drive_fusion.py`: IMU + Odom + LiDAR 융합 직진 보정
- `motor_hat.py`: Motor HAT 제어 (좌/우 독립 제어 지원)
- `config.py`: 하드웨어/튜닝 상수
- `run_straight_stack.sh`: IMU/ODOM/LiDAR/보정/텔레옵 실행 스크립트

## 실행 (직진 보정 스택)
```bash
cd ~/orin_car_yujin_2
bash run_straight_stack.sh
```

## 토픽 기본값
- `/cmd_vel`: teleop_twist_keyboard 입력
- `/imu/data`: IMU 퍼블리셔
- `/odom`: Odom 퍼블리셔
- `/scan`: LiDAR

## 토픽 이름 변경
`run_straight_stack.sh` 상단의 변수에서 변경:
```bash
CMD_TOPIC="/cmd_vel"
IMU_TOPIC="/imu/data"
ODOM_TOPIC="/odom"
SCAN_TOPIC="/scan"
```

## 자율주행(Nav2) 사용 시
`run_straight_stack.sh`는 **수동/매핑용(키보드 제어)**입니다.  
자율주행에서는 `ros2_ws`의 Nav2 보정 노드를 사용하세요.

권장 흐름:
1. Nav2 출력: `/cmd_vel_raw`
2. 보정 노드 입력: `/cmd_vel_raw`
3. 보정 노드 출력: `/cmd_vel`
4. 베이스는 `/cmd_vel`을 구독

보정 노드 실행:
```bash
ros2 launch straight_drive_controller straight_drive_nav2_launch.py
```
