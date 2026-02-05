import math
import time

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from sensor_msgs.msg import Imu, LaserScan
from nav_msgs.msg import Odometry

from motor_hat import MotorDriverHat
from config import MOTOR_SAFE_SPEED, LIDAR_MIN_RANGE, LIDAR_MAX_RANGE

# 쿼터니언(4원수)을 Yaw(회전각)로 변환하는 함수
def quat_to_yaw(q):
    siny_cosp = 2.0 * (q.w * q.z + q.x * q.y)
    cosy_cosp = 1.0 - 2.0 * (q.y * q.y + q.z * q.z)
    return math.atan2(siny_cosp, cosy_cosp)

# 각도를 -π에서 π 사이로 유지하는 함수 (정규화)
def normalize_angle(angle):
    while angle > math.pi:
        angle -= 2.0 * math.pi
    while angle < -math.pi:
        angle += 2.0 * math.pi
    return angle

class StraightFusionController(Node):
    def __init__(self):
        super().__init__("straight_fusion_controller")

        # 토픽 설정
        self.declare_parameter("cmd_in_topic", "/cmd_vel")
        self.declare_parameter("imu_topic", "/imu/data")
        self.declare_parameter("odom_topic", "/odom")
        self.declare_parameter("scan_topic", "/scan")

        # 센서 활성화 여부
        self.declare_parameter("use_imu", True)
        self.declare_parameter("use_odom", True)
        self.declare_parameter("use_lidar", True)

        # 직진 판정 임계값 (이 값보다 회전 명령이 작으면 직진으로 간주)
        self.declare_parameter("straight_linear_threshold", 0.05)
        self.declare_parameter("straight_angular_threshold", 0.05)

        # PID 제어 게인 (Yaw 유지용)
        self.declare_parameter("kp", 2.0)
        self.declare_parameter("ki", 0.0)
        self.declare_parameter("kd", 0.1)
        self.declare_parameter("i_max", 1.0)
        self.declare_parameter("max_correction", 1.0)

        # LiDAR 중앙 유지 설정 (벽면과의 거리 조절용)
        self.declare_parameter("lidar_kp", 0.6)
        self.declare_parameter("lidar_angle_deg", 90.0)
        self.declare_parameter("lidar_window_deg", 10.0)
        self.declare_parameter("lidar_min_range", float(LIDAR_MIN_RANGE))
        self.declare_parameter("lidar_max_range", float(LIDAR_MAX_RANGE))

        # 모터 믹싱 스케일 (속도 가중치)
        self.declare_parameter("linear_scale", 1.0)
        self.declare_parameter("angular_scale", 1.0)

        # 센서 퓨전 알파값 (IMU와 Odom의 신뢰도 비중)
        self.declare_parameter("imu_fusion_alpha", 0.9)

        # 안전 및 타이밍 설정
        self.declare_parameter("control_rate_hz", 30.0)
        self.declare_parameter("cmd_timeout_sec", 0.5)
        self.declare_parameter("manual_mode", False)
        self.declare_parameter("manual_linear", 0.3)

        # 설정값 읽어오기
        self.cmd_in_topic = self.get_parameter("cmd_in_topic").get_parameter_value().string_value
        self.imu_topic = self.get_parameter("imu_topic").get_parameter_value().string_value
        self.odom_topic = self.get_parameter("odom_topic").get_parameter_value().string_value
        self.scan_topic = self.get_parameter("scan_topic").get_parameter_value().string_value

        self.use_imu = self.get_parameter("use_imu").get_parameter_value().bool_value
        self.use_odom = self.get_parameter("use_odom").get_parameter_value().bool_value
        self.use_lidar = self.get_parameter("use_lidar").get_parameter_value().bool_value

        self.straight_linear_threshold = self.get_parameter("straight_linear_threshold").get_parameter_value().double_value
        self.straight_angular_threshold = self.get_parameter("straight_angular_threshold").get_parameter_value().double_value

        self.kp = self.get_parameter("kp").get_parameter_value().double_value
        self.ki = self.get_parameter("ki").get_parameter_value().double_value
        self.kd = self.get_parameter("kd").get_parameter_value().double_value
        self.i_max = self.get_parameter("i_max").get_parameter_value().double_value
        self.max_correction = self.get_parameter("max_correction").get_parameter_value().double_value

        self.lidar_kp = self.get_parameter("lidar_kp").get_parameter_value().double_value
        self.lidar_angle_deg = self.get_parameter("lidar_angle_deg").get_parameter_value().double_value
        self.lidar_window_deg = self.get_parameter("lidar_window_deg").get_parameter_value().double_value
        self.lidar_min_range = self.get_parameter("lidar_min_range").get_parameter_value().double_value
        self.lidar_max_range = self.get_parameter("lidar_max_range").get_parameter_value().double_value

        self.linear_scale = self.get_parameter("linear_scale").get_parameter_value().double_value
        self.angular_scale = self.get_parameter("angular_scale").get_parameter_value().double_value

        self.imu_fusion_alpha = self.get_parameter("imu_fusion_alpha").get_parameter_value().double_value

        self.control_rate_hz = self.get_parameter("control_rate_hz").get_parameter_value().double_value
        self.cmd_timeout_sec = self.get_parameter("cmd_timeout_sec").get_parameter_value().double_value
        self.manual_mode = self.get_parameter("manual_mode").get_parameter_value().bool_value
        self.manual_linear = self.get_parameter("manual_linear").get_parameter_value().double_value

        # 모터 하트웨어 초기화
        self.motor = MotorDriverHat()

        # 데이터 구독(Sub) 설정
        self.cmd_sub = self.create_subscription(Twist, self.cmd_in_topic, self.cmd_callback, 10)
        self.imu_sub = self.create_subscription(Imu, self.imu_topic, self.imu_callback, 50)
        self.odom_sub = self.create_subscription(Odometry, self.odom_topic, self.odom_callback, 30)
        self.scan_sub = self.create_subscription(LaserScan, self.scan_topic, self.scan_callback, 10)

        # 로봇 상태 변수
        self.last_cmd = Twist()
        self.last_cmd_time = time.time()

        self.yaw_imu = 0.0
        self.yaw_odom = 0.0
        self.yaw_fused = 0.0
        self.has_imu = False
        self.has_odom = False
        self.last_imu_time = None

        self.lidar_error = 0.0
        self.has_lidar = False

        self.straight_mode = False
        self.desired_yaw = 0.0
        self.integral = 0.0
        self.last_error = 0.0
        self.last_control_time = None

        # 메인 제어 루프 타이머 실행 (설정한 제어 주기에 맞춰 동작)
        self.timer = self.create_timer(1.0 / self.control_rate_hz, self.control_loop)

        self.get_logger().info(
            f"직진 보정 컨트롤러 시작됨. cmd={self.cmd_in_topic}, imu={self.imu_topic}, odom={self.odom_topic}, scan={self.scan_topic}"
        )

    # 명령(cmd_vel) 콜백: 받은 명령을 저장하고 시간을 기록
    def cmd_callback(self, msg: Twist):
        self.last_cmd = msg
        self.last_cmd_time = time.time()

    # IMU 콜백: 가속도/자이로 데이터를 받아 방향(Yaw) 계산
    def imu_callback(self, msg: Imu):
        if not self.use_imu:
            return

        # 오리엔테이션 데이터가 유효하면 사용, 아니면 자이로 Z축 적분
        q = msg.orientation
        orientation_valid = not (q.x == 0.0 and q.y == 0.0 and q.z == 0.0 and q.w == 0.0)

        if orientation_valid:
            self.yaw_imu = quat_to_yaw(q)
            self.has_imu = True
            return

        t = msg.header.stamp
        now = t.sec + t.nanosec * 1e-9
        if self.last_imu_time is None:
            self.last_imu_time = now
            return

        dt = now - self.last_imu_time
        if dt <= 0.0 or dt > 1.0:
            self.last_imu_time = now
            return

        # 자이로 Z축 각속도를 시간에 대해 적분하여 각도 산출
        self.yaw_imu = normalize_angle(self.yaw_imu + msg.angular_velocity.z * dt)
        self.has_imu = True
        self.last_imu_time = now

    # Odometry 콜백: 인코더 기반 방향 데이터 수집
    def odom_callback(self, msg: Odometry):
        if not self.use_odom:
            return

        q = msg.pose.pose.orientation
        self.yaw_odom = quat_to_yaw(q)
        self.has_odom = True

    # LiDAR 스캔 콜백: 좌/우 벽면과의 거리 차이 계산
    def scan_callback(self, msg: LaserScan):
        if not self.use_lidar:
            return

        # 특정 각도 범위(window)의 거리 평균을 구함
        angle_deg = self.lidar_angle_deg
        window_deg = self.lidar_window_deg

        angle_min = msg.angle_min
        angle_increment = msg.angle_increment
        ranges = msg.ranges

        def get_window(avg_angle_deg):
            angle_rad = math.radians(avg_angle_deg)
            center_index = int((angle_rad - angle_min) / angle_increment)
            half_window = int(math.radians(window_deg) / angle_increment)
            start = max(0, center_index - half_window)
            end = min(len(ranges), center_index + half_window)
            vals = []
            for i in range(start, end):
                r = ranges[i]
                if self.lidar_min_range <= r <= self.lidar_max_range:
                    vals.append(r)
            if not vals:
                return None
            return sum(vals) / len(vals)

        left = get_window(angle_deg)
        right = get_window(-angle_deg)

        if left is None or right is None:
            self.has_lidar = False
            return

        # 거리 에러: 양수면 우측이 더 멀다는 뜻 (로봇이 좌측에 붙음)
        self.lidar_error = right - left
        self.has_lidar = True

    # 센서 퓨전: IMU와 Odom 데이터를 가중치(alpha)에 따라 결합
    def fused_yaw(self):
        if self.use_imu and self.use_odom and self.has_imu and self.has_odom:
            return normalize_angle(self.imu_fusion_alpha * self.yaw_imu + (1.0 - self.imu_fusion_alpha) * self.yaw_odom)
        if self.use_imu and self.has_imu:
            return self.yaw_imu
        if self.use_odom and self.has_odom:
            return self.yaw_odom
        return None

    # 메인 제어 루프
    def control_loop(self):
        now = time.time()
        # 수동 모드면 설정된 속도로 직진, 아니면 입력 명령 사용
        if self.manual_mode:
            cmd_linear = self.manual_linear
            cmd_angular = 0.0
        else:
            # 일정 시간 명령이 없으면 모터 정지 (안전 장치)
            if (now - self.last_cmd_time) > self.cmd_timeout_sec:
                self.motor.stop()
                return
            cmd_linear = self.last_cmd.linear.x
            cmd_angular = self.last_cmd.angular.z

        # 직진 주행 모드 판정 (회전 명령이 거의 없고 선속도가 일정 이상일 때)
        is_straight_cmd = abs(cmd_linear) >= self.straight_linear_threshold and abs(cmd_angular) <= self.straight_angular_threshold

        yaw = self.fused_yaw()
        if yaw is None:
            # 센서 데이터가 없으면 명령 그대로 출력
            self.apply_motor(cmd_linear, cmd_angular)
            return

        # 직진 모드가 아니면 PID 상태 초기화 후 명령 출력
        if not is_straight_cmd:
            self.straight_mode = False
            self.integral = 0.0
            self.last_error = 0.0
            self.last_control_time = None
            self.apply_motor(cmd_linear, cmd_angular)
            return

        # 직진 모드 진입 시 현재 방향을 목표(desired_yaw)로 고정
        if not self.straight_mode:
            self.straight_mode = True
            self.desired_yaw = yaw
            self.integral = 0.0
            self.last_error = 0.0
            self.last_control_time = None

        # PID 계산을 위한 시간 간격(dt) 측정
        t = self.get_clock().now().nanoseconds * 1e-9
        if self.last_control_time is None:
            dt = 0.0
        else:
            dt = t - self.last_control_time
        self.last_control_time = t

        # 에러 계산: 목표 방향 - 현재 방향
        error = normalize_angle(self.desired_yaw - yaw)
        if dt > 0.0 and dt < 1.0:
            self.integral += error * dt
            self.integral = max(-self.i_max, min(self.i_max, self.integral))
            derivative = (error - self.last_error) / dt
        else:
            derivative = 0.0

        self.last_error = error

        # PID 제어량 계산
        correction = self.kp * error + self.ki * self.integral + self.kd * derivative

        # LiDAR 보정 추가 (벽면 중앙 유지)
        if self.use_lidar and self.has_lidar:
            # lidar_error가 양수면 로봇이 좌측에 치우친 것이므로 우측으로 조향
            correction += -self.lidar_kp * self.lidar_error

        # 최대 보정량 제한
        correction = max(-self.max_correction, min(self.max_correction, correction))

        # 최종 속도 출력 (입력 회전량 + 보정량)
        self.apply_motor(cmd_linear, cmd_angular - correction)

    # 모터 명령 적용: 선속도와 각속도를 좌/우 바퀴 출력으로 변환
    def apply_motor(self, linear, angular):
        linear = max(-1.0, min(1.0, linear * self.linear_scale))
        angular = max(-1.0, min(1.0, angular * self.angular_scale))

        # 차동 구동 방식 연산
        left = linear - angular
        right = linear + angular

        # 안전 속도 범위 내로 제한
        left = max(-MOTOR_SAFE_SPEED, min(MOTOR_SAFE_SPEED, left))
        right = max(-MOTOR_SAFE_SPEED, min(MOTOR_SAFE_SPEED, right))

        # 실제 모터 드라이버 제어
        self.motor.drive(left, right)

def main(args=None):
    rclpy.init(args=args)
    node = StraightFusionController()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.motor.stop()
        node.destroy_node()
        rclpy.shutdown()

if __name__ == "__main__":
    main()