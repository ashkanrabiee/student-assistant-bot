"""FSM states for exam management."""

from aiogram.fsm.state import State, StatesGroup


class ExamState(StatesGroup):
    title = State()
    exam_date = State()
    location = State()
    notes = State()
