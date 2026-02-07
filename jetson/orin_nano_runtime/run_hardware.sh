#!/bin/bash
# 1. ?섎뱶?⑥뼱 湲곕룞 (Odom, LiDAR, IMU, TF, Camera, URDF)
source /opt/ros/humble/setup.bash
source /home/d201/S14P11D201/jetson/ros2_ws/install/setup.bash
ros2 launch launch/robot_hardware.launch.py
