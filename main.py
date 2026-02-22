# main.py
import asyncio
import logging
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

from db import init_db, get_all_students
from dotenv import load_dotenv

from handlers.form import router as form_router
from handlers.menu import router as menu_router
from handlers.students import router as students_router
from handlers.weather import router as weather_router


load_dotenv()

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

bot = Bot(TOKEN)
dp = Dispatcher()

dp.include_router(menu_router)
dp.include_router(form_router)
dp.include_router(students_router)
dp.include_router(weather_router)


# --- ALL STUDENTS/ВСЕ СТУДЕНТЫ В БАЗЕ ---
@dp.message(Command("students"))
async def list_students(message: Message):
    students = get_all_students()

    if not students:
        await message.answer("В базе пока нет студентов.")
        return

    text = "📘 Список студентов:\n\n"

    for name, age, city, grade, chat_id in students:
        text += (
            f"👤 {name}\n" 
            f"Возраст: {age}\n" 
            f"Город: {city}\n" 
            f"Курс: {grade}\n" 
            f"chat_id: {chat_id}\n" 
            f"----------------------\n"
        )

    await message.answer(text)


# --- RUN/ ЗАПУСК ---
async def main():
    init_db()
    await dp.start_polling(bot)

if __name__ == '__main__':
    init_db() # ← создаёт две таблицы: students и weather_history
    asyncio.run(main())
