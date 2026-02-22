# states/form_states.py
from aiogram.fsm.state import State, StatesGroup

# --- FSM ---
class Form(StatesGroup):
    name = State()
    age = State()
    city = State()
    grade = State()
