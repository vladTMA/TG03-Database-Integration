# keyboards/reply.py
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Студенты 👥")],
        [KeyboardButton(text="Погода 🌦")],
        [KeyboardButton(text="Файлы 📁")],
        [KeyboardButton(text="Настройки ⚙️")],
        [KeyboardButton(text="Ссылки 🔗")],
    ],
    resize_keyboard=True
)



