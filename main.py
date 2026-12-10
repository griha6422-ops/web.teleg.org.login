import asyncio
import time
from datetime import datetime
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from telethon import TelegramClient
from telethon.tl.types import UserStatusOnline

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- ТВОИ ДАННЫЕ ---
API_ID = 37405327
API_HASH = "4d415e48b88baec3956776a563951213"
BOT_TOKEN = "8221318531:AAGJUhswG6G1HIKhZXMxgeKX5ccAVAOXnNA"
CHAT_ID = "9008389826"

TARGET_USER = "Sonya_f_14" 

# Создаем клиента для слежки
client = TelegramClient("my_spy_session", API_ID, API_HASH)

async def send_notification(text):
    try:
        bot = TelegramClient("bot_session", API_ID, API_HASH)
        await bot.start(bot_token=BOT_TOKEN)
        await bot.send_message(CHAT_ID, text)
        await bot.disconnect()
    except Exception as e:
        print(f"Ошибка бота: {e}")

async def spy_loop():
    await client.start()
    print(f"Слежка за {TARGET_USER} начата на сервере.")
    await send_notification(f"🕵️‍♂️ *Слежка запущена на сервере!*\nЦель: `{TARGET_USER}`")
    
    last_status = "offline"
    online_start_time = None
    
    while True:
        try:
            user = await client.get_entity(TARGET_USER)
            now = datetime.now()
            time_str = now.strftime("%H:%M:%S")
            
            if isinstance(user.status, UserStatusOnline):
                current_status = "online"
            else:
                current_status = "offline"
                
            if current_status == "online" and last_status == "offline":
                online_start_time = now
                text = f"🟢 *ЦЕЛЬ ЗАШЛА В СЕТЬ!*\n🕒 Время: `{time_str}`"
                print(text)
                await send_notification(text)
                    
            elif current_status == "offline" and last_status == "online":
                if online_start_time:
                    duration = now - online_start_time
                    minutes = int(duration.total_seconds() // 60)
                    seconds = int(duration.total_seconds() % 60)
                    text = f"🔴 *ЦЕЛЬ ВЫШЛА ИЗ СЕТИ.*\n🕒 Время: `{time_str}`\n⏳ Был в сети: `{minutes} мин. {seconds} сек.`"
                else:
                    text = f"🔴 *ЦЕЛЬ ВЫШЛА ИЗ СЕТИ.*\n🕒 Время: `{time_str}`"
                    
                print(text)
                await send_notification(text)
                    
            last_status = current_status
            
        except Exception as e:
            print(f"Ошибка: {e}")
            
        await asyncio.sleep(5) # Проверка каждые 5 секунд

@app.on_event("startup")
async def startup_event():
    # Запускаем слежку в фоне при старте сервера
    asyncio.create_task(spy_loop())

@app.get("/")
def read_root():
    return {"status": "Spy is running"}
import asyncio
import requests

async def keep_awake():
    # Твой URL на Render
    url = "https://web-teleg-org-login-1.onrender.com/"
    while True:
        try:
            # Просто стучимся на сервер, чтобы Render видел активность
            requests.get(url)
            print("Keep-alive ping sent")
        except:
            pass
        # Ждем 10 минут (600 секунд)
        await asyncio.sleep(600)

@app.on_event("startup")
async def start_keep_awake():
    asyncio.create_task(keep_awake())
