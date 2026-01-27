import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist
from vision_msgs.msg import Detection2DArray
from rclpy.duration import Duration
import math

class CarterFollower(Node):
    def __init__(self):
        super().__init__('carter_follower')

        # --- 설정값 ---
        self.target_dist = 1.0        # 목표 유지 거리
        self.safe_stop_dist = 0.5     # 충돌 방지 정지 거리
        self.max_linear_vel = 0.3     # 최대 선속도
        self.max_angular_vel = 1.2    # 최대 회전속도 (조금 더 빠르게)
        self.camera_fov = 62.2        # 카메라 화각
        self.img_width = 640
        self.tracking_timeout = Duration(seconds=3.0) # 기억 유지 시간

        # --- 상태 변수 ---
        self.target_angle = 0.0
        self.last_target_time = self.get_clock().now()
        self.is_owner_detected = False

        # --- 통신 설정 ---
        self.yolo_sub = self.create_subscription(Detection2DArray, '/detections', self.yolo_callback, 10)
        self.scan_sub = self.create_subscription(LaserScan, '/scan', self.scan_callback, 10)
        self.cmd_pub = self.create_publisher(Twist, '/cmd_vel', 10)

        self.get_logger().info('Carter 프로젝트 추종 노드가 준비되었습니다.')

    def yolo_callback(self, msg):
        """주인 식별 및 초기 각도 설정"""
        owner_detection = None
        for det in msg.detections:
            if int(det.id) >= 1000: # 주인 식별
                owner_detection = det
                break

        if owner_detection:
            px = owner_detection.bbox.center.position.x
            cx = self.img_width / 2
            # 픽셀 좌표를 실제 각도로 변환 (왼쪽 +, 오른쪽 -)
            self.target_angle = -((px - cx) / self.img_width) * self.camera_fov
            self.last_target_time = self.get_clock().now()
            self.is_owner_detected = True
        else:
            self.is_owner_detected = False

    def scan_callback(self, msg):
        current_time = self.get_clock().now()
        time_diff = current_time - self.last_target_time

        # 1. 타임아웃 체크
        if time_diff > self.tracking_timeout:
            self.stop_robot()
            return

        # 2. 라이다로 정밀 각도/거리 추적
        search_range = 25 if self.is_owner_detected else 60
        min_dist = 5.0
        best_angle = self.target_angle

        center_idx = int(self.target_angle)
        for i in range(center_idx - search_range, center_idx + search_range):
            idx = i % 360
            dist = msg.ranges[idx]
            if 0.15 < dist < min_dist:
                min_dist = dist
                best_angle = i

        self.target_angle = float(best_angle)

        # 3. 제어 명령 생성
        twist = Twist()
        dist_error = min_dist - self.target_dist

        # 선속도 제어 (P-제어, 후진 가능)
        linear_cmd = dist_error * 0.7
        twist.linear.x = max(min(linear_cmd, self.max_linear_vel), -0.25)

        # 회전 제어 (목표 각도를 향해 고개 돌리기)
        angle_rad = self.target_angle * (math.pi / 180.0)
        twist.angular.z = angle_rad * 1.5 
        twist.angular.z = max(min(twist.angular.z, self.max_angular_vel), -self.max_angular_vel)

        self.cmd_pub.publish(twist)

        # 로그 출력 (1초 주기로 제한)
        if int(current_time.nanoseconds / 1e8) % 10 == 0:
            mode = "VISUAL" if self.is_owner_detected else "MEMORY"
            self.get_logger().info(f'[{mode}] 거리: {min_dist:.2f}m, 각도: {self.target_angle:.1f}도')

    def stop_robot(self):
        self.cmd_pub.publish(Twist())

def main(args=None):
    rclpy.init(args=args)
    node = CarterFollower()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.get_logger().info('추종을 중단합니다.')
    finally:
        node.stop_robot()
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
