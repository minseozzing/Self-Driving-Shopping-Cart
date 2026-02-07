import os
import sys
from launch import LaunchDescription
from launch.actions import ExecuteProcess

def generate_launch_description():
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

    # 1. Follower Node
    follower_cmd = ExecuteProcess(
        cmd=[
            sys.executable,
            os.path.join(root_dir, 'nodes', 'follower_node.py'),
            '--ros-args',
            '-p', 'use_sim_time:=False',
            '--params-file', os.path.join(root_dir, 'config', 'D201.yaml')
        ],
        output='screen'
    )

    # 2. Real Controller
    controller_cmd = ExecuteProcess(
        cmd=[sys.executable, os.path.join(root_dir, 'nodes', 'real_controller.py'), '--ros-args', '-p', 'use_sim_time:=False'],
        output='screen'
    )

    # 3. [추가] Motor Subscriber (실제 모터 구동 '다리' 역할)
    motor_cmd = ExecuteProcess(
        cmd=[
            sys.executable,
            os.path.join(root_dir, 'nodes', 'sub_motor_control.py'),
            '--ros-args',
            '-p', 'use_sim_time:=False',
            '--params-file', os.path.join(root_dir, 'config', 'hardware.yaml')
        ],
        output='screen'
    )

    return LaunchDescription([follower_cmd, controller_cmd, motor_cmd])