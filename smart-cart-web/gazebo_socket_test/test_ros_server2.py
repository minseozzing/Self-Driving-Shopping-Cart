import asyncio
import websockets
import json

# 포트 번호
PORT = 9090

# 이전 위치를 기억하기 위한 변수
last_location = {"x": -2.0, "y": -0.5, "code": "START"}

def try_parse_json(text):
    if not isinstance(text, str):
        return text
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return text

def handle_publish(data):
    global last_location
    topic = data.get("topic")
    msg = data.get("msg")
    
    # 1. 목적지 전송 처리
    if topic == "/robot/destination":
        inner_data = try_parse_json(msg.get("data", "{{}}"))
        new_x = inner_data.get("pos_x", 0.0)
        new_y = inner_data.get("pos_y", 0.0)
        new_code = inner_data.get("location_code", "UNKNOWN")
        tag = inner_data.get("tag", "ITEM")

        print("\n" + "="*50)
        print(f"[이동 명령 수신] 분류: {tag}")
        print(f"[출발 지점] (x: {last_location['x']}, y: {last_location['y']}) [{last_location['code']}]")
        print(f"[목표 지점] (x: {new_x}, y: {new_y}) [{new_code}]")
        print("="*50)

        # 현재 도착지를 다음의 출발지로 저장
        last_location = {"x": new_x, "y": new_y, "code": new_code}

    # 2. 모드 변경 처리
    elif topic == "/robot/mode":
        mode = msg.get("data", "UNKNOWN")
        print(f"\n[모드 변경 알림] 현재 로봇 상태: >>> {mode} <<<")

def process_message(message):
    data = try_parse_json(message)
    if not isinstance(data, dict): return

    op = data.get("op")
    if op == "publish":
        handle_publish(data)
    elif op == "advertise":
        print(f"[토픽 선언] {data.get('topic')}")

async def handler(websocket):
    print(f"\n[연결됨] 클라이언트: {websocket.remote_address}")
    try:
        async for message in websocket:
            process_message(message)
    except websockets.exceptions.ConnectionClosed:
        print(f"[연결 끊김] 클라이언트: {websocket.remote_address}")

async def main():
    print("==========================================")
    print(f" ROS Bridge 가짜 서버 실행 중 (포트: {PORT})")
    print(" 출발/도착 위치 추적 기능 활성화됨")
    print("==========================================")
    
    async with websockets.serve(handler, "0.0.0.0", PORT):
        await asyncio.Future()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n서버 종료.")
