from aiogram.fsm.state import State, StatesGroup


class FileinfoForm(StatesGroup):
    GET_FILE = State()
