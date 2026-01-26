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
        self.target_dist = 0.6
        self.stop_dist = 0.3
        self.max_linear_vel = 0.25
        self.camera_fov = 62.2
        self.img_width = 640
        self.tracking_timeout = Duration(seconds=2.0) # 카메라 실종 후 버티는 시간

        # --- 변수 초기화 ---
        self.target_angle = 0.0
        self.last_target_time = self.get_clock().now()
        self.is_tracking = False

        self.yolo_sub = self.create_subscription(Detection2DArray, '/detections', self.yolo_callback, 10)
        self.scan_sub = self.create_subscription(LaserScan, '/scan', self.scan_callback, 10)
        self.cmd_pub = self.create_publisher(Twist, '/cmd_vel', 10)

        self.get_logger().info('기억력을 장착한 추종 노드가 시작되었습니다.')

    def yolo_callback(self, msg):
        """카메라에서 타겟을 발견하면 위치와 시간을 업데이트"""
        if len(msg.detections) > 0:
            px = msg.detections[0].bbox.center.position.x
            cx = self.img_width / 2
            self.target_angle = -((px - cx) / self.img_width) * self.camera_fov
            self.last_target_time = self.get_clock().now()
            self.is_tracking = True
        else:
            # yolo_callback에서는 is_tracking을 바로 False로 만들지 않습니다.
            # scan_callback에서 타임아웃을 체크할 거예요.
            pass

    def scan_callback(self, msg):
        current_time = self.get_clock().now()
        time_diff = current_time - self.last_target_time

        # 1. 완전 실종 체크 (설정한 시간보다 오래 안 보이면 정지)
        if time_diff > self.tracking_timeout:
            if self.is_tracking:
                self.get_logger().warn('타겟을 완전히 놓쳤습니다. 정지합니다.')
                self.is_tracking = False
            self.stop_robot()
            return

        # 2. 라이다로 타겟 위치 정밀화 (혹은 추정)
        # 마지막으로 알려진 각도 주변 30도 범위를 탐색합니다.
        search_window = 30 
        best_angle = self.target_angle
        min_dist = 3.5

        start_angle = int(self.target_angle - search_window)
        end_angle = int(self.target_angle + search_window)

        for i in range(start_angle, end_angle):
            idx = i
            if idx < 0: idx += 360
            if idx >= 360: idx -= 360
            
            dist = msg.ranges[idx]
            if 0.1 < dist < min_dist:
                min_dist = dist
                best_angle = i

        # 3. 타겟 각도 업데이트 (라이다가 찾은 최적의 위치로 보정)
        self.target_angle = float(best_angle)
        
        # 4. 제어 명령 생성
        twist = Twist()
        dist_error = min_dist - self.target_dist

        if min_dist < self.stop_dist:
            twist.linear.x = 0.0
        else:
            # 거리 비례 제어
            twist.linear.x = dist_error * 0.5
            twist.linear.x = min(twist.linear.x, self.max_linear_vel)

        # 회전 비례 제어 (각도가 클수록 더 빨리 회전)
        twist.angular.z = (self.target_angle * (math.pi / 180.0)) * 2.0
        
        self.cmd_pub.publish(twist)
        
        status = "포착" if time_diff.nanoseconds < 1e8 else "추정"
        self.get_logger().info(f'[{status}] 각도: {self.target_angle:.1f}도, 거리: {min_dist:.2f}m')

    def stop_robot(self):
        self.cmd_pub.publish(Twist())

def main(args=None):
    rclpy.init(args=args)
    node = CarterFollower()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
