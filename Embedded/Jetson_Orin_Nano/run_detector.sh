#!/bin/bash
# 4. YOLO Detector 실행 (Docker 내부에서 사용 권장)
source /opt/ros/humble/setup.bash
# Docker 내부 경로에 맞춰 nodes/ 폴더의 스크립트 실행
python3 nodes/detector_node.py
