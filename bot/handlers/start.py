"""Start, registration, and menu handlers."""

from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext

from bot.states.schedule_states import RegistrationState
from bot.keyboards.reply import main_menu_keyboard, cancel_keyboard
from bot.services.base import BaseService
from bot.utils.text import (
    WELCOME, WELCOME_BACK, REGISTRATION_START, ASK_NAME,
    ASK_UNIVERSITY, ASK_MAJOR, ASK_SEMESTER, REGISTRATION_COMPLETE,
    MAIN_MENU, HELP_TEXT,
    SCHEDULE_EMPTY, SCHEDULE_ITEM, DAYS,
    COURSE_EMPTY, COURSE_LIST,
    ASSIGNMENT_EMPTY,
    EXAM_EMPTY,
    STUDY_NO_ACTIVE, STUDY_STARTED,
    PDF_EMPTY,
    AI_NOT_AVAILABLE, AI_MENU,
    SETTINGS,
    CB_MENU_TODAY, CB_MENU_WEEKLY, CB_MENU_COURSES,
    CB_MENU_ASSIGNMENTS, CB_MENU_EXAMS, CB_MENU_STUDY,
    CB_MENU_REPORT, CB_MENU_NOTES, CB_MENU_AI,
    CB_MENU_SETTINGS, CB_MENU_HELP, CB_BACK_MENU,
)
from bot.utils.helpers import get_current_day_of_week, time_to_string
from bot.utils.text import countdown_text, format_date_persian

router = Router()


# ── /start & Registration ─────────────────────────────────
@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext, session):
    service = BaseService(session)
    user = await service.users.get_by_telegram_id(message.from_user.id)
    if user and user.is_active:
        await message.answer(WELCOME_BACK.format(name=user.full_name or "دانشجو"), reply_markup=main_menu_keyboard())
        return
    await state.set_state(RegistrationState.name)
    await message.answer(WELCOME.format(name=message.from_user.first_name or "دانشجو"), reply_markup=cancel_keyboard())
    await message.answer(REGISTRATION_START)
    await message.answer(ASK_NAME)


@router.message(RegistrationState.name)
async def process_name(message: Message, state: FSMContext):
    if message.text == "لغو":
        await state.clear()
        await message.answer("ثبت نام لغو شد.", reply_markup=main_menu_keyboard())
        return
    await state.update_data(full_name=message.text)
    await state.set_state(RegistrationState.university)
    await message.answer(ASK_UNIVERSITY)


@router.message(RegistrationState.university)
async def process_university(message: Message, state: FSMContext):
    if message.text == "لغو":
        await state.clear()
        await message.answer("ثبت نام لغو شد.", reply_markup=main_menu_keyboard())
        return
    await state.update_data(university=message.text)
    await state.set_state(RegistrationState.major)
    await message.answer(ASK_MAJOR)


@router.message(RegistrationState.major)
async def process_major(message: Message, state: FSMContext):
    if message.text == "لغو":
        await state.clear()
        await message.answer("ثبت نام لغو شد.", reply_markup=main_menu_keyboard())
        return
    await state.update_data(major=message.text)
    await state.set_state(RegistrationState.semester)
    await message.answer(ASK_SEMESTER)


@router.message(RegistrationState.semester)
async def process_semester(message: Message, state: FSMContext, session):
    if message.text == "لغو":
        await state.clear()
        await message.answer("ثبت نام لغو شد.", reply_markup=main_menu_keyboard())
        return
    try:
        semester = int(message.text)
        if not (1 <= semester <= 16):
            raise ValueError
    except ValueError:
        await message.answer("لطفاً عددی بین ۱ تا ۱۶ وارد کنید:")
        return
    data = await state.get_data()
    service = BaseService(session)
    from bot.config import get_settings
    settings = get_settings()
    await service.users.create({
        "telegram_id": message.from_user.id,
        "full_name": data["full_name"],
        "university": data["university"],
        "major": data["major"],
        "semester": semester,
        "is_admin": message.from_user.id in settings.admin_ids,
    })
    await state.clear()
    await message.answer(REGISTRATION_COMPLETE, reply_markup=main_menu_keyboard())


@router.message(F.text == "راهنما")
async def cmd_help(message: Message):
    await message.answer(HELP_TEXT)


@router.message(F.text == "بازگشت به منو")
async def back_to_menu(message: Message):
    await message.answer(MAIN_MENU, reply_markup=main_menu_keyboard())


# ── Inline Menu Callbacks ─────────────────────────────────
async def _get_user(session, telegram_id):
    service = BaseService(session)
    user = await service.users.get_by_telegram_id(telegram_id)
    return service, user


@router.callback_query(F.data == CB_MENU_HELP)
async def menu_help(callback: CallbackQuery, session):
    await callback.answer()
    await callback.message.answer(HELP_TEXT)


