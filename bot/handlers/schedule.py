"""Course and schedule management handlers."""

from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext

from bot.states.schedule_states import CourseState, ClassScheduleState
from bot.services.base import BaseService
from bot.keyboards.reply import main_menu_keyboard, cancel_keyboard, day_select_keyboard
from bot.keyboards.inline import course_select_keyboard, confirm_keyboard, back_to_menu_keyboard
from bot.utils.text import (
    COURSE_ADD, COURSE_EDIT, COURSE_DELETE, COURSE_LIST, COURSE_EMPTY,
    ASK_COURSE_NAME, ASK_PROFESSOR, ASK_ROOM, COURSE_ADDED, COURSE_UPDATED,
    COURSE_DELETED, SELECT_COURSE, NO_COURSE, SCHEDULE_TODAY, SCHEDULE_WEEKLY,
    SCHEDULE_EMPTY, SCHEDULE_ITEM, ASK_DAY, ASK_START_TIME, ASK_END_TIME,
    SCHEDULE_CLASS_ADDED, SCHEDULE_CLASS_DELETED, DAYS, BTN_TODAY_SCHEDULE,
    BTN_WEEKLY_SCHEDULE, BTN_MY_COURSES, CANCEL, SUCCESS, ERROR,
    CB_COURSE_SELECT, CB_COURSE_DELETE, CB_CLASS_DELETE, CB_CLASS_ADD,
)
from bot.utils.helpers import get_current_day_of_week, parse_time_string, time_to_string
from bot.utils.validators import validate_time

router = Router()


# ── Today's Schedule ──────────────────────────────────────
@router.message(F.text == BTN_TODAY_SCHEDULE)
async def today_schedule(message: Message, session):
    """Show today's schedule."""
    service = BaseService(session)
    user = await service.users.get_by_telegram_id(message.from_user.id)
    if not user:
        await message.answer("ابتدا ثبت نام کنید.", reply_markup=main_menu_keyboard())
        return

    day = get_current_day_of_week()
    schedule = await service.classes.get_by_user_and_day(user.id, day)

    if not schedule:
        await message.answer(SCHEDULE_EMPTY, reply_markup=main_menu_keyboard())
        return

    day_name = DAYS.get(day, "")
    text = f"📅 برنامه روز {day_name}\n{'─' * 20}\n"

    for cls, course in schedule:
        text += SCHEDULE_ITEM.format(
            course=course.name,
            professor=course.professor or "نامشخص",
            room=course.room or "نامشخص",
            start=time_to_string(cls.start_time),
            end=time_to_string(cls.end_time),
        ) + "\n\n"

    text += f"{'─' * 20}\n⏰ یادآوری: {service.users.get_by_telegram_id.__qualname__}"
    await message.answer(text, reply_markup=main_menu_keyboard())


# ── Weekly Schedule ───────────────────────────────────────
@router.message(F.text == BTN_WEEKLY_SCHEDULE)
async def weekly_schedule(message: Message, session):
    """Show weekly schedule."""
    service = BaseService(session)
    user = await service.users.get_by_telegram_id(message.from_user.id)
    if not user:
        await message.answer("ابتدا ثبت نام کنید.", reply_markup=main_menu_keyboard())
        return

    courses = await service.courses.get_user_courses_with_classes(user.id)
    if not courses:
        await message.answer(COURSE_EMPTY, reply_markup=main_menu_keyboard())
        return

    text = "📅 برنامه هفتگی\n{'─' * 20}\n\n"
    for day_num in range(6):  # Saturday to Thursday
        day_name = DAYS.get(day_num, "")
        day_classes = []
        for course in courses:
            for cls in course.classes:
                if cls.day_of_week == day_num:
                    day_classes.append((cls, course))

        if day_classes:
            day_classes.sort(key=lambda x: x[0].start_time)
            text += f"🔹 {day_name}:\n"
            for cls, course in day_classes:
                text += f"   {course.name} | {time_to_string(cls.start_time)}-{time_to_string(cls.end_time)}\n"
            text += "\n"

    await message.answer(text, reply_markup=main_menu_keyboard())


