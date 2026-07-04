"""FSM states for assignment management."""

from aiogram.fsm.state import State, StatesGroup


class AssignmentState(StatesGroup):
    title = State()
    description = State()
    deadline = State()
