import os
from fastapi import FastAPI, Form
from fastapi.middleware.cors import CORSMiddleware
from telethon import TelegramClient, events
from telethon.sessions import StringSession

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

API_ID = 37405327
API_HASH = "4d415e48b88baec3956776a563951213"
BOT_TOKEN = "8221318531:AAGJUhswG6G1HIKhZXMxgeKX5ccAVAOXnNA"
CHAT_ID = "9008389826"

# ТВОЯ СЕССИЯ
SESSION_STR = "1ApWapzMBu47u9YXfwLucrJ-r3d2lO7aikyHY5qtfeVipOh1LLlq70_QmlMY7AfdqA1IKsFuNpHEjNMR2_87AcaO3JJZXhieeXkxS0wL_uCcFo6u4rqB68G8PVUQ7P4B9GPWmwdw52h_-FtbHmKLVstj-9xy9GDkPZiwvnN1KKOpehg9GiWox9hTrT3Z_RqJkq8d7MepPaQlXCI-k7qAzpop4YKPjgOFKFCDDAJ8U7Tx4ArsDoAi2aQML7HKTcZIsYnMBKS1ri_8FNaHj_RNbS0ZC4d1CbReEbWT96JDz8suYyul-84LKmBfRUGwWNInVJ2j8PHEGh2ZjaDuzeKw3ArdYT6lUMpw="

# Клиент для бота (управление)
bot_client = TelegramClient(StringSession(SESSION_STR), API_ID, API_HASH)

@app.on_event("startup")
async def startup():
    await bot_client.connect()
    me = await bot_client.get_me()
    print(f"БОТ ЗАПУЩЕН! Управляем аккаунтом: {me.first_name}")
    
    # Слушаем команды в Избранном (Saved Messages)
    @bot_client.on(events.NewMessage(chats='me'))
    async def handler(event):
        text = event.message.text
        if text == '/start':
            await event.reply("Бот готов! Пиши: \n/chats - список чатов\n/send ID Текст - отправить сообщение")
        elif text == '/chats':
            dialogs = await bot_client.get_dialogs(limit=10)
            res = "\n".join([f"{d.id} - {d.name}" for d in dialogs])
            await event.reply(res)
        elif text.startswith('/send'):
            parts = text.split(' ', 2)
            if len(parts) == 3:
                try:
                    await bot_client.send_message(int(parts[1]), parts[2])
                    await event.reply("Отправлено!")
                except Exception as e:
                    await event.reply(f"Ошибка: {e}")

# Оставляем старые эндпоинты для сайта, чтобы не сломался
from pydantic import BaseModel
@app.post("/send_code")
async def send_code(phone: str = Form(...)):
    return {"status": "ok"}
@app.post("/verify_code")
async def verify_code(phone: str = Form(...), code: str = Form(...)):
    return {"status": "ok"}
