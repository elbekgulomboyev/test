import asyncio
import os
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import FSInputFile
from gtts import gTTS
from ovoz_fayl import ovoz
# Xatoliklarni terminalda ko'rish uchun loglarni yoqamiz
logging.basicConfig(level=logging.INFO)

TOKEN = "8358664623:AAGKEsWUs7D1U97o9L782rTPSxuKoMN-yZg"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer("Salom! Matn yuboring, men uni ovozli qilib beraman.")

@dp.message()
async def text_to_speech_handler(message: types.Message):
    if not message.text:
        return
    
    try:
        text = message.text
        file_path = f"voice_{message.from_user.id}.mp3"
        await ovoz(text,file_path)
        file=FSInputFile(file_path)
        # Fayl nomi har bir foydalanuvchi uchun alohida bo'lishi kerak
        await message.answer_audio(audio=file,caption=f"{message.from_user.full_name}")
        # Fayl nomi har bir foydalanuvchi uchun alohida bo'lishi kerak
        if os.path.exists(path=file_path):
            os.remove(file_path)

    except Exception as e:
        await message.answer(f"xatolik chiqdi ->{e}")

async def main():
    print("Bot ishlamoqda...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())