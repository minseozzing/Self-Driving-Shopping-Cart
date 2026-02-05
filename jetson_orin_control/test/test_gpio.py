import Jetson.GPIO as GPIO
import time

# 🔄 수정된 조합: 11번 빼고 7번 투입!
# 조합: [7, 13, 15, 19]
pins = [7, 13, 15, 19]

GPIO.setmode(GPIO.BOARD)
GPIO.setup(pins, GPIO.OUT, initial=GPIO.HIGH)

print("===========================================")
print("⚡ 핀 전압 ON! (7, 13, 15, 19번)")
print("❌ 11번은 불안해서 버렸음!")
print("===========================================")
print("멀티미터로 7번, 13번, 15번, 19번을 찍어보세요.")
print("확인 끝났으면 엔터 누르세요...")
input() 

GPIO.cleanup()
print("✅ 테스트 종료")