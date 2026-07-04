"""Keyboard builders."""

from aiogram.types import (
    KeyboardButton, ReplyKeyboardMarkup,
    InlineKeyboardButton, InlineKeyboardMarkup,
)

from bot.utils.text import (
    BTN_TODAY_SCHEDULE, BTN_WEEKLY_SCHEDULE, BTN_MY_COURSES,
    BTN_MY_ASSIGNMENTS, BTN_MY_EXAMS, BTN_START_STUDY,
    BTN_STOP_STUDY, BTN_STUDY_REPORT, BTN_MY_NOTES,
    BTN_AI_FEATURES, BTN_SETTINGS, BTN_HELP, CANCEL,
    CB_MENU_TODAY, CB_MENU_WEEKLY, CB_MENU_COURSES,
    CB_MENU_ASSIGNMENTS, CB_MENU_EXAMS, CB_MENU_STUDY,
    CB_MENU_REPORT, CB_MENU_NOTES, CB_MENU_AI,
    CB_MENU_SETTINGS, CB_MENU_HELP,
)


def main_menu_keyboard() -> InlineKeyboardMarkup:
    """Build main menu inline keyboard (glass buttons)."""
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text=f"📋 {BTN_TODAY_SCHEDULE}", callback_data=CB_MENU_TODAY),
            InlineKeyboardButton(text=f"📅 {BTN_WEEKLY_SCHEDULE}", callback_data=CB_MENU_WEEKLY),
        ],
        [
            InlineKeyboardButton(text=f"📚 {BTN_MY_COURSES}", callback_data=CB_MENU_COURSES),
            InlineKeyboardButton(text=f"📝 {BTN_MY_ASSIGNMENTS}", callback_data=CB_MENU_ASSIGNMENTS),
        ],
        [
            InlineKeyboardButton(text=f"🎓 {BTN_MY_EXAMS}", callback_data=CB_MENU_EXAMS),
            InlineKeyboardButton(text=f"⏱️ {BTN_START_STUDY}", callback_data=CB_MENU_STUDY),
        ],
        [
            InlineKeyboardButton(text=f"📊 {BTN_STUDY_REPORT}", callback_data=CB_MENU_REPORT),
            InlineKeyboardButton(text=f"📁 {BTN_MY_NOTES}", callback_data=CB_MENU_NOTES),
        ],
        [
            InlineKeyboardButton(text=f"🤖 {BTN_AI_FEATURES}", callback_data=CB_MENU_AI),
            InlineKeyboardButton(text=f"⚙️ {BTN_SETTINGS}", callback_data=CB_MENU_SETTINGS),
        ],
        [
            InlineKeyboardButton(text=f"❓ {BTN_HELP}", callback_data=CB_MENU_HELP),
        ],
    ])


def cancel_keyboard() -> ReplyKeyboardMarkup:
    """Build cancel reply keyboard."""
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=CANCEL)]],
        resize_keyboard=True,
        one_time_keyboard=True,
    )


def day_select_keyboard() -> ReplyKeyboardMarkup:
    """Build day selection keyboard."""
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="شنبه"), KeyboardButton(text="یکشنبه")],
            [KeyboardButton(text="دوشنبه"), KeyboardButton(text="سه‌شنبه")],
            [KeyboardButton(text="چهارشنبه"), KeyboardButton(text="پنجشنبه")],
        ],
        resize_keyboard=True,
        one_time_keyboard=True,
    )


def study_active_keyboard() -> ReplyKeyboardMarkup:
    """Build keyboard when study session is active."""
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=BTN_STOP_STUDY)],
            [KeyboardButton(text=CANCEL)],
        ],
        resize_keyboard=True,
        one_time_keyboard=False,
    )
