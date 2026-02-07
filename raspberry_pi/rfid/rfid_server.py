import asyncio
import websockets
import sys
import pygame
import os
from mfrc522 import SimpleMFRC522

# 1. 寃쎈줈 ?ㅼ젙: ?꾩옱 ?뚯씪(rfid_server.py) ?꾩튂 湲곗? 媛숈? ?대뜑??audio/beep.wav 吏??
current_dir = os.path.dirname(os.path.abspath(__file__))
# S14P11D201/raspberry_pi/rfid -> S14P11D201/raspberry_pi/rfid/audio/beep.wav 濡?寃쎈줈 怨꾩궛
sound_path = os.path.join(current_dir, "audio", "beep.wav")

# 2. pygame ?ㅻ뵒??珥덇린??(?쇱쫰踰좊━ ?뚯씠 5 諛?USB ?ㅽ뵾而?理쒖쟻??
pygame.mixer.pre_init(44100, -16, 2, 512)
pygame.mixer.init()

if os.path.exists(sound_path):
    beep_sound = pygame.mixer.Sound(sound_path)
    print(f"?ㅻ뵒??濡쒕뱶 ?꾨즺: {sound_path}")
else:
    print(f"?ㅻ쪟: ?뚯씪??李얠쓣 ???놁뒿?덈떎 -> {sound_path}")
    beep_sound = None

# RFID 由щ뜑湲?媛앹껜 ?앹꽦
reader = SimpleMFRC522()

async def rfid_scanner(websocket):
    print("Vue ???곌껐 ?꾨즺. ?ㅼ틪 ?湲?以?..")
    try:
        while True:
            # RFID 移대뱶 ?쎄린 (Blocking ?⑥닔)
            id, text = reader.read()
            
            if text:
                product_id = text.strip()
                print(f"?ㅼ틪???곹뭹 ID: {product_id}")
                
                # 3. ?뚮━ ?ъ깮 (USB ?ㅽ뵾而?湲곕낯 ?μ튂濡?異쒕젰??
                if beep_sound:
                    beep_sound.play()
                
                # ?뱀냼耳??꾩넚
                await websocket.send(product_id)
                
                # ?곗냽 ?몄떇 諛⑹? ?쒕젅??
                await asyncio.sleep(2)
                
    except Exception as e:
        print(f"RFID ?쎄린 ?ㅻ쪟: {e}")
    
async def main():
    # '0.0.0.0'?쇰줈 紐⑤뱺 ?ㅽ듃?뚰겕 ?묒냽 ?덉슜
    async with websockets.serve(rfid_scanner, "0.0.0.0", 8765):
        print("RFID ?뱀냼耳??쒕쾭媛 8765 ?ы듃?먯꽌 ?쒖옉?섏뿀?듬땲??")
        await asyncio.Future()  # 臾댄븳 ?ㅽ뻾

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("?쒕쾭瑜?醫낅즺?⑸땲??")
