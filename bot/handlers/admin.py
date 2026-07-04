"""Admin panel handlers."""

from aiogram import Router, F
from aiogram.types import CallbackQuery, Message
from aiogram.filters import Command

from bot.services.base import BaseService
from bot.keyboards.reply import main_menu_keyboard
from bot.config import get_settings
from bot.utils.text import (
    ADMIN_PANEL, ADMIN_STATS, ADMIN_BROADCAST, ADMIN_USER_LIST,
    ADMIN_TOTAL_USERS, ADMIN_BROADCAST_PROMPT, ADMIN_BROADCAST_SENT,
    ADMIN_UNAUTHORIZED,
)

router = Router()


def is_admin(user_id: int) -> bool:
    settings = get_settings()
    return user_id in settings.admin_ids


@router.message(Command("admin"))
async def admin_panel(message: Message):
    """Show admin panel."""
    if not is_admin(message.from_user.id):
        await message.answer(ADMIN_UNAUTHORIZED)
        return

    from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=ADMIN_STATS, callback_data="admin:stats")],
        [InlineKeyboardButton(text=ADMIN_BROADCAST, callback_data="admin:broadcast")],
        [InlineKeyboardButton(text=ADMIN_USER_LIST, callback_data="admin:users")],
    ])
    await message.answer(ADMIN_PANEL, reply_markup=keyboard)


@router.callback_query(F.data == "admin:stats")
async def admin_stats(callback: CallbackQuery, session):
    """Show bot statistics."""
    if not is_admin(callback.from_user.id):
        await callback.answer(ADMIN_UNAUTHORIZED, show_alert=True)
        return

    service = BaseService(session)
    user_count = await service.users.count_users()
    await callback.message.edit_text(ADMIN_TOTAL_USERS.format(count=user_count))
    await callback.answer()


@router.callback_query(F.data == "admin:broadcast")
async def admin_broadcast(callback: CallbackQuery):
    """Start broadcast flow."""
    if not is_admin(callback.from_user.id):
        await callback.answer(ADMIN_UNAUTHORIZED, show_alert=True)
        return

    await callback.message.edit_text(ADMIN_BROADCAST_PROMPT)
    await callback.answer()


@router.callback_query(F.data == "admin:users")
async def admin_users(callback: CallbackQuery, session):
    """Show user list."""
    if not is_admin(callback.from_user.id):
        await callback.answer(ADMIN_UNAUTHORIZED, show_alert=True)
        return

    service = BaseService(session)
    users = await service.users.get_multi(limit=50)

    text = "لیست کاربران:\n\n"
    for user in users:
        text += f"• {user.full_name or 'نامشخص'} (@{user.telegram_id})\n"

    await callback.message.edit_text(text)
    await callback.answer()