@router.callback_query(F.data == CB_BACK_MENU)
async def back_menu(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer(MAIN_MENU, reply_markup=main_menu_keyboard())


@router.callback_query(F.data == CB_MENU_SETTINGS)
async def menu_settings(callback: CallbackQuery, session):
    await callback.answer()
    from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
    from bot.utils.text import SETTINGS_PROFILE, SETTINGS_NOTIFICATIONS
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=SETTINGS_PROFILE, callback_data="settings:profile")],
        [InlineKeyboardButton(text=SETTINGS_NOTIFICATIONS, callback_data="settings:notifications")],
    ])
    service, user = await _get_user(session, callback.from_user.id)
    if not user:
        await callback.message.answer("ابتدا ثبت نام کنید.", reply_markup=main_menu_keyboard())
        return
    from bot.utils.text import NOTIFICATIONS_ON, NOTIFICATIONS_OFF
    status = "فعال" if user.notifications_enabled else "غیرفعال"
    await callback.message.answer(f"{SETTINGS}\n\nوضعیت یادآوری: {status}", reply_markup=kb)


@router.callback_query(F.data == CB_MENU_TODAY)
async def menu_today(callback: CallbackQuery, session):
    await callback.answer()
    service, user = await _get_user(session, callback.from_user.id)
    if not user:
        await callback.message.answer("ابتدا ثبت نام کنید.", reply_markup=main_menu_keyboard())
        return
    day = get_current_day_of_week()
    schedule = await service.classes.get_by_user_and_day(user.id, day)
    if not schedule:
        await callback.message.answer(SCHEDULE_EMPTY, reply_markup=main_menu_keyboard())
        return
    day_name = DAYS.get(day, "")
    text = f"📅 برنامه روز {day_name}\n{'─' * 20}\n"
    for cls, course in schedule:
        text += SCHEDULE_ITEM.format(
            course=course.name, professor=course.professor or "نامشخص",
            room=course.room or "نامشخص",
            start=time_to_string(cls.start_time), end=time_to_string(cls.end_time),
        ) + "\n\n"
    await callback.message.answer(text, reply_markup=main_menu_keyboard())


@router.callback_query(F.data == CB_MENU_WEEKLY)
async def menu_weekly(callback: CallbackQuery, session):
    await callback.answer()
    service, user = await _get_user(session, callback.from_user.id)
    if not user:
        await callback.message.answer("ابتدا ثبت نام کنید.", reply_markup=main_menu_keyboard())
        return
    schedule = await service.classes.get_weekly_by_user(user.id)
    if not schedule:
        await callback.message.answer(SCHEDULE_EMPTY, reply_markup=main_menu_keyboard())
        return
    text = "📅 برنامه هفتگی\n{'─' * 20}\n"
    current_day = None
    for cls, course in schedule:
        day_name = DAYS.get(cls.day_of_week, "")
        if cls.day_of_week != current_day:
            current_day = cls.day_of_week
            text += f"\n📌 {day_name}\n"
        text += SCHEDULE_ITEM.format(
            course=course.name, professor=course.professor or "نامشخص",
            room=course.room or "نامشخص",
            start=time_to_string(cls.start_time), end=time_to_string(cls.end_time),
        ) + "\n"
    await callback.message.answer(text, reply_markup=main_menu_keyboard())


@router.callback_query(F.data == CB_MENU_COURSES)
async def menu_courses(callback: CallbackQuery, session):
    await callback.answer()
    service, user = await _get_user(session, callback.from_user.id)
    if not user:
        await callback.message.answer("ابتدا ثبت نام کنید.", reply_markup=main_menu_keyboard())
        return
    courses = await service.courses.get_by_user(user.id)
    if not courses:
        await callback.message.answer(COURSE_EMPTY, reply_markup=main_menu_keyboard())
        return
    text = "📚 دروس شما:\n\n"
    for course in courses:
        text += f"🔸 {course.name}\n   👨‍🏫 {course.professor or 'نامشخص'} | 🏫 {course.room or 'نامشخص'}\n\n"
    await callback.message.answer(text, reply_markup=main_menu_keyboard())


@router.callback_query(F.data == CB_MENU_ASSIGNMENTS)
async def menu_assignments(callback: CallbackQuery, session):
    await callback.answer()
    service, user = await _get_user(session, callback.from_user.id)
    if not user:
        await callback.message.answer("ابتدا ثبت نام کنید.", reply_markup=main_menu_keyboard())
        return
    assignments = await service.assignments.get_pending_by_user(user.id)
    if not assignments:
        await callback.message.answer(ASSIGNMENT_EMPTY, reply_markup=main_menu_keyboard())
        return
    text = "📝 تکالیف شما:\n\n"
    for assignment, course in assignments:
        deadline_str = assignment.deadline.strftime("%Y/%m/%d %H:%M") if assignment.deadline else "نامشخص"
        text += f"🔸 {assignment.title}\n   📚 {course.name}\n   ⏰ مهلت: {deadline_str}\n   {'✅' if assignment.is_completed else '❌'}\n\n"
    await callback.message.answer(text, reply_markup=main_menu_keyboard())


