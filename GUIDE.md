지영아, 오늘 고생이 많네! 하드웨어 배포 현장에서 이 글만 딱 켜놓고 하나씩 복사해서 쓸 수 있게 **`README.md` 스타일**로 깔끔하게 정리해 줄게. 이 순서대로만 하면 '카터'가 마트를 멋지게 누빌 수 있을 거야! 🚀

---

# Smart Autonomous Shopping Cart - 실물 배포 가이드

이 가이드는 **IMU 센서를 제외**한 최종 하드웨어(Jetson Orin Nano, Raspberry Pi) 배포를 위한 실행 순서를 정의합니다. 모든 네트워크는 **노트북 핫스팟(192.168.137.x)** 대역을 기준으로 합니다.

## 0. 네트워크 및 필수 패키지 설정

### ① 기기별 IP 할당 정보

* **노트북 (기지국)**: `192.168.137.1`
* **Jetson Orin Nano (제어)**: `192.168.137.216`
* **Raspberry Pi (UI/인식)**: `192.168.137.202`

### ② 필수 패키지 설치 (Jetson에서 실행)

프론트엔드 통신 및 영상 스트리밍을 위해 설치가 필요합니다.

```bash
sudo apt update
sudo apt install ros-humble-rosbridge-server ros-humble-web-video-server -y

```

### ③ 공통 환경 변수 설정 (셋 다 적용)

각 기기의 `~/.bashrc` 하단에 추가하거나 터미널 실행 시 입력하세요.

```bash
source /opt/ros/humble/setup.bash
export ROS_DOMAIN_ID=0
export ROS_LOCALHOST_ONLY=0
export ROS_IP=<자기 자신 IP>

```

> **주의**: `export ROS_IP=` 부분은 각 기기의 자기 자신 IP를 입력해야 합니다.

---

##  1. Jetson Orin Nano (카트의 두뇌) 실행

젯슨에 SSH로 접속(`ssh Jetson`)하여 순서대로 실행합니다.

### ① 센서 구동 및 확인

```bash
# LiDAR 실행
ros2 launch ydlidar_ros2_driver ydlidar_launch.py

# (별도 터미널) 데이터 확인
ros2 topic echo /scan

```

### ② Nav2 자율주행 엔진 구동

```bash
ros2 launch nav2_bringup bringup_launch.py \
map:=/home/d201/S14P11D201/Embedded/Jetson_Orin_Nano/worlds/mart.yaml \
use_sim_time:=false \
autostart:=true

```

* **[필수 확인]**: `ros2 param get /controller_server cmd_vel` 명령 시 결과가 **`/cmd_vel`**이어야 합니다.

### ③ 통합 컨트롤러 및 통신 서버 실행

```bash
# 1. 상태 관리 컨트롤러
cd ~/S14P11D201/Embedded/Jetson_Orin_Nano
./start_controller.sh

# 2. ROSBridge (프론트 통신용)
ros2 launch rosbridge_server rosbridge_websocket_launch.xml

# 3. Video Server (영상 전송용)
ros2 run web_video_server web_video_server

```

---

## 2. Raspberry Pi (장바구니 & UI) 실행

라즈베리 파이에 접속(`ssh RaspberryPi`)하여 실행합니다.

### ① RFID 서버 구동

```bash
cd ~/S14P11D201/Embedded/Raspberry_Pi
python3 rfid_server.py

```

### ② Vue.js 프론트엔드 구동

1. `frontend/.env` 파일의 `VITE_JETSON_IP`가 `192.168.137.216`인지 확인합니다.
2. 아래 명령어로 프론트를 실행합니다.

```bash
cd ~/S14P11D201/smart-cart-web/frontend
npm run dev -- --host

```

3. 파이의 7인치 LCD 브라우저에서 `http://localhost:5173`에 접속합니다.

```bash
export DISPLAY=:0 && chromium --kiosk --password-store=basic http://localhost:5173
```

---

## 3. 노트북 PC (모니터링 및 초기화)

WSL2 터미널에서 로봇의 위치를 맵에 동기화합니다.

1. **환경 변수 설정**:
```bash
export ROS_IP=192.168.137.1
rviz2

```

2. **초기 위치 동기화**:
* RViz 상단 메뉴의 **[2D Pose Estimate]** 버튼 클릭.
* 실제 카트 위치를 맵에서 찍고, 바라보는 방향으로 드래그하여 화살표를 생성합니다.

---

## 최종 실행 확인 체크리스트

1. [ ] **Network**: 노트북에서 젯슨/파이로 `ping`이 가는가?
2. [ ] **Topic**: `ros2 topic list`를 쳤을 때 모든 기기의 노드가 보이는가?
3. [ ] **Nav2 Param**: `controller_server`의 `cmd_vel` 파라미터가 `/cmd_vel`인가?
4. [ ] **Sync**: RViz의 LiDAR 데이터(빨간 점)가 맵 벽면과 일치하는가?

---