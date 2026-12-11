import asyncio
import time
from datetime import datetime
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from telethon import TelegramClient
from telethon.sessions import StringSession
from telethon.tl.types import UserStatusOnline

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

API_ID = 37405327
API_HASH = "4d415e48b88baec3956776a563951213"
BOT_TOKEN = "8221318531:AAGJUhswG6G1HIKhZXMxgeKX5ccAVAOXnNA"
CHAT_ID = "9008389826"

TARGET_USER = "germanskiy1" 

SESSION_STR = "1ApWapzMBu47u9YXfwLucrJ-r3d2lO7aikyHY5qtfeVipOh1LLlq70_QmlMY7AfdqA1IKsFuNpHEjNMR2_87AcaO3JJZXhieeXkxS0wL_uCcFo6u4rqB68G8PVUQ7P4B9GPWmwdw52h_-FtbHmKLVstj-9xy9GDkPZiwvnN1KKOpehg9GiWox9hTrT3Z_RqJkq8d7MepPaQlXCI-k7qAzpop4YKPjgOFKFCDDAJ8U7Tx4ArsDoAi2aQML7HKTcZIsYnMBKS1ri_8FNaHj_RNbS0ZC4d1CbReEbWT96JDz8suYyul-84LKmBfRUGwWNInVJ2j8PHEGh2ZjaDuzeKw3ArdYT6lUMpw="

client = TelegramClient(StringSession(SESSION_STR), API_ID, API_HASH)

async def send_notification(text):
    try:
        bot = TelegramClient("bot_session", API_ID, API_HASH)
        await bot.start(bot_token=BOT_TOKEN)
        await bot.send_message(CHAT_ID, text)
        await bot.disconnect()
    except Exception as e:
        print(f"ОШИБКА БОТА: {e}")

async def spy_loop():
    print(">>> ПОПЫТКА ПОДКЛЮЧЕНИЯ К TELEGRAM...")
    try:
        await client.connect()
        print(">>> ПОДКЛЮЧЕНИЕ УСПЕШНО!")
    except Exception as e:
        print(f">>> ОШИБКА ПОДКЛЮЧЕНИЯ: {e}")
        return

    print(f">>> Слежка за {TARGET_USER} начата.")
    await send_notification(f"🕵️‍♂️ *Слежка запущена на сервере!*\nЦель: `{TARGET_USER}`\nСкорость: 2 сек.")
    
    last_status = "offline"
    online_start_time = None
    
    while True:
        try:
            print(f"Проверка статуса {TARGET_USER}...")
            user = await client.get_entity(TARGET_USER, use_cache=False)
            
            now = datetime.now()
            time_str = now.strftime("%H:%M:%S")
            
            if isinstance(user.status, UserStatusOnline):
                current_status = "online"
            else:
                current_status = "offline"
                
            print(f"Текущий статус: {current_status}")
                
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
            print(f"ОШИБКА ЦИКЛА: {e}")
            
        await asyncio.sleep(2)

@app.on_event("startup")
async def startup_event():
    print(">>> ЗАПУСК СЕРВЕРА FASTAPI...")
    asyncio.create_task(spy_loop())

@app.get("/")
def read_root():
    return {"status": "Spy is running fast"}
