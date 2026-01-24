import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from std_msgs.msg import String
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult
import json
import time

# ==========================================
# 스마트 카트 자율주행 컨트롤러 V2 (취소 보정 & 로그 강화)
# ==========================================

class SmartCartNavigator(Node):
    def __init__(self):
        super().__init__('smart_cart_navigator')
        
        # 1. Nav2 API 객체 생성
        self.navigator = BasicNavigator()
        
        # 2. 로봇의 마지막 위치 기억 (출발지 로깅용)
        self.last_x = -2.0
        self.last_y = -0.5

        # 3. 초기 위치 설정 및 Nav2 활성화
        self.set_initial_pose()

        # 4. 웹 연동 토픽 구독
        self.subscription = self.create_subscription(
            String,
            '/robot/destination',
            self.destination_callback,
            10
        )
        
        self.mode_sub = self.create_subscription(
            String,
            '/robot/mode',
            self.mode_callback,
            10
        )

        print("\n" + "="*50)
        print(" [Smart Cart V2] 시스템이 준비되었습니다.")
        print(" 웹 프론트엔드로부터 명령을 기다리는 중...")
        print("="*50 + "\n")

    def set_initial_pose(self):
        initial_pose = PoseStamped()
        initial_pose.header.frame_id = 'map'
        initial_pose.header.stamp = self.navigator.get_clock().now().to_msg()
        initial_pose.pose.position.x = self.last_x
        initial_pose.pose.position.y = self.last_y
        initial_pose.pose.orientation.w = 1.0
        
        self.navigator.setInitialPose(initial_pose)

        print("--- [설정] Nav2 서버 연결 대기 중... ---")
        self.navigator.waitUntilNav2Active()
        print("--- [완료] Nav2 서버가 활성화되었습니다! ---")

    def mode_callback(self, msg):
        command = msg.data.upper()
        print(f"\n[모드 변경] 수신됨: >>> {command} <<<")
        
        if command == 'STOP':
            self.navigator.cancelTask()
            print("--- [명령] 주행을 즉시 중단합니다. (Canceled) ---")

    def destination_callback(self, msg):
        try:
            data = json.loads(msg.data)
            target_x = float(data.get('pos_x', 0.0))
            target_y = float(data.get('pos_y', 0.0))
            location_code = data.get('location_code', '알 수 없음')
            tag = data.get('tag', 'ITEM')
            
            # 출발/도착 정보 로그 출력
            print("\n" + "-"*40)
            print(f"[새 목적지 수신: {tag}]")
            print(f"[출발] 현재 위치: ({self.last_x}, {self.last_y})")
            print(f"[도착] 목표 위치: ({target_x}, {target_y}) [{location_code}]")
            print("-"*40)

            # 이동 실행
            self.move_to_goal(target_x, target_y)
            
            # 현재 도착 예정지를 '마지막 위치'로 업데이트
            self.last_x = target_x
            self.last_y = target_y
            
        except Exception as e:
            print(f"[오류] 목적지 처리 실패: {e}")

    def move_to_goal(self, x, y):
        # 주행 중인 작업이 있으면 취소
        if not self.navigator.isTaskComplete():
            print("--- [알림] 기존 경로 취소 중... (0.5초 대기) ---")
            self.navigator.cancelTask()
            # Nav2 액션 서버가 취소를 완료하고 상태를 정리할 시간을 줍니다.
            time.sleep(0.5) 

        goal_pose = PoseStamped()
        goal_pose.header.frame_id = 'map'
        goal_pose.header.stamp = self.navigator.get_clock().now().to_msg()
        goal_pose.pose.position.x = x
        goal_pose.pose.position.y = y
        goal_pose.pose.orientation.w = 1.0

        print(f"--> [{x}, {y}] 좌표로 주행 명령을 전송했습니다.")
        self.navigator.goToPose(goal_pose)

def main(args=None):
    rclpy.init(args=args)
    smart_cart = SmartCartNavigator()

    try:
        rclpy.spin(smart_cart)
    except KeyboardInterrupt:
        print("\n[종료] 사용자에 의해 프로그램이 중단되었습니다.")
    finally:
        smart_cart.navigator.lifecycleShutdown()
        smart_cart.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
