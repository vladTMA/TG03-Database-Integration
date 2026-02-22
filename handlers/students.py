# handlers/students.py
from aiogram import Router, F
from aiogram.types import CallbackQuery
from aiogram.fsm.context import FSMContext
from db import get_all_students, clear_students_table
from states.form_states import Form


router = Router()


@router.callback_query(F.data == "fill_form")
async def start_form(call: CallbackQuery, state: FSMContext):
    await call.message.answer("Введите ваше имя")
    await state.set_state(Form.name)
    await call.answer()

@router.callback_query(F.data == "all_students")
async def show_students(call: CallbackQuery):
    students = get_all_students()
    if not students:
        await call.message.answer("В базе нет студентов.")
    else:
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
        await call.message.answer(text)
    await call.answer()

@router.callback_query(F.data == "clear_students")
async def clear_students(call: CallbackQuery):
    clear_students_table()
    await call.message.answer("Таблица студентов очищена.")
    await call.answer()