@router.callback_query(F.data == CB_MENU_EXAMS)
async def menu_exams(callback: CallbackQuery, session):
    await callback.answer()
    service, user = await _get_user(session, callback.from_user.id)
    if not user:
        await callback.message.answer("ابتدا ثبت نام کنید.", reply_markup=main_menu_keyboard())
        return
    exams = await service.exams.get_upcoming_by_user(user.id)
    if not exams:
        await callback.message.answer(EXAM_EMPTY, reply_markup=main_menu_keyboard())
        return
    text = "🎓 امتحانات پیش رو:\n\n"
    for exam, course in exams:
        text += f"🔸 {exam.title}\n   📚 {course.name}\n   📅 {format_date_persian(exam.exam_date)}\n   ⏰ {countdown_text(exam.exam_date)}\n\n"
    await callback.message.answer(text, reply_markup=main_menu_keyboard())


@router.callback_query(F.data == CB_MENU_STUDY)
async def menu_study(callback: CallbackQuery, session):
    await callback.answer()
    service, user = await _get_user(session, callback.from_user.id)
    if not user:
        await callback.message.answer("ابتدا ثبت نام کنید.", reply_markup=main_menu_keyboard())
        return
    active = await service.study.get_active_session(user.id)
    if active:
        await callback.message.answer("مطالعه فعال در حال انجام است.", reply_markup=main_menu_keyboard())
        return
    courses = await service.courses.get_by_user(user.id)
    if not courses:
        await callback.message.answer("ابتدا درس اضافه کنید.", reply_markup=main_menu_keyboard())
        return
    from bot.keyboards.inline import study_course_keyboard
    await callback.message.answer("درس مورد نظر را انتخاب کنید:", reply_markup=study_course_keyboard(courses))


@router.callback_query(F.data == CB_MENU_REPORT)
async def menu_report(callback: CallbackQuery, session):
    await callback.answer()
    service, user = await _get_user(session, callback.from_user.id)
    if not user:
        await callback.message.answer("ابتدا ثبت نام کنید.", reply_markup=main_menu_keyboard())
        return
    report = await service.study.get_daily_report(user.id)
    if not report:
        await callback.message.answer("امروز مطالعه‌ای ثبت نشده.", reply_markup=main_menu_keyboard())
        return
    await callback.message.answer(f"📊 گزارش روزانه\nمدت کل: {report} دقیقه", reply_markup=main_menu_keyboard())


@router.callback_query(F.data == CB_MENU_NOTES)
async def menu_notes(callback: CallbackQuery, session):
    await callback.answer()
    service, user = await _get_user(session, callback.from_user.id)
    if not user:
        await callback.message.answer("ابتدا ثبت نام کنید.", reply_markup=main_menu_keyboard())
        return
    pdfs = await service.pdfs.get_by_user(user.id)
    if not pdfs:
        await callback.message.answer(PDF_EMPTY, reply_markup=main_menu_keyboard())
        return
    text = "📁 جزوات شما:\n\n"
    for pdf in pdfs:
        text += f"📄 {pdf.file_name}\n"
    await callback.message.answer(text, reply_markup=main_menu_keyboard())


@router.callback_query(F.data == CB_MENU_AI)
async def menu_ai(callback: CallbackQuery, session):
    await callback.answer()
    from bot.config import get_settings
    settings = get_settings()
    if not settings.ai_api_key:
        await callback.message.answer(AI_NOT_AVAILABLE, reply_markup=main_menu_keyboard())
        return
    from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
    from bot.utils.text import AI_SUMMARIZE, AI_FLASHCARD, AI_QUIZ, AI_ASK, AI_CHAT
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=f"💬 {AI_CHAT}", callback_data="ai_action:chat")],
        [InlineKeyboardButton(text=f"📋 {AI_SUMMARIZE}", callback_data="ai_action:summarize")],
        [InlineKeyboardButton(text=f"🃏 {AI_FLASHCARD}", callback_data="ai_action:flashcard")],
        [InlineKeyboardButton(text=f"📝 {AI_QUIZ}", callback_data="ai_action:quiz")],
        [InlineKeyboardButton(text=f"❓ {AI_ASK}", callback_data="ai_action:ask")],
    ])
    await callback.message.answer(AI_MENU, reply_markup=kb)
