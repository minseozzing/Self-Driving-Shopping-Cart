#!/bin/bash

# 1. 주인공 로봇 (Waffle Pi) 실행
export TURTLEBOT3_MODEL=waffle_pi
echo "주인공 로봇(waffle_pi)과 Gazebo 월드를 실행합니다..."
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py &

# Gazebo가 완전히 로드될 때까지 대기 (PC 사양에 따라 시간 조절)
echo "Gazebo 로드 대기 중 (15초)..."
sleep 15

# 2. 추종 타겟 (Small Human) 소환
# Burger 로봇 대신 사용자님이 만든 SDF 파일을 소환합니다.
echo "추종 타겟(small_human)을 로봇 정면에 소환합니다..."

# 파일 경로가 ./small_human.sdf 인지 확인하세요. 
# 파묻힘 방지를 위해 z축을 0.5로 설정했습니다.
ros2 run gazebo_ros spawn_entity.py \
    -file ./small_human.sdf \
    -entity small_human \
    -x 0.0 -y 0.0 -z 0.0

echo "------------------------------------------------"
echo "설정 완료! 이제 다른 터미널에서 노드들을 실행하세요."
echo "1. ros2 run follower yolo_node --ros-args -p use_sim_time:=true"
echo "2. ros2 run follower follower_node --ros-args -p use_sim_time:=true"
echo "3. ros2 run rqt_image_view rqt_image_view"
echo "------------------------------------------------"

# 스크립트가 종료되어 Gazebo가 꺼지는 것을 방지
wait