# ── Course List ───────────────────────────────────────────
@router.message(F.text == BTN_MY_COURSES)
async def course_list(message: Message, session):
    """Show user's courses."""
    service = BaseService(session)
    user = await service.users.get_by_telegram_id(message.from_user.id)
    if not user:
        await message.answer("ابتدا ثبت نام کنید.", reply_markup=main_menu_keyboard())
        return

    courses = await service.courses.get_by_user(user.id)
    if not courses:
        await message.answer(COURSE_EMPTY, reply_markup=main_menu_keyboard())
        return

    text = "📚 دروس شما:\n\n"
    for i, course in enumerate(courses, 1):
        text += f"{i}. {course.name}"
        if course.professor:
            text += f" | {course.professor}"
        if course.room:
            text += f" | اتاق {course.room}"
        text += "\n"

    await message.answer(text, reply_markup=main_menu_keyboard())


# ── Add Course ────────────────────────────────────────────
@router.message(F.text == "افزودن درس")
async def add_course_start(message: Message, state: FSMContext):
    """Start add course flow."""
    await state.set_state(CourseState.name)
    await message.answer(ASK_COURSE_NAME, reply_markup=cancel_keyboard())


@router.message(CourseState.name)
async def process_course_name(message: Message, state: FSMContext):
    """Process course name."""
    if message.text == CANCEL:
        await state.clear()
        await message.answer("لغو شد.", reply_markup=main_menu_keyboard())
        return
    await state.update_data(name=message.text)
    await state.set_state(CourseState.professor)
    await message.answer(ASK_PROFESSOR)


@router.message(CourseState.professor)
async def process_professor(message: Message, state: FSMContext):
    """Process professor name."""
    if message.text == CANCEL:
        await state.clear()
        await message.answer("لغو شد.", reply_markup=main_menu_keyboard())
        return
    await state.update_data(professor=message.text)
    await state.set_state(CourseState.room)
    await message.answer(ASK_ROOM)


@router.message(CourseState.room)
async def process_room(message: Message, state: FSMContext, session):
    """Process room and create course."""
    if message.text == CANCEL:
        await state.clear()
        await message.answer("لغو شد.", reply_markup=main_menu_keyboard())
        return

    data = await state.get_data()
    service = BaseService(session)
    user = await service.users.get_by_telegram_id(message.from_user.id)

    course = await service.courses.create({
        "user_id": user.id,
        "name": data["name"],
        "professor": data.get("professor"),
        "room": message.text if message.text != " رد شدن" else None,
    })

    await state.clear()
    await message.answer(
        COURSE_ADDED.format(name=course.name),
        reply_markup=main_menu_keyboard(),
    )


# ── Delete Course ─────────────────────────────────────────
@router.message(F.text == "حذف درس")
async def delete_course_start(message: Message, session):
    """Show courses for deletion."""
    service = BaseService(session)
    user = await service.users.get_by_telegram_id(message.from_user.id)
    if not user:
        await message.answer("ابتدا ثبت نام کنید.", reply_markup=main_menu_keyboard())
        return

    courses = await service.courses.get_by_user(user.id)
    if not courses:
        await message.answer(COURSE_EMPTY, reply_markup=main_menu_keyboard())
        return

    await message.answer(SELECT_COURSE, reply_markup=course_select_keyboard(courses, CB_COURSE_DELETE))


@router.callback_query(F.data.startswith(CB_COURSE_DELETE))
async def delete_course_confirm(callback: CallbackQuery, session):
    """Confirm course deletion."""
    course_id = int(callback.data.split(":")[-1])
    service = BaseService(session)
    course = await service.courses.get(course_id)

    if course:
        await callback.message.edit_text(
            f"آیا از حذف درس «{course.name}» مطمئن هستید؟",
            reply_markup=confirm_keyboard("course_delete", course_id),
        )
    await callback.answer()


