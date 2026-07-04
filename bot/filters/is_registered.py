"""Registration check filter."""

from typing import Any, Awaitable, Callable

from aiogram import BaseMiddleware
from aiogram.types import Message, CallbackQuery

from bot.database.engine import AsyncSessionLocal
from bot.repositories.user_repo import UserRepository


class RegistrationCheckMiddleware(BaseMiddleware):
    """Middleware to check if user is registered."""

    async def __call__(
        self,
        handler: Callable[[Message | CallbackQuery, dict[str, Any]], Awaitable[Any]],
        event: Message | CallbackQuery,
        data: dict[str, Any],
    ) -> Any:
        # Skip check for /start command
        if isinstance(event, Message) and event.text and event.text.startswith("/start"):
            return await handler(event, data)

        # Skip check during registration flow (FSM state is set)
        if isinstance(event, Message) and "state" in data:
            from bot.states.schedule_states import RegistrationState
            state = data["state"]
            current_state = await state.get_state()
            if current_state and current_state.startswith("RegistrationState"):
                return await handler(event, data)

        if not event.from_user:
            return None

        async with AsyncSessionLocal() as session:
            repo = UserRepository(session)
            user = await repo.get_by_telegram_id(event.from_user.id)

        if user and user.is_active:
            data["db_user"] = user
            return await handler(event, data)

        return None
