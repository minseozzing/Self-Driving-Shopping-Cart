import time
import rclpy
from rclpy.duration import Duration
from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult

def main():
    # 1. ROS 2 초기화
    rclpy.init()

    # 2. Nav2 API(내비게이터) 객체 생성
    navigator = BasicNavigator()

    # 3. 초기 위치 설정 (매우 중요!)
    initial_pose = PoseStamped()
    initial_pose.header.frame_id = 'map'
    initial_pose.pose.position.x = -2.0
    initial_pose.pose.position.y = -0.5
    initial_pose.pose.orientation.z = 0.0
    initial_pose.pose.orientation.w = 1.0
    navigator.setInitialPose(initial_pose)

    # 4. Nav2 서버들이 다 켜질 때까지 대기
    print("--- Nav2 서버 연결 대기 중... ---")
    navigator.waitUntilNav2Active()
    print("--- 준비 완료! 이동을 시작합니다. ---")

    # =====================================================
    # [목표 지점 설정]
    # =====================================================
    goal_x = 2.0
    goal_y = 0.5

    goal_pose = PoseStamped()
    goal_pose.header.frame_id = 'map'
    goal_pose.header.stamp = navigator.get_clock().now().to_msg()
    goal_pose.pose.position.x = goal_x
    goal_pose.pose.position.y = goal_y
    goal_pose.pose.orientation.w = 1.0

    print(f"--> 목표 좌표({goal_x}, {goal_y})로 이동 명령 전송!")

    # 5. 이동 명령
    navigator.goToPose(goal_pose)

    # 6. 이동 중 상태 모니터링
    while not navigator.isTaskComplete():
        feedback = navigator.getFeedback()
        if feedback:
            print(f"이동 중... 남은 거리: {feedback.distance_remaining:.2f}m", end='\r')

    # 7. 결과 처리
    result = navigator.getResult()
    if result == TaskResult.SUCCEEDED:
        print("\n\n[성공] 목적지에 안전하게 도착했습니다!")
    elif result == TaskResult.CANCELED:
        print("\n\n[취소] 작업이 취소되었습니다.")
    elif result == TaskResult.FAILED:
        print("\n\n[실패] 주행 실패")

    navigator.lifecycleShutdown()
    exit(0)

if __name__ == '__main__':
    main()
