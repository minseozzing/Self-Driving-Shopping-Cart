import asyncio
import websockets
import json

# 포트 번호를 입력하세요 (예: 9090)
PORT = None

def try_parse_json(text):
    """
    Attempt to parse a string as JSON.
    Returns the parsed dict/list if successful, otherwise returns the original text.
    """
    if not isinstance(text, str):
        return text
        
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return text

def handle_publish(data):
    topic = data.get("topic")
    msg = data.get("msg")
    print(f"\n[PUBLISH] Topic: {topic}")
    
    # Check if msg is a dict and has 'data' field (standard ROS message structure)
    if not (isinstance(msg, dict) and "data" in msg):
        print(f"  Message: {msg}")
        return

    inner_data = msg["data"]
    parsed_content = try_parse_json(inner_data)

    if isinstance(parsed_content, (dict, list)) and parsed_content != inner_data:
        # It was valid JSON string that got parsed
        print(f"  Data (Parsed JSON): {json.dumps(parsed_content, indent=2, ensure_ascii=False)}")
    else:
        # It was not JSON or already an object
        print(f"  Data (Raw): {inner_data}")

def process_message(message):
    data = try_parse_json(message)
    
    if not isinstance(data, dict):
        print(f"Received non-JSON message: {message}")
        return

    op = data.get("op")
    topic = data.get("topic")

    if op == "advertise":
        print(f"[ADVERTISE] Topic: {topic}, Type: {data.get('type')}")
    elif op == "publish":
        handle_publish(data)
    elif op == "subscribe":
        print(f"[SUBSCRIBE] Topic: {topic}")
    else:
        print(f"[OTHER] {data}")

async def handler(websocket):
    print(f"Client connected: {websocket.remote_address}")
    try:
        async for message in websocket:
            process_message(message)
    except websockets.exceptions.ConnectionClosed:
        print("Client disconnected.")
    except Exception as e:
        print(f"Connection error: {e}")

async def main():
    if PORT is None:
        print("Error: PORT 번호가 설정되지 않았습니다. 스크립트 상단의 PORT 변수를 수정해주세요.")
        return
        
    print(f"Starting ROS Bridge Mock Server on port {PORT}...")
    print("Ensure you have installed websockets: pip install websockets")
    print("Press Ctrl+C to stop.")
    
    async with websockets.serve(handler, "0.0.0.0", PORT):
        await asyncio.Future()  # run forever

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nServer stopped.")