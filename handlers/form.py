# handlers/form.py
from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from states.form_states import Form

router = Router()

@router.message(Form.name)
async def form_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer("Введите ваш возраст")
    await state.set_state(Form.age)

@router.message(Form.age)
async def form_age(message: Message, state: FSMContext):
    await state.update_data(age=message.text)
    await message.answer("Введите ваш город")
    await state.set_state(Form.city)

@router.message(Form.city)
async def form_city(message: Message, state: FSMContext):
    await state.update_data(city=message.text)
    await message.answer("Введите ваш курс")
    await state.set_state(Form.grade)

@router.message(Form.grade)
async def form_grade(message: Message, state: FSMContext):
    await state.update_data(grade=message.text)
    data = await state.get_data()

    await message.answer(
        f"Анкета сохранена!\n\n"
        f"Имя: {data['name']}\n"
        f"Возраст: {data['age']}\n"
        f"Город: {data['city']}\n"
        f"Курс: {data['grade']}"
    )

    await state.clear()
