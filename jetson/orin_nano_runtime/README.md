# orin_nano_runtime

실제 로봇 운용용 통합 실행 폴더입니다.

## 주요 파일
- `run_hardware.sh`: 하드웨어 관련 노드 실행
- `run_nav.sh`: Nav2/내비게이션 실행
- `run_app.sh`: 앱/컨트롤러 레이어 실행
- `task.json`: 단계별 실행 태스크 정의

## 실행 방법
```bash
cd ~/S14P11D201/jetson/orin_nano_runtime
./run_hardware.sh
./run_nav.sh
./run_app.sh
```

## 참고
- ROS2 Humble 환경 필요
- `~/S14P11D201/jetson/ros2_ws` 워크스페이스 사용
