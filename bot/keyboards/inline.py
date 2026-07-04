"""Inline keyboard builders."""

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from bot.utils.text import (
    CB_COURSE_SELECT, CB_COURSE_DELETE, CB_CLASS_DELETE,
    CB_ASSIGNMENT_COMPLETE, CB_ASSIGNMENT_DELETE, CB_EXAM_DELETE,
    CB_PDF_COURSE, CB_PDF_DELETE, CB_STUDY_COURSE, CB_AI_COURSE,
    CB_QUIZ_ANSWER, CB_FLASHCARD_SHOW, CB_BACK_MENU,
    YES, NO, CANCEL, DELETE, EDIT, DONE,
)


def course_select_keyboard(courses: list, prefix: str = CB_COURSE_SELECT) -> InlineKeyboardMarkup:
    """Build inline keyboard for course selection."""
    buttons = []
    for course in courses:
        buttons.append([
            InlineKeyboardButton(
                text=course.name,
                callback_data=f"{prefix}{course.id}",
            )
        ])
    buttons.append([InlineKeyboardButton(text=CANCEL, callback_data=CB_BACK_MENU)])
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def confirm_keyboard(action: str, item_id: int) -> InlineKeyboardMarkup:
    """Build yes/no confirmation keyboard."""
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text=YES, callback_data=f"{action}:confirm:{item_id}"),
            InlineKeyboardButton(text=NO, callback_data=f"{action}:cancel:{item_id}"),
        ]
    ])


def assignment_keyboard(assignment_id: int) -> InlineKeyboardMarkup:
    """Build keyboard for assignment actions."""
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text=DONE, callback_data=f"{CB_ASSIGNMENT_COMPLETE}{assignment_id}"),
            InlineKeyboardButton(text=DELETE, callback_data=f"{CB_ASSIGNMENT_DELETE}{assignment_id}"),
        ]
    ])


def exam_keyboard(exam_id: int) -> InlineKeyboardMarkup:
    """Build keyboard for exam actions."""
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text=DELETE, callback_data=f"{CB_EXAM_DELETE}{exam_id}"),
        ]
    ])


def pdf_keyboard(pdf_id: int) -> InlineKeyboardMarkup:
    """Build keyboard for PDF actions."""
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text=DELETE, callback_data=f"{CB_PDF_DELETE}{pdf_id}"),
        ]
    ])


def pdf_course_select_keyboard(courses: list) -> InlineKeyboardMarkup:
    """Build keyboard for PDF course assignment."""
    buttons = []
    for course in courses:
        buttons.append([
            InlineKeyboardButton(
                text=course.name,
                callback_data=f"{CB_PDF_COURSE}{course.id}",
            )
        ])
    buttons.append([InlineKeyboardButton(text="بدون درس", callback_data=f"{CB_PDF_COURSE}none")])
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def study_course_keyboard(courses: list) -> InlineKeyboardMarkup:
    """Build keyboard for study session course selection."""
    buttons = []
    for course in courses:
        buttons.append([
            InlineKeyboardButton(
                text=course.name,
                callback_data=f"{CB_STUDY_COURSE}{course.id}",
            )
        ])
    buttons.append([InlineKeyboardButton(text="عمومی", callback_data=f"{CB_STUDY_COURSE}none")])
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def ai_course_keyboard(courses: list, action: str) -> InlineKeyboardMarkup:
    """Build keyboard for AI feature course selection."""
    buttons = []
    for course in courses:
        buttons.append([
            InlineKeyboardButton(
                text=course.name,
                callback_data=f"{CB_AI_COURSE}{action}:{course.id}",
            )
        ])
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def quiz_answer_keyboard(question_index: int, options: list[str]) -> InlineKeyboardMarkup:
    """Build keyboard for quiz answers."""
    buttons = []
    for i, option in enumerate(options):
        buttons.append([
            InlineKeyboardButton(
                text=f"{i + 1}. {option}",
                callback_data=f"{CB_QUIZ_ANSWER}{question_index}:{i}",
            )
        ])
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def flashcard_keyboard(card_id: int, show_answer: bool = False) -> InlineKeyboardMarkup:
    """Build keyboard for flashcard review."""
    buttons = []
    if show_answer:
        buttons.append([
            InlineKeyboardButton(text="easeasy", callback_data=f"{CB_FLASHCARD_SHOW}{card_id}:easy"),
            InlineKeyboardButton(text="good", callback_data=f"{CB_FLASHCARD_SHOW}{card_id}:good"),
            InlineKeyboardButton(text="hard", callback_data=f"{CB_FLASHCARD_SHOW}{card_id}:hard"),
        ])
    else:
        buttons.append([
            InlineKeyboardButton(text="نمایش پاسخ", callback_data=f"{CB_FLASHCARD_SHOW}{card_id}:reveal"),
        ])
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def back_to_menu_keyboard() -> InlineKeyboardMarkup:
    """Build back to menu keyboard."""
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="بازگشت به منو", callback_data=CB_BACK_MENU)]
    ])
