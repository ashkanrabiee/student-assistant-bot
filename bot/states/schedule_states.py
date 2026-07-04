"""FSM states for schedule management."""

from aiogram.fsm.state import State, StatesGroup


class RegistrationState(StatesGroup):
    name = State()
    university = State()
    major = State()
    semester = State()


class CourseState(StatesGroup):
    name = State()
    professor = State()
    room = State()


class ClassScheduleState(StatesGroup):
    day = State()
    start_time = State()
    end_time = State()
