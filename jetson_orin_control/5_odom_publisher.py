import rclpy
from rclpy.node import Node
from nav_msgs.msg import Odometry
from geometry_msgs.msg import TransformStamped
import tf2_ros
import Jetson.GPIO as GPIO
import numpy as np
import math

# --- 로봇 하드웨어 설정 ---
WHEEL_DIAMETER = 0.064  # 바퀴 지름 (64mm -> 0.064m)
WHEEL_BASE = 0.16       # 좌우 바퀴 중심 간 거리 (직접 측정 후 수정 권장)
PPR = 11                # 엔코더 분해능 (11 pulses per revolution)
GEAR_RATIO = 1         # 기어비 (1:20)
# A상만 체크하므로 한 바퀴당 총 틱수는 PPR * GEAR_RATIO * 2 (상승/하강)
TICKS_PER_REV = PPR * GEAR_RATIO * 2 

# --- 핀 설정 (사용자 배선 반영) ---
L_ENCODER_A = 7
L_ENCODER_B = 31
R_ENCODER_A = 33
R_ENCODER_B = 35

class OdometryPublisher(Node):
    def __init__(self):
        super().__init__('odom_publisher')
        self.odom_pub = self.create_publisher(Odometry, 'odom', 10)
        self.tf_broadcaster = tf2_ros.TransformBroadcaster(self)
        
        # 로봇 상태값
        self.x = 0.0
        self.y = 0.0
        self.th = 0.0
        self.left_ticks = 0
        self.right_ticks = 0
        self.last_time = self.get_clock().now()

        # GPIO 설정
        GPIO.setmode(GPIO.BOARD)
        GPIO.setup([L_ENCODER_A, L_ENCODER_B, R_ENCODER_A, R_ENCODER_B], GPIO.IN, pull_up_down=GPIO.PUD_UP)
        
        # 인터럽트: 바퀴가 돌 때마다 실시간으로 펄스 카운트
        GPIO.add_event_detect(L_ENCODER_A, GPIO.BOTH, callback=self.left_encoder_callback)
        GPIO.add_event_detect(R_ENCODER_A, GPIO.BOTH, callback=self.right_encoder_callback)

        self.timer = self.create_timer(0.05, self.update_odometry) # 20Hz 주기 실행
        print(f"✅ Odom 노드 가동! 바퀴지름: {WHEEL_DIAMETER}m, 기어비: {GEAR_RATIO}")

    def left_encoder_callback(self, channel):
        # [수정] 현재 코드와 정반대로 뒤집음
        if GPIO.input(L_ENCODER_A) == GPIO.input(L_ENCODER_B):
            self.left_ticks -= 1  # (원래 += 였음 -> -= 로 변경)
        else:
            self.left_ticks += 1  # (원래 -= 였음 -> += 로 변경)

    def right_encoder_callback(self, channel):
        # [수정] 현재 코드와 정반대로 뒤집음
        if GPIO.input(R_ENCODER_A) == GPIO.input(R_ENCODER_B):
            self.right_ticks += 1  # (원래 -= 였음 -> += 로 변경)
        else:
            self.right_ticks -= 1  # (원래 += 였음 -> -= 로 변경)

    def update_odometry(self):

        raw_A = GPIO.input(L_ENCODER_A)
        # print(f"👀 현재 29번 핀 상태: {raw_A}")
        
        current_time = self.get_clock().now()
        dt = (current_time - self.last_time).nanoseconds / 1e9
        
        # 틱 변화량을 거리로 변환
        dist_per_tick = (math.pi * WHEEL_DIAMETER) / TICKS_PER_REV
        d_left = self.left_ticks * dist_per_tick
        d_right = self.right_ticks * dist_per_tick
        
        # 변화량 계산 후 틱 초기화
        self.left_ticks = 0
        self.right_ticks = 0

        d_center = (d_left + d_right) / 2.0
        d_th = (d_right - d_left) / WHEEL_BASE

        # 현재 위치(x, y, theta) 업데이트
        self.x += d_center * math.cos(self.th)
        self.y += d_center * math.sin(self.th)
        self.th += d_th

        # 1. TF 발행 (odom -> base_link) - 가짜 TF 명령어 대체
        t = TransformStamped()
        t.header.stamp = current_time.to_msg()
        t.header.frame_id = 'odom'
        t.child_frame_id = 'base_link'
        t.transform.translation.x = self.x
        t.transform.translation.y = self.y
        t.transform.rotation.z = math.sin(self.th / 2.0)
        t.transform.rotation.w = math.cos(self.th / 2.0)
        # self.tf_broadcaster.sendTransform(t)

        # 2. Odom 메시지 발행
        odom = Odometry()
        odom.header.stamp = current_time.to_msg()
        odom.header.frame_id = 'odom'
        odom.child_frame_id = 'base_link'
        odom.pose.pose.position.x = self.x
        odom.pose.pose.position.y = self.y
        odom.pose.pose.orientation.z = math.sin(self.th / 2.0)
        odom.pose.pose.orientation.w = math.cos(self.th / 2.0)
        self.odom_pub.publish(odom)

        self.last_time = current_time

def main():
    rclpy.init()
    node = OdometryPublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        GPIO.cleanup()
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()