"""APScheduler setup."""

import logging
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
from apscheduler.triggers.interval import IntervalTrigger

from bot.scheduler.jobs import (
    check_class_reminders,
    check_exam_reminders,
    check_assignment_reminders,
    send_daily_summary,
)
from bot.config import get_settings

logger = logging.getLogger(__name__)


def setup_scheduler(bot) -> AsyncIOScheduler:
    """Configure and start the scheduler."""
    settings = get_settings()
    scheduler = AsyncIOScheduler()

    # Check class reminders every 5 minutes
    scheduler.add_job(
        check_class_reminders,
        IntervalTrigger(minutes=5),
        args=[bot],
        id="class_reminders",
        name="Check class reminders",
    )

    # Check exam reminders every 30 minutes
    scheduler.add_job(
        check_exam_reminders,
        IntervalTrigger(minutes=30),
        args=[bot],
        id="exam_reminders",
        name="Check exam reminders",
    )

    # Check assignment reminders every hour
    scheduler.add_job(
        check_assignment_reminders,
        IntervalTrigger(hours=1),
        args=[bot],
        id="assignment_reminders",
        name="Check assignment reminders",
    )

    # Daily summary at configured time (Tehran time)
    scheduler.add_job(
        send_daily_summary,
        CronTrigger(hour=settings.daily_summary_hour, minute=settings.daily_summary_minute),
        args=[bot],
        id="daily_summary",
        name="Daily schedule summary",
    )

    scheduler.start()
    logger.info("Scheduler started with %d jobs", len(scheduler.get_jobs()))
    return scheduler
