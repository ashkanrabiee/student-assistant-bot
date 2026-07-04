"""Bot application entry point."""

import asyncio
import logging
import sys
from pathlib import Path

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from bot.config import get_settings
from bot.database.engine import engine
from bot.database.base import Base
from bot.middlewares.db_session import DBSessionMiddleware
from bot.middlewares.anti_spam import AntiSpamMiddleware
from bot.middlewares.logging_mw import LoggingMiddleware
from bot.filters.is_registered import RegistrationCheckMiddleware
from bot.handlers import (
    start_router,
    schedule_router,
    assignment_router,
    exam_router,
    study_router,
    notes_router,
    ai_router,
    notifications_router,
    admin_router,
)
from bot.scheduler.setup import setup_scheduler

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    stream=sys.stdout,
)
logger = logging.getLogger(__name__)


async def main():
    """Main function to start the bot."""
    settings = get_settings()

    # Create upload directory
    settings.upload_path.mkdir(parents=True, exist_ok=True)

    # Initialize bot
    bot = Bot(
        token=settings.bot_token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )

    # Initialize dispatcher
    dp = Dispatcher()

    # Register middlewares (order matters - last registered = first executed)
    dp.message.middleware(LoggingMiddleware())
    dp.message.middleware(DBSessionMiddleware())
    dp.message.middleware(AntiSpamMiddleware())
    dp.message.middleware(RegistrationCheckMiddleware())

    dp.callback_query.middleware(LoggingMiddleware())
    dp.callback_query.middleware(DBSessionMiddleware())
    dp.callback_query.middleware(AntiSpamMiddleware())

    # Register routers
    dp.include_routers(
        start_router,
        schedule_router,
        assignment_router,
        exam_router,
        study_router,
        notes_router,
        ai_router,
        notifications_router,
        admin_router,
    )

    # Create database tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    logger.info("Database tables created")

    # Setup scheduler
    scheduler = setup_scheduler(bot)

    # Start polling
    logger.info("Bot starting...")
    try:
        await dp.start_polling(bot)
    finally:
        scheduler.shutdown()
        await bot.session.close()
        await engine.dispose()


if __name__ == "__main__":
    asyncio.run(main())
