"""Assignment management handlers."""

from datetime import datetime

from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext

from bot.states.assignment_states import AssignmentState
from bot.services.base import BaseService
from bot.keyboards.reply import main_menu_keyboard, cancel_keyboard
from bot.keyboards.inline import assignment_keyboard, course_select_keyboard, back_to_menu_keyboard
from bot.utils.text import (
    ASSIGNMENT_ADD, ASSIGNMENT_LIST, ASSIGNMENT_EMPTY, ASSIGNMENT_COMPLETED,
    ASK_ASSIGNMENT_TITLE, ASK_ASSIGNMENT_DESCRIPTION, ASK_DEADLINE,
    ASSIGNMENT_ADDED, ASSIGNMENT_OVERDIDE, SELECT_COURSE, NO_COURSE, CANCEL,
    BTN_MY_ASSIGNMENTS, CB_ASSIGNMENT_COMPLETE, CB_ASSIGNMENT_DELETE,
    CB_COURSE_SELECT,
)
from bot.utils.helpers import parse_persian_datetime

router = Router()


@router.message(F.text == BTN_MY_ASSIGNMENTS)
async def assignment_list(message: Message, session):
    """Show user's pending assignments."""
    service = BaseService(session)
    user = await service.users.get_by_telegram_id(message.from_user.id)
    if not user:
        await message.answer("ابتدا ثبت نام کنید.", reply_markup=main_menu_keyboard())
        return

    assignments = await service.assignments.get_pending_by_user(user.id)
    if not assignments:
        await message.answer(ASSIGNMENT_EMPTY, reply_markup=main_menu_keyboard())
        return

    text = "📝 تکالیف شما:\n\n"
    for assignment, course in assignments:
        deadline_str = assignment.deadline.strftime("%Y/%m/%d %H:%M") if assignment.deadline else "نامشخص"
        text += f"🔸 {assignment.title}\n"
        text += f"   📚 {course.name}\n"
        text += f"   ⏰ مهلت: {deadline_str}\n"
        text += f"   {'✅' if assignment.is_completed else '❌'}\n\n"

    await message.answer(text, reply_markup=main_menu_keyboard())


@router.message(F.text == "افزودن تکلیف")
async def add_assignment_start(message: Message, session, state: FSMContext):
    """Start add assignment flow - first select course."""
    service = BaseService(session)
    user = await service.users.get_by_telegram_id(message.from_user.id)
    if not user:
        await message.answer("ابتدا ثبت نام کنید.", reply_markup=main_menu_keyboard())
        return

    courses = await service.courses.get_by_user(user.id)
    if not courses:
        await message.answer(NO_COURSE, reply_markup=main_menu_keyboard())
        return

    await state.set_state(AssignmentState.title)
    await message.answer(ASK_ASSIGNMENT_TITLE, reply_markup=cancel_keyboard())


@router.message(AssignmentState.title)
async def process_assignment_title(message: Message, state: FSMContext):
    """Process assignment title."""
    if message.text == CANCEL:
        await state.clear()
        await message.answer("لغو شد.", reply_markup=main_menu_keyboard())
        return

    await state.update_data(title=message.text)
    await state.set_state(AssignmentState.description)
    await message.answer(ASK_ASSIGNMENT_DESCRIPTION)


@router.message(AssignmentState.description)
async def process_assignment_description(message: Message, state: FSMContext):
    """Process assignment description."""
    if message.text == CANCEL:
        await state.clear()
        await message.answer("لغو شد.", reply_markup=main_menu_keyboard())
        return

    await state.update_data(description=message.text if message.text != " رد شدن" else None)
    await state.set_state(AssignmentState.deadline)
    await message.answer(ASK_DEADLINE)


@router.message(AssignmentState.deadline)
async def process_assignment_deadline(message: Message, state: FSMContext, session):
    """Process deadline and show course selection."""
    if message.text == CANCEL:
        await state.clear()
        await message.answer("لغو شد.", reply_markup=main_menu_keyboard())
        return

    deadline = parse_persian_datetime(message.text)
    if not deadline:
        await message.answer("تاریخ نامعتبر است. لطفاً به فرمت ۱۴۰۳/۰۶/۱۵ ۲۳:۵۹ وارد کنید:")
        return

    await state.update_data(deadline=deadline.isoformat())

    # Show course selection
    service = BaseService(session)
    user = await service.users.get_by_telegram_id(message.from_user.id)
    courses = await service.courses.get_by_user(user.id)

    if not courses:
        # Create without course
        data = await state.get_data()
        await service.assignments.create({
            "course_id": None,
            "title": data["title"],
            "description": data.get("description"),
            "deadline": deadline,
        })
        await state.clear()
        await message.answer(ASSIGNMENT_ADDED.format(title=data["title"]), reply_markup=main_menu_keyboard())
        return

    await message.answer(SELECT_COURSE, reply_markup=course_select_keyboard(courses, f"assignment_course:"))


@router.callback_query(F.data.startswith("assignment_course:"))
async def select_assignment_course(callback: CallbackQuery, state: FSMContext, session):
    """Handle course selection for assignment."""
    course_id = int(callback.data.split(":")[-1])
    data = await state.get_data()

    service = BaseService(session)
    await service.assignments.create({
        "course_id": course_id,
        "title": data["title"],
        "description": data.get("description"),
        "deadline": datetime.fromisoformat(data["deadline"]),
    })

    await state.clear()
    await callback.message.edit_text(ASSIGNMENT_ADDED.format(title=data["title"]))
    await callback.answer()


@router.callback_query(F.data.startswith(CB_ASSIGNMENT_COMPLETE))
async def complete_assignment(callback: CallbackQuery, session):
    """Mark assignment as completed."""
    assignment_id = int(callback.data.split(":")[-1])
    service = BaseService(session)

    await service.assignments.update(assignment_id, {
        "is_completed": True,
        "completed_at": datetime.now(),
    })

    assignment = await service.assignments.get(assignment_id)
    title = assignment.title if assignment else ""
    await callback.message.edit_text(ASSIGNMENT_COMPLETED.format(title=title))
    await callback.answer()


@router.callback_query(F.data.startswith(CB_ASSIGNMENT_DELETE))
async def delete_assignment(callback: CallbackQuery, session):
    """Delete assignment."""
    assignment_id = int(callback.data.split(":")[-1])
    service = BaseService(session)
    await service.assignments.delete(assignment_id)
    await callback.message.edit_text("تکلیف حذف شد.")
    await callback.answer()
