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

        # --- 설정값 (거리 최적화) ---
        self.target_dist = 1.0       # 목표 유지 거리 (1미터로 상향)
        self.safe_stop_dist = 0.5    # 이 거리보다 가까우면 무조건 정지
        self.max_linear_vel = 0.3    # 최대 선속도
        self.max_angular_vel = 1.0   # 최대 회전속도
        self.camera_fov = 62.2
        self.img_width = 640
        self.tracking_timeout = Duration(seconds=1.5) # 실종 판단 시간

        # --- 상태 변수 ---
        self.target_angle = 0.0
        self.target_distance_lidar = 0.0
        self.last_target_time = self.get_clock().now()
        self.is_owner_detected = False

        # --- 통신 설정 ---
        self.yolo_sub = self.create_subscription(Detection2DArray, '/detections', self.yolo_callback, 10)
        self.scan_sub = self.create_subscription(LaserScan, '/scan', self.scan_callback, 10)
        self.cmd_pub = self.create_publisher(Twist, '/cmd_vel', 10)

        self.get_logger().info('주인 식별 및 라이다 보정 추종 노드가 시작되었습니다.')

    def yolo_callback(self, msg):
        """YOLO 결과 중 '주인(ID 1000~)'만 골라 각도 업데이트"""
        owner_detection = None
        for det in msg.detections:
            # yolo_node에서 주인의 ID는 기존 ID + 1000으로 보냄
            if int(det.id) >= 1000:
                owner_detection = det
                break
        
        if owner_detection:
            px = owner_detection.bbox.center.position.x
            cx = self.img_width / 2
            # 카메라 중심으로부터의 각도 계산
            self.target_angle = -((px - cx) / self.img_width) * (self.camera_fov / 2.0)
            self.last_target_time = self.get_clock().now()
            self.is_owner_detected = True
        else:
            self.is_owner_detected = False

# follower_node.py 의 scan_callback 핵심 로직 변경
    def scan_callback(self, msg):
        current_time = self.get_clock().now()
        time_diff = current_time - self.last_target_time

        # 1. 타임아웃 (3초로 늘림)
        if time_diff > Duration(seconds=3.0):
            self.stop_robot()
            return

        # 2. 라이다 탐색 (카메라가 없으면 탐색 범위를 60도로 넓힘)
        search_range = 25 if self.is_owner_detected else 60 
        min_dist = 5.0
        best_idx = 0

        center_idx = int(self.target_angle)
        for i in range(center_idx - search_range, center_idx + search_range):
            idx = i % 360
            dist = msg.ranges[idx]
            if 0.15 < dist < min_dist:
                min_dist = dist
                best_idx = i

        # [중요] 라이다가 찾은 각도를 target_angle에 업데이트!
        # 이렇게 해야 카메라가 없어도 라이다를 따라 로봇이 회전합니다.
        self.target_angle = float(best_idx) 

        # 3. 제어 (P-제어)
        twist = Twist()
        dist_error = min_dist - self.target_dist
        
        # 선속도 제어 (거리가 멀 때만 전진)
        if min_dist < self.safe_stop_dist:
            twist.linear.x = 0.0
        else:
            twist.linear.x = min(max(dist_error * 0.5, 0.0), self.max_linear_vel)

        # 회전속도 제어 (각도가 0이 되도록 계속 회전)
        angle_rad = self.target_angle * (math.pi / 180.0)
        twist.angular.z = angle_rad * 1.8 # 회전 민감도 상향

        self.cmd_pub.publish(twist)# follower_node.py 의 scan_callback 핵심 로직 변경

    def scan_callback(self, msg):
        current_time = self.get_clock().now()
        time_diff = current_time - self.last_target_time

        # 1. 타임아웃 (3초로 늘림)
        if time_diff > Duration(seconds=3.0):
            self.stop_robot()
            return

        # 2. 라이다 탐색 (카메라가 없으면 탐색 범위를 60도로 넓힘)
        search_range = 25 if self.is_owner_detected else 60 
        min_dist = 5.0
        best_idx = 0

        center_idx = int(self.target_angle)
        for i in range(center_idx - search_range, center_idx + search_range):
            idx = i % 360
            dist = msg.ranges[idx]
            if 0.15 < dist < min_dist:
                min_dist = dist
                best_idx = i

        # [중요] 라이다가 찾은 각도를 target_angle에 업데이트!
        # 이렇게 해야 카메라가 없어도 라이다를 따라 로봇이 회전합니다.
        self.target_angle = float(best_idx) 

        # 3. 제어 (P-제어)
        twist = Twist()
        dist_error = min_dist - self.target_dist
        
        # 선속도 제어 (거리가 멀 때만 전진)
        if min_dist < self.safe_stop_dist:
            twist.linear.x = 0.0
        else:
            twist.linear.x = min(max(dist_error * 0.5, 0.0), self.max_linear_vel)

        # 회전속도 제어 (각도가 0이 되도록 계속 회전)
        angle_rad = self.target_angle * (math.pi / 180.0)
        twist.angular.z = angle_rad * 1.8 # 회전 민감도 상향

        self.cmd_pub.publish(twist)

        # 상태 로그 (카메라가 보고 있는지, 라이다만 의존하는지 확인)
        mode = "VISUAL+LIDAR" if self.is_owner_detected else "LIDAR_ONLY"
        if int(current_time.nanoseconds / 1e8) % 10 == 0: # 1초에 한 번만 출력
            self.get_logger().info(f'[{mode}] 거리: {min_dist:.2f}m, 각도: {self.target_angle:.1f}도')

    def stop_robot(self):
        self.cmd_pub.publish(Twist())

def main(args=None):
    rclpy.init(args=args)
    node = CarterFollower()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.stop_robot()
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
