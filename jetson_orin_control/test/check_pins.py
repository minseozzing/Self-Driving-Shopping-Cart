import Jetson.GPIO as GPIO
import time

# 핀 번호 설정 (님 설정 그대로)
PINS = [29, 31, 33, 35]

def main():
    # 1. GPIO 설정
    GPIO.setmode(GPIO.BOARD)
    # PUD_UP 설정 필수 (평소에 1, 신호 오면 0)
    GPIO.setup(PINS, GPIO.IN, pull_up_down=GPIO.PUD_UP)

    print("🔍 핀 신호 모니터링 시작 (Ctrl+C로 종료)")
    print("------------------------------------------------------")
    print("   L_A(29) | L_B(31) | R_A(33) | R_B(35)")
    print("------------------------------------------------------")

    try:
        while True:
            # 2. 4개 핀 상태 한꺼번에 읽기
            val_29 = GPIO.input(29)
            val_31 = GPIO.input(31)
            val_33 = GPIO.input(33)
            val_35 = GPIO.input(35)

            # 3. 보기 좋게 출력 (0 또는 1)
            print(f"     {val_29}     |    {val_31}    |    {val_33}    |    {val_35}", end='\r')
            time.sleep(0.1) # 너무 빠르면 눈 아프니까 약간 딜레이

    except KeyboardInterrupt:
        print("\n👋 종료합니다.")
    finally:
        GPIO.cleanup()

if __name__ == '__main__':
    main()