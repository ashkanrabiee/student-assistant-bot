"""Study tracker handlers."""

from datetime import datetime

from aiogram import Router, F
from aiogram.types import Message, CallbackQuery

from bot.services.base import BaseService
from bot.keyboards.reply import main_menu_keyboard, study_active_keyboard, cancel_keyboard
from bot.keyboards.inline import study_course_keyboard
from bot.utils.text import (
    BTN_START_STUDY, BTN_STOP_STUDY, BTN_STUDY_REPORT,
    STUDY_STARTED, STUDY_STOPPED, STUDY_NO_ACTIVE,
    STUDY_REPORT_DAILY, STUDY_REPORT_WEEKLY, STUDY_NOTHING,
    CANCEL, CB_STUDY_COURSE,
)
from bot.utils.helpers import now_tehran, format_duration

router = Router()


@router.message(F.text == BTN_START_STUDY)
async def start_study(message: Message, session):
    """Start a study session."""
    service = BaseService(session)
    user = await service.users.get_by_telegram_id(message.from_user.id)
    if not user:
        await message.answer("ابتدا ثبت نام کنید.", reply_markup=main_menu_keyboard())
        return

    # Check if already studying
    active = await service.study_sessions.get_active(user.id)
    if active:
        await message.answer("در حال حاضر یک جلسه مطالعه فعال دارید. ابتدا آن را پایان دهید.")
        return

    courses = await service.courses.get_by_user(user.id)
    if courses:
        await message.answer("برای کدام درس مطالعه می‌کنید؟", reply_markup=study_course_keyboard(courses))
    else:
        # Start without course
        session_obj = await service.study_sessions.create({
            "user_id": user.id,
            "course_id": None,
            "started_at": now_tehran(),
        })
        await message.answer(
            STUDY_STARTED.format(course="عمومی", time=now_tehran().strftime("%H:%M")),
            reply_markup=study_active_keyboard(),
        )


@router.callback_query(F.data.startswith(CB_STUDY_COURSE))
async def select_study_course(callback: CallbackQuery, session):
    """Handle course selection for study session."""
    course_id_str = callback.data.split(":")[-1]
    course_id = None if course_id_str == "none" else int(course_id_str)

    service = BaseService(session)
    user = await service.users.get_by_telegram_id(callback.from_user.id)

    course_name = "عمومی"
    if course_id:
        course = await service.courses.get(course_id)
        course_name = course.name if course else "نامشخص"

    await service.study_sessions.create({
        "user_id": user.id,
        "course_id": course_id,
        "started_at": now_tehran(),
    })

    await callback.message.edit_text(
        STUDY_STARTED.format(course=course_name, time=now_tehran().strftime("%H:%M"))
    )
    await callback.message.answer("مطالعه شروع شد.", reply_markup=study_active_keyboard())
    await callback.answer()


@router.message(F.text == BTN_STOP_STUDY)
async def stop_study(message: Message, session):
    """Stop the active study session."""
    service = BaseService(session)
    user = await service.users.get_by_telegram_id(message.from_user.id)
    if not user:
        await message.answer("ابتدا ثبت نام کنید.", reply_markup=main_menu_keyboard())
        return

    active = await service.study_sessions.get_active(user.id)
    if not active:
        await message.answer(STUDY_NO_ACTIVE, reply_markup=main_menu_keyboard())
        return

    ended_at = now_tehran()
    duration = int((ended_at - active.started_at).total_seconds() / 60)

    await service.study_sessions.update(active.id, {
        "ended_at": ended_at,
        "duration_minutes": duration,
    })

    await message.answer(
        STUDY_STOPPED.format(duration=format_duration(duration)),
        reply_markup=main_menu_keyboard(),
    )


@router.message(F.text == BTN_STUDY_REPORT)
async def study_report(message: Message, session):
    """Show daily study report."""
    service = BaseService(session)
    user = await service.users.get_by_telegram_id(message.from_user.id)
    if not user:
        await message.answer("ابتدا ثبت نام کنید.", reply_markup=main_menu_keyboard())
        return

    today = now_tehran().date()
    total = await service.study_sessions.get_daily_total(user.id, today)

    if total == 0:
        await message.answer(STUDY_NOTHING, reply_markup=main_menu_keyboard())
        return

    text = STUDY_REPORT_DAILY.format(
        date=today.strftime("%Y/%m/%d"),
        total=format_duration(total),
    )

    # Weekly summary
    from datetime import timedelta
    week_start = today - timedelta(days=today.weekday())
    weekly_sessions = await service.study_sessions.get_weekly_totals(user.id, week_start)
    weekly_total = sum(s.duration_minutes or 0 for s in weekly_sessions)

    text += f"\n\n📊 گزارش هفتگی:\nمدت کل: {format_duration(weekly_total)}"

    await message.answer(text, reply_markup=main_menu_keyboard())
