"""Admin filter."""

from typing import Any, Awaitable, Callable

from aiogram import BaseMiddleware
from aiogram.types import Message

from bot.config import get_settings


class AdminFilter(BaseMiddleware):
    """Filter to check if user is an admin."""

    async def __call__(
        self,
        handler: Callable[[Message, dict[str, Any]], Awaitable[Any]],
        event: Message,
        data: dict[str, Any],
    ) -> Any:
        settings = get_settings()
        if event.from_user and event.from_user.id in settings.admin_ids:
            data["is_admin"] = True
            return await handler(event, data)
        return None
