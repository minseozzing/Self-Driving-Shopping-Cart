import asyncio
import websockets
import sys
from mfrc522 import SimpleMFRC522

# RFID 리더기 객체 생성
reader = SimpleMFRC522()

async def rfid_scanner(websocket):
    print("Vue 앱 연결 완료. 스캔 대기 중...")
    try:
        while True:
            id, text = reader.read()
            
            if text:
                product_id = text.strip()
                print(f"스캔된 상품 ID: {product_id}")
                
                # 웹소켓 전송
                await websocket.send(product_id)
                
                # 연속 인식 방지 (딜레이)
                await asyncio.sleep(2)
                
    except Exception as e:
        print(f"RFID 읽기 오류: {e}")
    
async def main():
    # '0.0.0.0'으로 설정하면 로컬뿐만 아니라 같은 네트워크의 다른 기기에서도 접속 가능합니다.
    async with websockets.serve(rfid_scanner, "0.0.0.0", 8765):
        print("RFID 웹소켓 서버가 8765 포트에서 시작되었습니다.")
        await asyncio.Future()  # run forever

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("서버를 종료합니다.")