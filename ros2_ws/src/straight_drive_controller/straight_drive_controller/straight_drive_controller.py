import math

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from sensor_msgs.msg import Imu


def quat_to_yaw(q):
    # yaw (z-axis rotation) from quaternion
    siny_cosp = 2.0 * (q.w * q.z + q.x * q.y)
    cosy_cosp = 1.0 - 2.0 * (q.y * q.y + q.z * q.z)
    return math.atan2(siny_cosp, cosy_cosp)


def normalize_angle(angle):
    while angle > math.pi:
        angle -= 2.0 * math.pi
    while angle < -math.pi:
        angle += 2.0 * math.pi
    return angle


class StraightDriveController(Node):
    def __init__(self):
        super().__init__("straight_drive_controller")

        self.declare_parameter("cmd_in_topic", "/cmd_vel")
        self.declare_parameter("cmd_out_topic", "/cmd_vel_corrected")
        self.declare_parameter("imu_topic", "/imu/data")
        self.declare_parameter("use_imu", True)
        self.declare_parameter("use_lidar", False)
        self.declare_parameter("straight_linear_threshold", 0.05)
        self.declare_parameter("straight_angular_threshold", 0.05)
        self.declare_parameter("kp", 2.0)
        self.declare_parameter("ki", 0.0)
        self.declare_parameter("kd", 0.1)
        self.declare_parameter("i_max", 1.0)
        self.declare_parameter("max_correction", 1.0)

        self.cmd_in_topic = self.get_parameter("cmd_in_topic").get_parameter_value().string_value
        self.cmd_out_topic = self.get_parameter("cmd_out_topic").get_parameter_value().string_value
        self.imu_topic = self.get_parameter("imu_topic").get_parameter_value().string_value
        self.use_imu = self.get_parameter("use_imu").get_parameter_value().bool_value

        self.straight_linear_threshold = self.get_parameter("straight_linear_threshold").get_parameter_value().double_value
        self.straight_angular_threshold = self.get_parameter("straight_angular_threshold").get_parameter_value().double_value
        self.kp = self.get_parameter("kp").get_parameter_value().double_value
        self.ki = self.get_parameter("ki").get_parameter_value().double_value
        self.kd = self.get_parameter("kd").get_parameter_value().double_value
        self.i_max = self.get_parameter("i_max").get_parameter_value().double_value
        self.max_correction = self.get_parameter("max_correction").get_parameter_value().double_value

        self.cmd_pub = self.create_publisher(Twist, self.cmd_out_topic, 10)
        self.cmd_sub = self.create_subscription(Twist, self.cmd_in_topic, self.cmd_callback, 10)
        self.imu_sub = self.create_subscription(Imu, self.imu_topic, self.imu_callback, 50)

        self.current_yaw = 0.0
        self.has_yaw = False
        self.last_imu_time = None

        self.straight_mode = False
        self.desired_yaw = 0.0
        self.integral = 0.0
        self.last_error = 0.0
        self.last_control_time = None

        self.get_logger().info(
            f"StraightDriveController started. cmd_in={self.cmd_in_topic}, cmd_out={self.cmd_out_topic}, imu={self.imu_topic}"
        )

    def imu_callback(self, msg: Imu):
        if not self.use_imu:
            return

        # Prefer orientation if available
        q = msg.orientation
        orientation_valid = not (q.x == 0.0 and q.y == 0.0 and q.z == 0.0 and q.w == 0.0)
        cov_valid = len(msg.orientation_covariance) == 9 and msg.orientation_covariance[0] >= 0.0

        if orientation_valid and cov_valid:
            self.current_yaw = quat_to_yaw(q)
            self.has_yaw = True
            return

        # Fallback: integrate gyro z
        t = msg.header.stamp
        now = t.sec + t.nanosec * 1e-9
        if self.last_imu_time is None:
            self.last_imu_time = now
            return
        dt = now - self.last_imu_time
        if dt <= 0.0 or dt > 1.0:
            self.last_imu_time = now
            return

        self.current_yaw = normalize_angle(self.current_yaw + msg.angular_velocity.z * dt)
        self.has_yaw = True
        self.last_imu_time = now

    def cmd_callback(self, msg: Twist):
        if not self.use_imu or not self.has_yaw:
            self.cmd_pub.publish(msg)
            return

        linear = msg.linear.x
        angular = msg.angular.z

        is_straight_cmd = abs(linear) >= self.straight_linear_threshold and abs(angular) <= self.straight_angular_threshold

        if not is_straight_cmd:
            self.straight_mode = False
            self.integral = 0.0
            self.last_error = 0.0
            self.last_control_time = None
            self.cmd_pub.publish(msg)
            return

        if not self.straight_mode:
            self.straight_mode = True
            self.desired_yaw = self.current_yaw
            self.integral = 0.0
            self.last_error = 0.0
            self.last_control_time = None

        # PID control on yaw error
        now = self.get_clock().now().nanoseconds * 1e-9
        if self.last_control_time is None:
            dt = 0.0
        else:
            dt = now - self.last_control_time
        self.last_control_time = now

        error = normalize_angle(self.desired_yaw - self.current_yaw)

        if dt > 0.0 and dt < 1.0:
            self.integral += error * dt
            self.integral = max(-self.i_max, min(self.i_max, self.integral))
            derivative = (error - self.last_error) / dt
        else:
            derivative = 0.0

        self.last_error = error

        correction = self.kp * error + self.ki * self.integral + self.kd * derivative
        correction = max(-self.max_correction, min(self.max_correction, correction))

        out = Twist()
        out.linear.x = linear
        out.linear.y = msg.linear.y
        out.linear.z = msg.linear.z
        out.angular.x = msg.angular.x
        out.angular.y = msg.angular.y
        out.angular.z = correction

        self.cmd_pub.publish(out)


def main(args=None):
    rclpy.init(args=args)
    node = StraightDriveController()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
