#!/bin/bash
# 1. 하드웨어 기동 (Odom, LiDAR, IMU, TF, Camera, URDF)
source /opt/ros/humble/setup.bash
source /home/d201/ros2_ws/install/setup.bash
ros2 launch launch/robot_hardware.launch.py