"""Exam management handlers."""

from datetime import datetime

from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext

from bot.states.exam_states import ExamState
from bot.services.base import BaseService
from bot.keyboards.reply import main_menu_keyboard, cancel_keyboard
from bot.keyboards.inline import exam_keyboard, course_select_keyboard, back_to_menu_keyboard
from bot.utils.text import (
    EXAM_ADD, EXAM_LIST, EXAM_EMPTY, ASK_EXAM_TITLE, ASK_EXAM_DATE,
    ASK_EXAM_LOCATION, ASK_EXAM_NOTES, EXAM_ADDED, EXAM_COUNTDOWN,
    SELECT_COURSE, NO_COURSE, CANCEL, BTN_MY_EXAMS, CB_EXAM_DELETE,
    CB_COURSE_SELECT, countdown_text, format_date_persian,
)

router = Router()


@router.message(F.text == BTN_MY_EXAMS)
async def exam_list(message: Message, session):
    """Show upcoming exams."""
    service = BaseService(session)
    user = await service.users.get_by_telegram_id(message.from_user.id)
    if not user:
        await message.answer("ابتدا ثبت نام کنید.", reply_markup=main_menu_keyboard())
        return

    exams = await service.exams.get_upcoming_by_user(user.id)
    if not exams:
        await message.answer(EXAM_EMPTY, reply_markup=main_menu_keyboard())
        return

    text = "🎓 امتحانات پیش رو:\n\n"
    for exam, course in exams:
        countdown = countdown_text(exam.exam_date)
        text += EXAM_COUNTDOWN.format(
            title=exam.title,
            course=course.name,
            date=format_date_persian(exam.exam_date),
            days=0, hours=0,
        ).replace("0 روز و 0 ساعت", countdown)
        if exam.location:
            text += f"\n📍 {exam.location}"
        text += "\n\n"

    await message.answer(text, reply_markup=main_menu_keyboard())


@router.message(F.text == "افزودن امتحان")
async def add_exam_start(message: Message, state: FSMContext):
    """Start add exam flow."""
    await state.set_state(ExamState.title)
    await message.answer(ASK_EXAM_TITLE, reply_markup=cancel_keyboard())


@router.message(ExamState.title)
async def process_exam_title(message: Message, state: FSMContext):
    """Process exam title."""
    if message.text == CANCEL:
        await state.clear()
        await message.answer("لغو شد.", reply_markup=main_menu_keyboard())
        return

    await state.update_data(title=message.text)
    await state.set_state(ExamState.exam_date)
    await message.answer(ASK_EXAM_DATE)


@router.message(ExamState.exam_date)
async def process_exam_date(message: Message, state: FSMContext):
    """Process exam date."""
    if message.text == CANCEL:
        await state.clear()
        await message.answer("لغو شد.", reply_markup=main_menu_keyboard())
        return

    from bot.utils.helpers import parse_persian_datetime
    exam_date = parse_persian_datetime(message.text)
    if not exam_date:
        await message.answer("تاریخ نامعتبر است. لطفاً به فرمت ۱۴۰۳/۰۶/۲۰ ۱۰:۰۰ وارد کنید:")
        return

    await state.update_data(exam_date=exam_date.isoformat())
    await state.set_state(ExamState.location)
    await message.answer(ASK_EXAM_LOCATION)


@router.message(ExamState.location)
async def process_exam_location(message: Message, state: FSMContext):
    """Process exam location."""
    if message.text == CANCEL:
        await state.clear()
        await message.answer("لغو شد.", reply_markup=main_menu_keyboard())
        return

    await state.update_data(location=message.text if message.text != " رد شدن" else None)
    await state.set_state(ExamState.notes)
    await message.answer(ASK_EXAM_NOTES)


@router.message(ExamState.notes)
async def process_exam_notes(message: Message, state: FSMContext, session):
    """Process exam notes and show course selection."""
    if message.text == CANCEL:
        await state.clear()
        await message.answer("لغو شد.", reply_markup=main_menu_keyboard())
        return

    await state.update_data(notes=message.text if message.text != " رد شدن" else None)

    # Show course selection
    service = BaseService(session)
    user = await service.users.get_by_telegram_id(message.from_user.id)
    courses = await service.courses.get_by_user(user.id)

    if not courses:
        data = await state.get_data()
        await service.exams.create({
            "course_id": None,
            "title": data["title"],
            "exam_date": datetime.fromisoformat(data["exam_date"]),
            "location": data.get("location"),
            "notes": data.get("notes"),
        })
        await state.clear()
        await message.answer(EXAM_ADDED.format(title=data["title"]), reply_markup=main_menu_keyboard())
        return

    await message.answer(SELECT_COURSE, reply_markup=course_select_keyboard(courses, "exam_course:"))


@router.callback_query(F.data.startswith("exam_course:"))
async def select_exam_course(callback: CallbackQuery, state: FSMContext, session):
    """Handle course selection for exam."""
    course_id = int(callback.data.split(":")[-1])
    data = await state.get_data()

    service = BaseService(session)
    await service.exams.create({
        "course_id": course_id,
        "title": data["title"],
        "exam_date": datetime.fromisoformat(data["exam_date"]),
        "location": data.get("location"),
        "notes": data.get("notes"),
    })

    await state.clear()
    await callback.message.edit_text(EXAM_ADDED.format(title=data["title"]))
    await callback.answer()


@router.callback_query(F.data.startswith(CB_EXAM_DELETE))
async def delete_exam(callback: CallbackQuery, session):
    """Delete exam."""
    exam_id = int(callback.data.split(":")[-1])
    service = BaseService(session)
    await service.exams.delete(exam_id)
    await callback.message.edit_text("امتحان حذف شد.")
    await callback.answer()
