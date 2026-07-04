"""Anti-spam rate limiting middleware."""

import time
from typing import Any, Awaitable, Callable

from aiogram import BaseMiddleware
from aiogram.types import Message, CallbackQuery

from bot.config import get_settings


class AntiSpamMiddleware(BaseMiddleware):
    """Redis-based rate limiting middleware."""

    def __init__(self):
        self.user_timestamps: dict[int, list[float]] = {}

    async def __call__(
        self,
        handler: Callable[[Message | CallbackQuery, dict[str, Any]], Awaitable[Any]],
        event: Message | CallbackQuery,
        data: dict[str, Any],
    ) -> Any:
        settings = get_settings()
        user_id = event.from_user.id if event.from_user else None
        if not user_id:
            return await handler(event, data)

        now = time.time()
        if user_id not in self.user_timestamps:
            self.user_timestamps[user_id] = []

        # Clean old timestamps
        self.user_timestamps[user_id] = [
            ts for ts in self.user_timestamps[user_id]
            if now - ts < settings.rate_limit_period
        ]

        if len(self.user_timestamps[user_id]) >= settings.rate_limit_messages:
            if isinstance(event, Message):
                await event.answer("لطفاً کمی صبر کنید. درخواست‌های زیادی ارسال کرده‌اید.")
            return None

        self.user_timestamps[user_id].append(now)
        return await handler(event, data)
