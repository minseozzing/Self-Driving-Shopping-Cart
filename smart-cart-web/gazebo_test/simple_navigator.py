import time
import rclpy
from rclpy.duration import Duration
from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult

def main():
    # 1. ROS 2 초기화
    rclpy.init()

    # 2. Nav2 API(내비게이터) 객체 생성
    # 이 객체가 복잡한 통신을 다 대신 해줍니다.
    navigator = BasicNavigator()

    # 3. 초기 위치 설정 (매우 중요!)
    # 로봇이 켜졌을 때 '나는 맵의 0,0에 있다'라고 Nav2에게 알려주는 과정입니다.
    # (실제 로봇에서는 AMCL이나 GPS로 잡지만, 시뮬레이션은 0,0으로 강제 설정)
    initial_pose = PoseStamped()
    initial_pose.header.frame_id = 'map'
    initial_pose.pose.position.x = -2.0
    initial_pose.pose.position.y = -0.5
    initial_pose.pose.orientation.z = 0.0
    initial_pose.pose.orientation.w = 1.0
    navigator.setInitialPose(initial_pose)

    # 4. Nav2 서버들이 다 켜질 때까지 대기
    # (Planner, Controller, Recoveries 등 서버가 켜지길 기다림)
    print("--- Nav2 서버 연결 대기 중... ---")
    navigator.waitUntilNav2Active()
    print("--- 준비 완료! 이동을 시작합니다. ---")

    # 회전 후 위치 보정
    navigator.spin(spin_dist=6.28)
    while not navigator.isTaskComplete():
      feedback = navigator.getFeedback()
    # =====================================================
    # [목표 지점 설정] 나중에 Vue에서 받은 좌표를 여기에 넣으면 됩니다.
    # =====================================================
    goal_x = 2.0
    goal_y = 0.5

    goal_pose = PoseStamped()
    goal_pose.header.frame_id = 'map'
    goal_pose.header.stamp = navigator.get_clock().now().to_msg()
    goal_pose.pose.position.x = goal_x
    goal_pose.pose.position.y = goal_y
    goal_pose.pose.orientation.w = 1.0 # 회전은 일단 무시 (도착해서 정면 봄)

    print(f"--> 목표 좌표({goal_x}, {goal_y})로 이동 명령 전송!")

    # 5. 핵심: 이동 명령 (비동기)
    # 이 함수 한 줄이면 경로 생성(Path Plan) -> 주행(Control) -> 회피(Avoidance) 다 알아서 함
    navigator.goToPose(goal_pose)

    # 6. 이동 중 상태 모니터링 (피드백 루프)
    while not navigator.isTaskComplete():
        # 남은 거리나 시간 등을 받아볼 수 있음
        feedback = navigator.getFeedback()

        if feedback:
            # 남은 거리가 계속 줄어드는지 확인
            print(f"이동 중... 남은 거리: {feedback.distance_remaining:.2f}m", end='\r')

            # [옵션] 너무 오래 걸리면 취소하는 로직 등을 여기에 추가 가능

    # 7. 결과 처리
    result = navigator.getResult()
    if result == TaskResult.SUCCEEDED:
        print("\n\n[성공] 목적지에 안전하게 도착했습니다!")
    elif result == TaskResult.CANCELED:
        print("\n\n[취소] 작업이 취소되었습니다.")
    elif result == TaskResult.FAILED:
        print("\n\n[실패] 길이 막혔거나 갈 수 없는 곳입니다.")

    # 종료
    navigator.lifecycleShutdown()
    exit(0)

if __name__ == '__main__':
    main()