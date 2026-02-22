# handlers/menu.py
from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import CommandStart
from keyboards.reply import main
from keyboards.inline import students_menu, weather_menu, build_links_menu


router = Router()


@router.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Добро пожаловать!\nВыберите раздел:",
        reply_markup=main
    )

@router.message(F.text == "Файлы 📁")
async def files_menu(message: Message):
    await message.answer("Раздел: Файлы")

@router.message(F.text == "Настройки ⚙️")
async def settings_menu(message: Message):
    await message.answer("Раздел: Настройки")

@router.message(F.text == "Студенты 👥")
async def students_menu_handler(message: Message):
    await message.answer(
        "Выберите действие:",
        reply_markup=students_menu
    )

@router.message(F.text == "Погода 🌦")
async def weather_menu_handler(message: Message):
    await message.answer(
        "Выберите действие:",
        reply_markup=weather_menu )

@router.message(F.text == "Ссылки 🔗")
async def links_handler(message: Message):
    await message.answer(
        "Выберите ссылку:",
        reply_markup=build_links_menu()
    )