@router.callback_query(F.data.startswith("course_delete:confirm"))
async def delete_course_execute(callback: CallbackQuery, session):
    """Execute course deletion."""
    course_id = int(callback.data.split(":")[-1])
    service = BaseService(session)
    course = await service.courses.get(course_id)

    if course:
        name = course.name
        await service.courses.delete(course_id)
        await callback.message.edit_text(COURSE_DELETED.format(name=name))

    await callback.answer()


@router.callback_query(F.data.startswith("course_delete:cancel"))
async def delete_course_cancel(callback: CallbackQuery):
    """Cancel course deletion."""
    await callback.message.edit_text("حذف درس لغو شد.")
    await callback.answer()


# ── Add Class to Course ───────────────────────────────────
@router.callback_query(F.data.startswith(CB_COURSE_SELECT))
async def select_course_for_class(callback: CallbackQuery, state: FSMContext, session):
    """Select course to add class schedule."""
    course_id = int(callback.data.split(":")[-1])
    await state.update_data(course_id=course_id)
    await state.set_state(ClassScheduleState.day)
    await callback.message.edit_text(ASK_DAY)
    await callback.answer()


@router.message(ClassScheduleState.day)
async def process_class_day(message: Message, state: FSMContext):
    """Process day selection."""
    day_map = {
        "شنبه": 0, "یکشنبه": 1, "دوشنبه": 2,
        "سه‌شنبه": 3, "چهارشنبه": 4, "پنجشنبه": 5,
    }
    if message.text not in day_map:
        await message.answer("لطفاً یکی از روزهای هفته را انتخاب کنید:")
        return

    await state.update_data(day=day_map[message.text])
    await state.set_state(ClassScheduleState.start_time)
    await message.answer(ASK_START_TIME, reply_markup=cancel_keyboard())


@router.message(ClassScheduleState.start_time)
async def process_class_start_time(message: Message, state: FSMContext):
    """Process class start time."""
    if message.text == CANCEL:
        await state.clear()
        await message.answer("لغو شد.", reply_markup=main_menu_keyboard())
        return

    if not validate_time(message.text):
        await message.answer("لطفاً ساعت را به فرمت HH:MM وارد کنید (مثال: 08:30):")
        return

    await state.update_data(start_time=message.text)
    await state.set_state(ClassScheduleState.end_time)
    await message.answer(ASK_END_TIME)


@router.message(ClassScheduleState.end_time)
async def process_class_end_time(message: Message, state: FSMContext, session):
    """Process class end time and create schedule."""
    if message.text == CANCEL:
        await state.clear()
        await message.answer("لغو شد.", reply_markup=main_menu_keyboard())
        return

    if not validate_time(message.text):
        await message.answer("لطفاً ساعت را به فرمت HH:MM وارد کنید (مثال: 10:00):")
        return

    data = await state.get_data()
    service = BaseService(session)

    cls = await service.classes.create({
        "course_id": data["course_id"],
        "day_of_week": data["day"],
        "start_time": data["start_time"],
        "end_time": message.text,
    })

    course = await service.courses.get(data["course_id"])
    day_name = DAYS.get(data["day"], "")

    await state.clear()
    await message.answer(
        SCHEDULE_CLASS_ADDED.format(
            course=course.name if course else "",
            day=day_name,
            start=data["start_time"],
            end=message.text,
        ),
        reply_markup=main_menu_keyboard(),
    )


@router.callback_query(F.data == "back_menu")
async def back_to_menu_callback(callback: CallbackQuery):
    """Handle back to menu callback."""
    await callback.message.delete()
    await callback.message.answer(MAIN_MENU := "منوی اصلی", reply_markup=main_menu_keyboard())
    await callback.answer()
