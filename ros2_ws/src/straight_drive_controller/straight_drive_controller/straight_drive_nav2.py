import math
import time

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from sensor_msgs.msg import Imu, LaserScan
from nav_msgs.msg import Odometry


def quat_to_yaw(q):
    siny_cosp = 2.0 * (q.w * q.z + q.x * q.y)
    cosy_cosp = 1.0 - 2.0 * (q.y * q.y + q.z * q.z)
    return math.atan2(siny_cosp, cosy_cosp)


def normalize_angle(angle):
    while angle > math.pi:
        angle -= 2.0 * math.pi
    while angle < -math.pi:
        angle += 2.0 * math.pi
    return angle


class StraightNav2Controller(Node):
    def __init__(self):
        super().__init__("straight_drive_nav2")

        # Topics
        self.declare_parameter("cmd_in_topic", "/cmd_vel")
        self.declare_parameter("cmd_out_topic", "/cmd_vel_corrected")
        self.declare_parameter("imu_topic", "/imu/data")
        self.declare_parameter("odom_topic", "/odom")
        self.declare_parameter("scan_topic", "/scan")

        # Enable/disable sensors
        self.declare_parameter("use_imu", True)
        self.declare_parameter("use_odom", True)
        self.declare_parameter("use_lidar", False)

        # Straight detection
        self.declare_parameter("straight_linear_threshold", 0.05)
        self.declare_parameter("straight_angular_threshold", 0.05)

        # Control gains (yaw hold)
        self.declare_parameter("kp", 2.0)
        self.declare_parameter("ki", 0.0)
        self.declare_parameter("kd", 0.1)
        self.declare_parameter("i_max", 1.0)
        self.declare_parameter("max_correction", 1.0)

        # LiDAR centering
        self.declare_parameter("lidar_kp", 0.6)
        self.declare_parameter("lidar_angle_deg", 90.0)
        self.declare_parameter("lidar_window_deg", 10.0)
        self.declare_parameter("lidar_min_range", 0.1)
        self.declare_parameter("lidar_max_range", 10.0)

        # Fusion
        self.declare_parameter("imu_fusion_alpha", 0.9)

        # Timing
        self.declare_parameter("cmd_timeout_sec", 0.5)

        # Read params
        self.cmd_in_topic = self.get_parameter("cmd_in_topic").get_parameter_value().string_value
        self.cmd_out_topic = self.get_parameter("cmd_out_topic").get_parameter_value().string_value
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

        self.imu_fusion_alpha = self.get_parameter("imu_fusion_alpha").get_parameter_value().double_value
        self.cmd_timeout_sec = self.get_parameter("cmd_timeout_sec").get_parameter_value().double_value

        # Pub/sub
        self.cmd_pub = self.create_publisher(Twist, self.cmd_out_topic, 10)
        self.cmd_sub = self.create_subscription(Twist, self.cmd_in_topic, self.cmd_callback, 10)
        self.imu_sub = self.create_subscription(Imu, self.imu_topic, self.imu_callback, 50)
        self.odom_sub = self.create_subscription(Odometry, self.odom_topic, self.odom_callback, 30)
        self.scan_sub = self.create_subscription(LaserScan, self.scan_topic, self.scan_callback, 10)

        # State
        self.last_cmd = Twist()
        self.last_cmd_time = time.time()

        self.yaw_imu = 0.0
        self.yaw_odom = 0.0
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

        self.get_logger().info(
            f"StraightNav2Controller started. in={self.cmd_in_topic}, out={self.cmd_out_topic}"
        )

    def cmd_callback(self, msg: Twist):
        self.last_cmd = msg
        self.last_cmd_time = time.time()

    def imu_callback(self, msg: Imu):
        if not self.use_imu:
            return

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

        self.yaw_imu = normalize_angle(self.yaw_imu + msg.angular_velocity.z * dt)
        self.has_imu = True
        self.last_imu_time = now

    def odom_callback(self, msg: Odometry):
        if not self.use_odom:
            return

        q = msg.pose.pose.orientation
        self.yaw_odom = quat_to_yaw(q)
        self.has_odom = True

    def scan_callback(self, msg: LaserScan):
        if not self.use_lidar:
            return

        angle_min = msg.angle_min
        angle_increment = msg.angle_increment
        ranges = msg.ranges

        def get_window(avg_angle_deg):
            angle_rad = math.radians(avg_angle_deg)
            center_index = int((angle_rad - angle_min) / angle_increment)
            half_window = int(math.radians(self.lidar_window_deg) / angle_increment)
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

        left = get_window(self.lidar_angle_deg)
        right = get_window(-self.lidar_angle_deg)

        if left is None or right is None:
            self.has_lidar = False
            return

        self.lidar_error = right - left
        self.has_lidar = True

    def fused_yaw(self):
        if self.use_imu and self.use_odom and self.has_imu and self.has_odom:
            return normalize_angle(self.imu_fusion_alpha * self.yaw_imu + (1.0 - self.imu_fusion_alpha) * self.yaw_odom)
        if self.use_imu and self.has_imu:
            return self.yaw_imu
        if self.use_odom and self.has_odom:
            return self.yaw_odom
        return None

    def control(self):
        now = time.time()
        if (now - self.last_cmd_time) > self.cmd_timeout_sec:
            return None
        cmd = self.last_cmd

        is_straight_cmd = abs(cmd.linear.x) >= self.straight_linear_threshold and abs(cmd.angular.z) <= self.straight_angular_threshold
        yaw = self.fused_yaw()
        if yaw is None or not is_straight_cmd:
            return cmd

        if not self.straight_mode:
            self.straight_mode = True
            self.desired_yaw = yaw
            self.integral = 0.0
            self.last_error = 0.0
            self.last_control_time = None

        t = self.get_clock().now().nanoseconds * 1e-9
        if self.last_control_time is None:
            dt = 0.0
        else:
            dt = t - self.last_control_time
        self.last_control_time = t

        error = normalize_angle(self.desired_yaw - yaw)
        if dt > 0.0 and dt < 1.0:
            self.integral += error * dt
            self.integral = max(-self.i_max, min(self.i_max, self.integral))
            derivative = (error - self.last_error) / dt
        else:
            derivative = 0.0
        self.last_error = error

        correction = self.kp * error + self.ki * self.integral + self.kd * derivative
        if self.use_lidar and self.has_lidar:
            correction += -self.lidar_kp * self.lidar_error
        correction = max(-self.max_correction, min(self.max_correction, correction))

        out = Twist()
        out.linear = cmd.linear
        out.angular = cmd.angular
        out.angular.z = cmd.angular.z + correction
        return out


def main(args=None):
    rclpy.init(args=args)
    node = StraightNav2Controller()
    rate = node.create_rate(30)
    try:
        while rclpy.ok():
            rclpy.spin_once(node, timeout_sec=0.01)
            out = node.control()
            if out is not None:
                node.cmd_pub.publish(out)
            rate.sleep()
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
