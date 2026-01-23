ROS 2 Humble 환경에서 TurtleBot3 시뮬레이션(Gazebo)과 Nav2 자율주행을 테스트하기 위한 **전체 설정 및 실행 가이드**입니다.
WSL 환경설정 후 Gazebo, Ros2, TurtleBot3 설치 & 세팅 후 진행바랍니다.
---

# ROS 2 Humble & Gazebo Nav2 자율주행 가이드

## 1. 환경 설정 (최초 1회 필수)

매번 터미널을 열 때마다 환경변수를 입력하는 번거로움과, Gazebo 모델 경로 에러를 방지하기 위해 `.bashrc`에 설정을 등록합니다.

### 1-1. 설정 파일 열기

```bash
nano ~/.bashrc

```

### 1-2. 파일 맨 아래에 다음 내용 추가

```bash
# ==========================================
# [ROS 2 & TurtleBot3 Settings]
# ==========================================
source /opt/ros/humble/setup.bash
export ROS_DOMAIN_ID=30 # (팀원들과 겹치지 않게 숫자는 변경 가능)

# 1. 터틀봇 모델명 지정 (필수)
export TURTLEBOT3_MODEL=waffle_pi

# 2. Gazebo 모델 경로 픽스 (이거 없으면 튕김)
export GAZEBO_MODEL_PATH=$GAZEBO_MODEL_PATH:/opt/ros/humble/share/turtlebot3_gazebo/models

# 3. 그래픽 가속 호환성 모드 (WSL에서 튕김 방지용)
export LIBGL_ALWAYS_SOFTWARE=1

# 4. [청소 단축키] Gazebo 강제 종료 및 데몬 리셋 (명령어: kg)
alias kg='killall -9 gzserver gzclient && ros2 daemon stop && ros2 daemon start && echo "🧹 Gazebo & ROS Cleaned!"'

```

### 1-3. 적용

```bash
source ~/.bashrc

```

### 1-4. ROS 버전 확인

```bash
printenv ROS_DISTRO
# 결과로 'humble'이 나오면 성공

```

---

## 2. 실행 프로세스 (터미널 3개 필요)

자율주행 시뮬레이션을 위해서는 반드시 **3개의 터미널**이 순서대로 켜져 있어야 합니다.

### 재실행 전 필수 루틴 (중요!)

이전 실행 잔여 프로세스 때문에 새 창이 안 뜨거나 에러가 발생합니다. **재실행 전 반드시 청소하세요.**

```bash
kg
# (또는 alias 미등록 시: killall -9 gzserver gzclient)

```

### 터미널 1: Gazebo 시뮬레이터 (맵 & 로봇)

* **기본 맵 (장애물 기둥):**
```bash
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py

```


* **집 맵 (방/거실/문):**
```bash
ros2 launch turtlebot3_gazebo turtlebot3_house.launch.py

```


*(참고: 기본 맵에서는 로봇이 `x=-2.0, y=-0.5` 좌표에서 시작합니다.)*

### 터미널 2: Nav2 네비게이션 서버 (두뇌)

Gazebo가 완전히 켜진 후 실행

```bash
ros2 launch turtlebot3_navigation2 navigation2.launch.py use_sim_time:=True

```

* 터미널에 `Nav2 is ready for use!` 메시지가 뜰 때까지 대기.

### 터미널 3: Python 제어 스크립트 (주문)

```bash
python3 simple_navigator.py

```

---

## 3. 자율주행 Python 코드 (`simple_navigator.py`)

간단하게 시작점에서 도착점까지 주행하는 로직.

### 시작점 x, y
initial_pose.pose.position.x, initial_pose.pose.position.ㅛ

### 도착점 x, y
goal_x, goal_y

---

## 4. 자주 발생하는 에러 & 해결법

| 에러 메시지 / 현상 | 원인 | 해결 방법 |
| --- | --- | --- |
| `process has died [exit code 1, spawn_entity]` | 이전 로봇이 아직 살아있음 (중복 소환) | 터미널에서 `kg` 입력하여 좀비 프로세스 삭제 |
| `file '...launch.py' was not found` | 패키지 경로/파일명 오타 | `ls` 명령어로 실제 파일명 확인 (`empty_world` 등) |
| 로봇이 장애물 앞에서 버벅거림 | 회전 반경 공간 부족 | 장애물을 로봇 코앞이 아닌 **1.5m 이상** 멀리 배치 또는 장애물 크기 수정 후 진행, 추후 로직 수정해야함 |
| `amcl/get_state service not available` | Nav2(터미널 2)가 안 켜짐 | 터미널 2를 켜고 `Nav2 is ready` 뜰 때까지 대기 |