"""Scheduled job definitions."""

import logging
from datetime import datetime, timedelta

from bot.database.engine import AsyncSessionLocal
from bot.services.base import BaseService
from bot.utils.helpers import now_tehran, get_current_day_of_week, time_to_string
from bot.utils.text import (
    REMINDER_CLASS, REMINDER_ASSIGNMENT, REMINDER_EXAM,
    DAILY_SUMMARY, DAILY_SUMMARY_EMPTY, DAYS,
)

logger = logging.getLogger(__name__)


async def check_class_reminders(bot):
    """Check for upcoming classes and send reminders."""
    try:
        async with AsyncSessionLocal() as session:
            service = BaseService(session)
            current_time = now_tehran().time()
            current_day = get_current_day_of_week()

            # Get all users with notifications enabled
            users = await service.users.get_multi(limit=1000)

            for user in users:
                if not user.notifications_enabled:
                    continue

                upcoming = await service.classes.get_upcoming_for_user(
                    user.id, current_time, current_day
                )

                for cls, course in upcoming:
                    if cls.reminder_minutes > 0:
                        # Calculate if it's time to remind
                        reminder_time = (
                            datetime.combine(datetime.today(), cls.start_time)
                            - timedelta(minutes=cls.reminder_minutes)
                        ).time()

                        if current_time >= reminder_time:
                            try:
                                await bot.send_message(
                                    user.telegram_id,
                                    REMINDER_CLASS.format(
                                        course=course.name,
                                        minutes=cls.reminder_minutes,
                                        room=course.room or "نامشخص",
                                    ),
                                )
                            except Exception as e:
                                logger.error("Failed to send class reminder: %s", e)
    except Exception as e:
        logger.error("Error in check_class_reminders: %s", e)


async def check_exam_reminders(bot):
    """Check for upcoming exams and send reminders."""
    try:
        async with AsyncSessionLocal() as session:
            service = BaseService(session)
            exams = await service.exams.get_needing_reminder(days_before=1)

            for exam, course in exams:
                # Find user for this exam
                user = await service.users.get(exam.course_id)  # This needs fixing
                if not user:
                    continue

                try:
                    from bot.utils.text import format_date_persian
                    await bot.send_message(
                        user.telegram_id,
                        REMINDER_EXAM.format(
                            title=exam.title,
                            course=course.name,
                            location=exam.location or "نامشخص",
                        ),
                    )
                    await service.exams.update(exam.id, {"reminder_sent": True})
                except Exception as e:
                    logger.error("Failed to send exam reminder: %s", e)
    except Exception as e:
        logger.error("Error in check_exam_reminders: %s", e)


async def check_assignment_reminders(bot):
    """Check for upcoming assignment deadlines and send reminders."""
    try:
        async with AsyncSessionLocal() as session:
            service = BaseService(session)
            assignments = await service.assignments.get_needing_reminder(hours_before=24)

            for assignment, course in assignments:
                # Find user for this assignment
                user = await service.users.get(assignment.course_id)  # This needs fixing
                if not user:
                    continue

                try:
                    hours_left = int((assignment.deadline - datetime.now()).total_seconds() / 3600)
                    await bot.send_message(
                        user.telegram_id,
                        REMINDER_ASSIGNMENT.format(
                            title=assignment.title,
                            course=course.name,
                            hours=hours_left,
                        ),
                    )
                    await service.assignments.update(assignment.id, {"reminder_sent": True})
                except Exception as e:
                    logger.error("Failed to send assignment reminder: %s", e)
    except Exception as e:
        logger.error("Error in check_assignment_reminders: %s", e)


async def send_daily_summary(bot):
    """Send daily schedule summary to all users."""
    try:
        async with AsyncSessionLocal() as session:
            service = BaseService(session)
            users = await service.users.get_multi(limit=1000)
            current_day = get_current_day_of_week()

            for user in users:
                if not user.notifications_enabled:
                    continue

                schedule = await service.classes.get_by_user_and_day(user.id, current_day)

                if not schedule:
                    text = DAILY_SUMMARY_EMPTY
                else:
                    items = []
                    for cls, course in schedule:
                        items.append(
                            f"🔸 {course.name} | {time_to_string(cls.start_time)}-{time_to_string(cls.end_time)}"
                        )
                    text = DAILY_SUMMARY.format(schedule="\n".join(items))

                try:
                    await bot.send_message(user.telegram_id, text)
                except Exception as e:
                    logger.error("Failed to send daily summary: %s", e)
    except Exception as e:
        logger.error("Error in send_daily_summary: %s", e)
