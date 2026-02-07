import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import board
import busio
from adafruit_pca9685 import PCA9685

# --- [통합 드라이버 클래스] ---
class MotorDriverHat:
    def __init__(self, address, frequency, safe_speed, left_factor, right_factor):
        self.safe_speed = safe_speed
        self.left_factor = left_factor
        self.right_factor = right_factor
        
        try:
            self.i2c = busio.I2C(board.SCL, board.SDA)
            self.pca = PCA9685(self.i2c, address=address)
            self.pca.frequency = frequency
            
            # 채널 할당 (기존 motor_hat.py 로직 유지)
            self.PWMA = self.pca.channels[0]
            self.AIN1 = self.pca.channels[2]
            self.AIN2 = self.pca.channels[1]
            self.BIN1 = self.pca.channels[3]
            self.BIN2 = self.pca.channels[4]
            self.PWMB = self.pca.channels[5]
        except Exception as e:
            raise RuntimeError(f"Motor HAT Hardware Init Failed: {e}")

    def _set_motor(self, pwm_pin, in1_pin, in2_pin, speed):
        speed = max(-self.safe_speed, min(self.safe_speed, speed))
        duty = int(abs(speed) * 65535)
        pwm_pin.duty_cycle = duty

        if speed > 0:
            in1_pin.duty_cycle = 65535
            in2_pin.duty_cycle = 0
        elif speed < 0:
            in1_pin.duty_cycle = 0
            in2_pin.duty_cycle = 65535
        else:
            in1_pin.duty_cycle = 0
            in2_pin.duty_cycle = 0
            pwm_pin.duty_cycle = 0

    def drive(self, left_speed, right_speed):
        self._set_motor(self.PWMA, self.AIN1, self.AIN2, left_speed * self.left_factor)
        self._set_motor(self.PWMB, self.BIN1, self.BIN2, right_speed * self.right_factor)

    def stop(self):
        self.drive(0.0, 0.0)

# --- [ROS 2 노드] ---
class MotorSubscriber(Node):
    def __init__(self):
        super().__init__('motor_subscriber')
        
        # 1. 파라미터 선언
        self.declare_parameters(
            namespace='',
            parameters=[
                ('i2c_address', 0x40),
                ('pwm_frequency', 1000),
                ('motor_safe_speed', 0.6),
                ('linear_scale', 0.8),
                ('angular_scale', 0.2),
                ('left_motor_factor', 1.0),
                ('right_motor_factor', 1.0)
            ]
        )

        # 2. 파라미터 로드
        i2c_addr = self.get_parameter('i2c_address').value
        pwm_freq = self.get_parameter('pwm_frequency').value
        safe_speed = self.get_parameter('motor_safe_speed').value
        self.linear_scale = self.get_parameter('linear_scale').value
        self.angular_scale = self.get_parameter('angular_scale').value
        left_factor = self.get_parameter('left_motor_factor').value
        right_factor = self.get_parameter('right_motor_factor').value

        # 3. 드라이버 초기화
        try:
            self.driver = MotorDriverHat(
                address=i2c_addr,
                frequency=pwm_freq,
                safe_speed=safe_speed,
                left_factor=left_factor,
                right_factor=right_factor
            )
            self.get_logger().info(f"✅ Motor Node Started (Linear Scale: {self.linear_scale})")
        except Exception as e:
            self.get_logger().error(f"❌ Initialization Failed: {e}")
            return

        # 4. 구독
        self.create_subscription(Twist, '/cmd_vel', self.listener_callback, 10)

    def listener_callback(self, msg):
        linear = msg.linear.x * self.linear_scale
        angular = msg.angular.z * self.angular_scale
        
        self.driver.drive(linear - angular, linear + angular)

    def destroy_node(self):
        if hasattr(self, 'driver'):
            self.driver.stop()
        super().destroy_node()

def main(args=None):
    rclpy.init(args=args)
    node = MotorSubscriber()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
