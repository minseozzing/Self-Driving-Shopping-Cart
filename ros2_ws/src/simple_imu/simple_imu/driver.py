import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu
import smbus
import math

# [설정] 아까 확인한 버스 번호 (님은 1번이었음)
BUS_NUM = 1
# [설정] MPU6050 주소
DEVICE_ADDR = 0x68

class IMUDriver(Node):
    def __init__(self):
        super().__init__('imu_driver')
        self.publisher_ = self.create_publisher(Imu, 'imu/data', 10)
        self.timer = self.create_timer(0.1, self.timer_callback) # 0.1초마다 실행
        
        try:
            self.bus = smbus.SMBus(BUS_NUM)
            # 센서 잠 깨우기 (필수)
            self.bus.write_byte_data(DEVICE_ADDR, 0x6B, 0)
            self.get_logger().info(f"MPU6050 연결 성공! (Bus: {BUS_NUM})")
        except Exception as e:
            self.get_logger().error(f"센서 연결 실패! 선 확인하세요. 에러: {e}")
            return

    def read_word_2c(self, reg):
        # 16비트 데이터 읽어서 정수로 변환하는 함수
        high = self.bus.read_byte_data(DEVICE_ADDR, reg)
        low = self.bus.read_byte_data(DEVICE_ADDR, reg+1)
        val = (high << 8) + low
        if (val >= 0x8000):
            return -((65535 - val) + 1)
        else:
            return val

    def timer_callback(self):
        msg = Imu()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = "imu_link"  # 나중에 TF랑 맞출 이름

        try:
            # 1. 가속도(Accel) 읽기 (단위: m/s^2 로 변환)
            # 16384.0 은 센서 기본 설정값(2g)에 따른 스케일
            acc_x = self.read_word_2c(0x3B) / 16384.0 * 9.81
            acc_y = self.read_word_2c(0x3D) / 16384.0 * 9.81
            acc_z = self.read_word_2c(0x3F) / 16384.0 * 9.81

            # 2. 자이로(Gyro) 읽기 (단위: rad/s 로 변환)
            # 131.0 은 센서 기본 설정값(250deg/s)에 따른 스케일
            gyro_x = self.read_word_2c(0x43) / 131.0 * (math.pi / 180)
            gyro_y = self.read_word_2c(0x45) / 131.0 * (math.pi / 180)
            gyro_z = self.read_word_2c(0x47) / 131.0 * (math.pi / 180)

            # 데이터 채우기
            msg.linear_acceleration.x = acc_x
            msg.linear_acceleration.y = acc_y
            msg.linear_acceleration.z = acc_z
            msg.angular_velocity.x = gyro_x
            msg.angular_velocity.y = gyro_y
            msg.angular_velocity.z = gyro_z

            # 발행!
            self.publisher_.publish(msg)

        except Exception as e:
            self.get_logger().warn(f"데이터 읽기 실패: {e}")

def main(args=None):
    rclpy.init(args=args)
    imu_driver = IMUDriver()
    rclpy.spin(imu_driver)
    imu_driver.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
