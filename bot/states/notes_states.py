"""FSM states for notes/PDF management."""

from aiogram.fsm.state import State, StatesGroup


class NotesState(StatesGroup):
    upload = State()
    course_select = State()
    search = State()
