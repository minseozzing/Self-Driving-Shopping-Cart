import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_xml.launch_description_sources import XMLLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    current_dir = os.path.dirname(os.path.realpath(__file__))

    # [중요] 환경 변수에서 모델명 읽기 (기본값: waffle_pi)
    turtlebot_model = os.environ.get('TURTLEBOT3_MODEL', 'waffle_pi')
    print(f"!!! [simulation_launch] Using Model: {turtlebot_model} (FIXED) !!!")

    # 1. 경로 설정
    nav2_bringup_dir = get_package_share_directory('nav2_bringup')
    gazebo_ros_dir = get_package_share_directory('gazebo_ros')
    turtlebot3_gazebo_dir = get_package_share_directory('turtlebot3_gazebo')
    turtlebot3_desc_dir = get_package_share_directory('turtlebot3_description')

    map_file = os.path.join(current_dir, 'test', 'test_map.yaml')
    world_file = os.path.join(current_dir, 'test', 'test_map.world')

    # [핵심] nav2_bringup의 waffle.model 대신, turtlebot3_gazebo의 진짜 모델 파일 사용
    sdf_path = os.path.join(turtlebot3_gazebo_dir, 'models', f'turtlebot3_{turtlebot_model}', 'model.sdf')
    urdf_path = os.path.join(turtlebot3_desc_dir, 'urdf', f'turtlebot3_{turtlebot_model}.urdf')

    # 2. Launch 설정
    use_rviz = LaunchConfiguration('use_rviz')
    headless = LaunchConfiguration('headless')

    declare_use_rviz = DeclareLaunchArgument('use_rviz', default_value='False')
    declare_headless = DeclareLaunchArgument('headless', default_value='False')

    # 3. Gazebo 서버 & 클라이언트 실행
    gzserver_cmd = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(gazebo_ros_dir, 'launch', 'gzserver.launch.py')),
        launch_arguments={'world': world_file}.items()
    )

    gzclient_cmd = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(gazebo_ros_dir, 'launch', 'gzclient.launch.py')),
        # headless가 True일 때만 실행 안 함 (여기서는 간단히 조건 없이 추가하거나 조건부 추가 가능)
        # 보통은 그냥 실행해도 무방
    )

    # 4. Robot State Publisher (URDF 로드)
    # Waffle Pi의 관절/센서 위치 정보를 발행합니다.
    with open(urdf_path, 'r') as infp:
        robot_desc = infp.read()

    robot_state_publisher_cmd = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[{'use_sim_time': True, 'robot_description': robot_desc}]
    )

    # 5. 로봇 소환 (Spawn Entity)
    # [핵심] 여기서 우리가 찾은 sdf_path(Waffle Pi)를 강제로 집어넣습니다.
    spawn_turtlebot_cmd = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=[
            '-entity', f'turtlebot3_{turtlebot_model}',
            '-file', sdf_path,
            '-x', '-5.0', '-y', '5.0', '-z', '0.01'
        ],
        output='screen'
    )

    # 6. Nav2 실행 (Bringup)
    # 이제 맵과 네비게이션 스택을 켭니다.
    bringup_cmd = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(nav2_bringup_dir, 'launch', 'bringup_launch.py')),
        launch_arguments={
            'map': map_file,
            'use_sim_time': 'True',
            'autostart': 'True', # 자동으로 활성화
            'params_file': os.path.join(nav2_bringup_dir, 'params', 'nav2_params.yaml') # 기본 파라미터 사용
        }.items()
    )

    # 7. Rosbridge Server 실행
    try:
        rosbridge_dir = get_package_share_directory('rosbridge_server')
        start_rosbridge = IncludeLaunchDescription(
            XMLLaunchDescriptionSource(os.path.join(rosbridge_dir, 'launch', 'rosbridge_websocket_launch.xml'))
        )
        nodes_to_start = [
            declare_use_rviz,
            declare_headless,
            gzserver_cmd,
            gzclient_cmd,
            robot_state_publisher_cmd,
            spawn_turtlebot_cmd,
            bringup_cmd,
            start_rosbridge
        ]
    except Exception as e:
        print(f"!! Rosbridge Error: {e}")
        nodes_to_start = [
            declare_use_rviz,
            declare_headless,
            gzserver_cmd,
            gzclient_cmd,
            robot_state_publisher_cmd,
            spawn_turtlebot_cmd,
            bringup_cmd
        ]

    return LaunchDescription(nodes_to_start)