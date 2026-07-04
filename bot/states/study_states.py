"""FSM states for study tracker."""

from aiogram.fsm.state import State, StatesGroup


class StudyState(StatesGroup):
    course_select = State()
