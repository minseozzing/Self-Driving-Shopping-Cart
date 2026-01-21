#!/usr/bin/env python
import RPi.GPIO as GPIO
from mfrc522 import SimpleMFRC522

reader = SimpleMFRC522()

try:
    print("RFID 移대뱶瑜?由щ뜑湲곗뿉 媛源뚯씠 ?二쇱꽭??..")
    id, text = reader.read()
    print(f"移대뱶 ID: {id}")
    print(f"湲곕줉???댁슜: {text}")
finally:
    GPIO.cleanup()
