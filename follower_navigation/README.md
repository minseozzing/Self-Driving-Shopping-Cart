제공해주신 최신 구조와 빌드 과정을 반영하여, 내일 바로 복사해서 사용할 수 있도록 **최종 README.md**를 정리해 드립니다.

---

# 사용자 추종 기능

YOLO 기반의 객체 인식과 LiDAR 데이터를 결합하여 사용자를 자동으로 인식하고 추적하는 지능형 카트 기능입니다.

## 파일 구조 및 역할

```text
.
├── start_sim.sh           # Waffle Pi 로봇 실행 및 Small Human 타겟 소환
├── small_human.sdf        # 추종 타겟이 될 사람 모델 (0.4배 축소 버전)
├── yolo11n.pt             # 인공지능 객체 인식 가중치 파일
└── src/follower/follower/
    ├── yolo_node.py       # [시각] YOLO + ReID + FaceMatch로 주인 식별 및 좌표 발행
    ├── follower_node.py   # [제어] LiDAR 거리 측정 및 P-제어로 사용자 추종
    └── torchreid/         # [라이브러리] 객체 재인식(ReID) 기능을 위한 소스 폴더

```

## 필수 패키지 및 환경 구축

프로젝트를 처음 시작하거나 환경이 바뀌었을 때 실행합니다.

```bash
# 1. Python AI 라이브러리 설치
pip install ultralytics torch torchvision insightface onnxruntime gdown tensorboard "numpy<2"

# 2. ReID 라이브러리 설치 (패키지 구조 문제 해결을 위해 git 설치 권장)
pip install git+https://github.com/KaiyangZhou/deep-person-reid.git

# 3. ROS 2 의존성 설치
sudo apt update
sudo apt install ros-humble-cv-bridge ros-humble-vision-msgs -y

```

## 프로젝트 빌드 및 실행 순서

### 0. 빌드 및 환경 로드 (코드 수정 시 필수)

```bash
cd ~/S14P11D201/follower_navigation
colcon build --symlink-install
source install/setup.bash

```

### 터미널 1: 시뮬레이션 환경 실행

```bash
# Waffle Pi와 소형 사람 모델(small_human)이 소환됩니다.
./start_sim.sh

```

### 터미널 2: YOLO 인식 및 Smart Fusion 노드 실행

```bash
source install/setup.bash
ros2 run follower yolo_node

```

### 터미널 3: 로봇 추종 제어 노드 실행

```bash
source install/setup.bash
ros2 run follower follower_node

```

### 터미널 4: 결과 화면 모니터링

```bash
ros2 run rqt_image_view rqt_image_view
# 왼쪽 상단 드롭다운에서 [/yolo_result] 토픽을 선택하세요.

```

---

##긴급 조치 및 디버깅 가이드

**1. 인식이 아예 안 될 때 (박스가 안 뜰 때)**

* `yolo_node.py` 파일의 약 57번 라인에서 `conf=0.3`을 **`conf=0.15`**로 낮추어 감도를 조절하세요.
* Gazebo 카메라 토픽명이 `/camera/image_raw`가 맞는지 `ros2 topic list`로 확인하세요.

**2. 박스는 뜨는데 따라오지 않을 때**

* 박스 위에 초록색으로 **`LOCKED OWNER`** 문구가 뜨는지 확인하세요.
* 안 뜬다면 ReID 매칭이 실패한 것이므로, 테스트를 위해 `yolo_node.py`에서 `is_match = True`로 강제 설정하여 제어 로직부터 점검하세요.

**3. 사람이 너무 작아서 인식을 못 할 때**

* `small_human.sdf` 파일의 `<scale>` 값을 `0.4`에서 **`0.7`** 정도로 키운 후 재소환하세요.

