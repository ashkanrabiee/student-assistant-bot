"""Notification handlers."""

from aiogram import Router, F
from aiogram.types import CallbackQuery, Message

from bot.services.base import BaseService
from bot.keyboards.reply import main_menu_keyboard
from bot.utils.text import NOTIFICATIONS_ON, NOTIFICATIONS_OFF, BTN_SETTINGS, SETTINGS

router = Router()


@router.message(F.text == BTN_SETTINGS)
async def settings_menu(message: Message, session):
    """Show settings menu."""
    service = BaseService(session)
    user = await service.users.get_by_telegram_id(message.from_user.id)
    if not user:
        await message.answer("ابتدا ثبت نام کنید.", reply_markup=main_menu_keyboard())
        return

    from bot.utils.text import SETTINGS_PROFILE, SETTINGS_NOTIFICATIONS, PROFILE_INFO
    from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=SETTINGS_PROFILE, callback_data="settings:profile")],
        [InlineKeyboardButton(text=SETTINGS_NOTIFICATIONS, callback_data="settings:notifications")],
    ])

    status = "فعال" if user.notifications_enabled else "غیرفعال"
    await message.answer(
        f"{SETTINGS}\n\nوضعیت یادآوری: {status}",
        reply_markup=keyboard,
    )


@router.callback_query(F.data == "settings:profile")
async def show_profile(callback: CallbackQuery, session):
    """Show user profile."""
    service = BaseService(session)
    user = await service.users.get_by_telegram_id(callback.from_user.id)

    if user:
        from bot.utils.text import PROFILE_INFO
        await callback.message.edit_text(
            PROFILE_INFO.format(
                name=user.full_name or "نامشخص",
                university=user.university or "نامشخص",
                major=user.major or "نامشخص",
                semester=user.semester or "نامشخص",
            )
        )
    await callback.answer()


@router.callback_query(F.data == "settings:notifications")
async def toggle_notifications(callback: CallbackQuery, session):
    """Toggle notifications."""
    service = BaseService(session)
    user = await service.users.get_by_telegram_id(callback.from_user.id)

    if user:
        new_state = not user.notifications_enabled
        await service.users.update(user.id, {"notifications_enabled": new_state})
        text = NOTIFICATIONS_ON if new_state else NOTIFICATIONS_OFF
        await callback.message.edit_text(text)

    await callback.answer()
