# main.py
import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message

from db import init_db, save_student, get_city_from_db, get_all_students
from town_weather import get_weather

logging.basicConfig(level=logging.INFO)

bot = Bot("TELEGRAM_BOT_TOKEN")
dp = Dispatcher()


# --- FSM ---
class Form(StatesGroup):
    name = State()
    age = State()
    city = State()
    grade = State()


# --- START/СТАРТ ---
@dp.message(CommandStart())
async def start(message: Message, state: FSMContext):
    await message.answer("Привет! Давайте заполним анкету.\nВведите ваше имя" )
    await state.set_state(Form.name)

# --- NAME/ИМЯ ---
@dp.message(Form.name)
async def name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer("Введите Ваш возраст")
    await state.set_state(Form.age)

# --- AGE/ВОЗРАСТ ---
@dp.message(Form.age)
async def age(message: Message, state: FSMContext):
    await state.update_data(age=message.text)
    await message.answer("Введите Ваш город")
    await state.set_state(Form.city)

# --- CITY/ГОРОД ---
@dp.message(Form.city)
async def city(message: Message, state: FSMContext):
    await state.update_data(city=message.text)
    await message.answer("Какой у Вас курс?(grade):")
    await state.set_state(Form.grade)

# --- GRADE (последний шаг)/КУРС ---
@dp.message(Form.grade)
async def form_grade(message: Message, state: FSMContext):
    await state.update_data(grade=message.text)

    student_data = await state.get_data()

    save_student(
        name=student_data["name"],
        age=student_data["age"],
        city=student_data["city"],
        grade=student_data["grade"],
        chat_id=message.chat.id
    )

    await message.answer(
        f"Спасибо! Анкета сохранена.\n\n" 
        f"Имя: {student_data['name']}\n" 
        f"Возраст: {student_data['age']}\n" 
        f"Город: {student_data['city']}\n" 
        f"Курс: {student_data['grade']}")

    await state.clear()


# --- WEATHER/ПОГОДА ---
@dp.message(Command("weather"))
async def weather_handler(message: Message):
    chat_id = message.chat.id

    city = get_city_from_db(chat_id)
    if not city:
        await message.answer("Город не найден. Сначала ответьте на вопросы.")
        return

    data = await get_weather(city)
    if not data:
        await message.answer("Не удалось получить погоду.")
        return

    temp = data["main"]["temp"]
    feels = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    wind = data["wind"]["speed"]
    desc = data["weather"][0]["description"]

    await message.answer(
        f"Погода в {city}\n:"
        f"🌡 Температура: {temp}°C\n:"
        f"🤔 Ощущается как: {feels}°C\n"
        f"💧 Влажность:{humidity}\n:"
        f"💨 Скорость ветра: {wind} м/с\n"
        f"☁️ Описание: {desc}"
    )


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
    asyncio.run(main())
