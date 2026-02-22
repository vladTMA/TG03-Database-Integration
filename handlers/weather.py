# handlers/weather.py
from aiogram import Router, F
from aiogram.types import CallbackQuery
from aiogram.utils.keyboard import InlineKeyboardBuilder

from db import get_city_from_db, get_cities_from_students, get_weather_history, save_weather
from town_weather import get_weather
from datetime import datetime

router = Router()


@router.callback_query(F.data == "weather_now")
async def weather_now(call: CallbackQuery):
    chat_id = call.message.chat.id
    city = get_city_from_db(chat_id)

    if not city:
        await call.message.answer("Сначала заполните анкету.")
        await call.answer()
        return

    data = await get_weather(city)

    if not data:
        await call.message.answer("Не удалось получить погоду.")
        await call.answer()
        return

    temp = data["main"]["temp"]
    feels = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    wind = data["wind"]["speed"]
    desc = data["weather"][0]["description"]
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # сохраняем в базу
    save_weather(
        student_id=chat_id,
        city=city,
        temperature=temp,
        feels=feels,
        humidity=humidity,
        wind=wind,
        description=desc,
        timestamp=timestamp
    )

    await call.message.answer(
        f"Погода в {city}:\n"
        f"🌡 Температура: {temp}°C\n"
        f"🤔 Ощущается как: {feels}°C\n"
        f"💧 Влажность: {humidity}%\n"
        f"💨 Ветер: {wind} м/с\n"
        f"☁️ Описание: {desc}\n"
        f"🕒 Время: {timestamp}"
    )

    await call.answer()


@router.callback_query(F.data == "weather_history")
async def weather_history_handler(call: CallbackQuery):
    chat_id = call.message.chat.id
    rows = get_weather_history(chat_id)

    if not rows:
        await call.message.answer("История пуста.")
        await call.answer()
        return

    text = "📜 История запросов погоды:\n\n"

    for city, temp, feels, hum, wind, desc, ts in rows:
        text += (
            f"📍 {city}\n"
            f"🌡 {temp}°C (ощущается {feels}°C)\n"
            f"💧 {hum}% | 💨 {wind} м/с\n"
            f"☁️ {desc}\n"
            f"🕒 {ts}\n"
            f"----------------------\n"
        )

    await call.message.answer(text)
    await call.answer()

@router.callback_query(F.data == "choose_city")
async def choose_city(call: CallbackQuery):
    cities = get_cities_from_students()

    if not cities:
        await call.message.answer("История пуста. Сначала запросите погоду.")
        await call.answer()
        return

    kb = InlineKeyboardBuilder()

    for city in cities:
        kb.button(text=city, callback_data=f"city_{city}")

    kb.adjust(2)

    await call.message.answer(
        "Выберите город:",
        reply_markup=kb.as_markup()
    )
    await call.answer()

@router.callback_query(F.data.startswith("city_"))
async def weather_for_city(call: CallbackQuery):
    city = call.data.split("_", 1)[1]

    data = await get_weather(city)
    if not data:
        await call.message.answer("Не удалось получить погоду.")
        await call.answer()
        return

    temp = data["main"]["temp"]
    feels = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    wind = data["wind"]["speed"]
    desc = data["weather"][0]["description"]

    # 🔥 timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # 🔥 Добавляем сохранение в историю
    save_weather(
        student_id=call.message.chat.id,
        city=city, temperature=temp,
        feels=feels,
        humidity=humidity,
        wind=wind,
        description=desc,
        timestamp=timestamp
    )

    await call.message.answer(
        f"Погода в {city}:\n"
        f"🌡 Температура: {temp}°C\n"
        f"🤔 Ощущается как: {feels}°C\n"
        f"💧 Влажность: {humidity}%\n"
        f"💨 Ветер: {wind} м/с\n"
        f"☁️ Описание: {desc}"
    )

    await call.answer()

