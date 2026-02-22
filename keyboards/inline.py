# keyboards/inline.py
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder


students_menu = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Заполнить анкету 📝", callback_data="fill_form")],
        [InlineKeyboardButton(text="Все студенты 📘", callback_data="all_students")],
        [InlineKeyboardButton(text="Очистить таблицу ❌", callback_data="clear_students")],
    ]
)

weather_menu = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Погода сейчас 🌦", callback_data="weather_now")],
        [InlineKeyboardButton(text="История запросов 📜", callback_data="weather_history")],
        [InlineKeyboardButton(text="Выбрать город 🏙", callback_data="choose_city")],
    ]
)


def build_links_menu():
    links = {
        "Новости 📰": "https://news.yandex.ru",
        "Музыка 🎵": "https://music.yandex.ru",
        "Видео ▶️": "https://www.youtube.com",
    }

    kb = InlineKeyboardBuilder()

    for text, url in links.items():
        kb.button(text=text, url=url)

    kb.adjust(1)  # по одной кнопке в строке
    return kb.as_markup()


