import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist
import math

class GazeboFollower(Node):
    def __init__(self):
        super().__init__('gazebo_follower')

        # --- 설정값 ---
        self.target_dist = 0.8       # 목표 유지 거리 (m)
        self.stop_dist = 0.5         # 안전 정지 거리 (m)
        self.scan_angle_window = 60  # 전방 탐색 각도 (+/- 30도)

        # --- 토픽 ---
        self.create_subscription(LaserScan, '/scan', self.scan_callback, 10)
        self.cmd_pub = self.create_publisher(Twist, '/cmd_vel', 10)

        # --- 상태 변수 ---
        self.target_angle = 0.0      # 타겟의 각도 (Degree)
        self.target_range = 0.0      # 타겟까지의 거리 (m)
        self.is_target_found = False # 타겟 발견 여부
        self.lost_counter = 0        # 타겟 상실 시간 카운트

        # 0.1초마다 제어 루프 실행
        self.create_timer(0.1, self.control_loop)

    def scan_callback(self, msg):
        """
        LiDAR 데이터에서 '가장 가까운 물체'를 찾아서 '사람'이라고 가정함.
        (나중에 이 부분이 YOLO 좌표 + LiDAR 거리 융합 로직으로 대체됨)
        """
        ranges = msg.ranges
        min_dist = float('inf')
        min_idx = -1

        # 전방 +/- window 각도 내에서만 타겟 탐색
        # TurtleBot3 LiDAR는 0도가 정면, 0~360 인덱스
        window = self.scan_angle_window // 2

        # 전방 데이터 추출 (0도 기준 좌우)
        front_ranges = ranges[-window:] + ranges[:window]

        # 유효 데이터 중 가장 가까운 것 찾기
        valid_points = []
        for i, r in enumerate(front_ranges):
            if 0.1 < r < 3.5: # 3.5m 이내만 인식
                # 인덱스를 각도로 변환 (-30 ~ +30)
                angle = i - window
                valid_points.append((r, angle))

        if valid_points:
            # 거리 기준으로 정렬하여 가장 가까운 점 선택
            valid_points.sort(key=lambda x: x[0])
            self.target_range, self.target_angle = valid_points[0]
            self.is_target_found = True
            self.lost_counter = 0
        else:
            self.is_target_found = False

    def obstacle_check(self):
        """
        간단한 장애물 회피 로직 (VFF 개념 약식 구현)
        타겟 방향 말고, 다른 방향에 너무 가까운 벽이 있는지 확인
        """
        # (구현 단순화를 위해 여기서는 생략하고, 추종 로직 자체에 집중)
        # 만약 전방에 아주 가까운 장애물이 있으면 True 반환
        if self.target_range < 0.3:
            return True
        return False

    def control_loop(self):
        twist = Twist()

        # 1. [Target Found] 타겟을 보고 있을 때
        if self.is_target_found:
            print(f"Tracking: {self.target_range:.2f}m / {self.target_angle}deg")

            # (A) 회전 제어 (P 제어)
            # 타겟이 중심(0도)에 오도록 회전
            twist.angular.z = self.target_angle * 0.02  # Gain 값 조절 필요

            # (B) 거리 제어 (P 제어)
            if self.target_range > self.target_dist:
                # 목표보다 멀면 전진 (속도 제한 0.22)
                twist.linear.x = min(0.22, (self.target_range - self.target_dist) * 0.5)
            elif self.target_range < self.stop_dist:
                # 너무 가까우면 후진 (안전 거리 확보)
                twist.linear.x = -0.1
            else:
                # 적정 거리면 정지
                twist.linear.x = 0.0

        # 2. [Recovery Mode] 타겟을 놓쳤을 때
        else:
            self.lost_counter += 1
            if self.lost_counter > 20: # 2초 이상 놓치면 복구 모드 진입
                print("Target Lost! Searching...")
                # 제자리에서 천천히 회전하며 주변 탐색
                twist.linear.x = 0.0
                twist.angular.z = 0.3
            else:
                # 잠깐 놓친거면 일단 정지
                twist.linear.x = 0.0
                twist.angular.z = 0.0

        self.cmd_pub.publish(twist)

def main(args=None):
    rclpy.init(args=args)
    node = GazeboFollower()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
