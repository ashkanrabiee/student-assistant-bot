"""AI features handlers with DeepSeek integration."""

import json
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from bot.services.base import BaseService
from bot.keyboards.reply import main_menu_keyboard
from bot.keyboards.inline import course_select_keyboard, flashcard_keyboard, back_to_menu_keyboard
from bot.utils.text import (
    BTN_AI_FEATURES, AI_MENU, AI_NOT_AVAILABLE, AI_SUMMARIZE, AI_FLASHCARD,
    AI_QUIZ, AI_ASK, AI_CHAT, AI_CHAT_PROMPT, AI_SUMMARIZING, AI_SUMMARY_READY,
    AI_FLASHCARD_CREATED, AI_QUIZ_CREATED, AI_QUIZ_QUESTION, AI_QUIZ_RESULT,
    AI_ASK_PROMPT, AI_ASK_ANSWER, SELECT_COURSE, CB_AI_COURSE, CB_QUIZ_ANSWER,
    CB_FLASHCARD_SHOW, MAIN_MENU, CANCEL,
)
from bot.config import get_settings

router = Router()


class AIAskState(StatesGroup):
    waiting_question = State()


class AIChatState(StatesGroup):
    chatting = State()


def _get_ai_client():
    settings = get_settings()
    if not settings.ai_api_key:
        return None
    from openai import AsyncOpenAI
    return AsyncOpenAI(
        api_key=settings.ai_api_key,
        base_url=settings.ai_base_url,
    )


def _get_model():
    return get_settings().ai_model or "meta-llama/llama-3-8b-instruct:free"


# ── AI Menu (reply keyboard handler) ──────────────────────
@router.message(F.text == BTN_AI_FEATURES)
async def ai_menu(message: Message):
    settings = get_settings()
    if not settings.deepseek_api_key:
        await message.answer(AI_NOT_AVAILABLE, reply_markup=main_menu_keyboard())
        return
    from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=f"💬 {AI_CHAT}", callback_data="ai_action:chat")],
        [InlineKeyboardButton(text=f"📋 {AI_SUMMARIZE}", callback_data="ai_action:summarize")],
        [InlineKeyboardButton(text=f"🃏 {AI_FLASHCARD}", callback_data="ai_action:flashcard")],
        [InlineKeyboardButton(text=f"📝 {AI_QUIZ}", callback_data="ai_action:quiz")],
        [InlineKeyboardButton(text=f"❓ {AI_ASK}", callback_data="ai_action:ask")],
    ])
    await message.answer(AI_MENU, reply_markup=keyboard)


# ── General Chat ──────────────────────────────────────────
@router.callback_query(F.data == "ai_action:chat")
async def ai_chat_start(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    await state.set_state(AIChatState.chatting)
    await callback.message.edit_text(AI_CHAT_PROMPT)


@router.message(AIChatState.chatting)
async def ai_chat_handler(message: Message, state: FSMContext):
    if message.text in ("لغو", "/cancel"):
        await state.clear()
        await message.answer(MAIN_MENU, reply_markup=main_menu_keyboard())
        return

    client = _get_ai_client()
    if not client:
        await message.answer(AI_NOT_AVAILABLE, reply_markup=main_menu_keyboard())
        await state.clear()
        return

    try:
        response = await client.chat.completions.create(
            model=_get_model(),
            messages=[
                {"role": "system", "content": "You are a helpful bilingual assistant for university students. You can help with any topic - studying, general knowledge, coding, math, languages, etc. Match the user's language. Be helpful, concise, and friendly."},
                {"role": "user", "content": message.text},
            ],
        )
        answer = response.choices[0].message.content
        await message.answer(f"💬 {answer}")
    except Exception as e:
        error_msg = str(e)
        if "402" in error_msg or "Insufficient" in error_msg or "insufficient" in error_msg:
            await message.answer(
                "⚠️ موجودی کافی نیست.\nInsufficient balance.\n\n"
                "لطفاً حساب DeepSeek خود را شارژ کنید.\n"
                "Please top up your DeepSeek account at platform.deepseek.com",
                reply_markup=main_menu_keyboard(),
            )
        else:
            await message.answer(f"⚠️ Error / خطا: {error_msg}")


# ── Action Selection (course-based features) ──────────────
@router.callback_query(F.data.startswith("ai_action:"))
async def ai_action_select(callback: CallbackQuery, session):
    action = callback.data.split(":")[-1]
    if action == "chat":
        return
    service = BaseService(session)
    user = await service.users.get_by_telegram_id(callback.from_user.id)
    if not user:
        await callback.message.answer("ابتدا ثبت نام کنید.\nPlease register first.")
        await callback.answer()
        return
    courses = await service.courses.get_by_user(user.id)
    if not courses:
        await callback.message.answer("ابتدا درسی اضافه کنید.\nAdd a course first.")
        await callback.answer()
        return
    await callback.message.edit_text(SELECT_COURSE, reply_markup=course_select_keyboard(courses, f"{CB_AI_COURSE}{action}:"))
    await callback.answer()


# ── Summarize ─────────────────────────────────────────────
@router.callback_query(F.data.startswith("ai_course:summarize:"))
async def ai_summarize(callback: CallbackQuery, session):
    course_id = int(callback.data.split(":")[-1])
    service = BaseService(session)
    docs = await service.pdf_documents.get_by_user_and_course(callback.from_user.id, course_id)
    if not docs:
        await callback.message.edit_text("جزوه‌ای یافت نشد.\nNo notes found.")
        await callback.answer()
        return
    await callback.message.edit_text(AI_SUMMARIZING)
    client = _get_ai_client()
    if not client:
        await callback.message.edit_text(AI_NOT_AVAILABLE)
        await callback.answer()
        return
    try:
        from PyPDF2 import PdfReader
        reader = PdfReader(docs[0].file_path)
        text = ""
        for page in reader.pages[:10]:
            text += page.extract_text() or ""
        response = await client.chat.completions.create(
            model=_get_model(),
            messages=[
                {"role": "system", "content": "You are a bilingual educational assistant. Summarize the following text in the SAME language as the text. If the text is in Persian/Farsi, respond in Persian. If in English, respond in English. Be comprehensive and helpful."},
                {"role": "user", "content": f"Please summarize this text:\n\n{text[:4000]}"},
            ],
        )
        summary = response.choices[0].message.content
        await callback.message.edit_text(f"📋 {AI_SUMMARY_READY.format(summary=summary)}")
    except Exception as e:
        await callback.message.edit_text(f"⚠️ Error / خطا: {str(e)}")
    await callback.answer()


# ── Flashcard ─────────────────────────────────────────────
@router.callback_query(F.data.startswith("ai_course:flashcard:"))
async def ai_flashcard(callback: CallbackQuery, session):
    course_id = int(callback.data.split(":")[-1])
    service = BaseService(session)
    docs = await service.pdf_documents.get_by_user_and_course(callback.from_user.id, course_id)
    if not docs:
        await callback.message.edit_text("جزوه‌ای یافت نشد.\nNo notes found.")
        await callback.answer()
        return
    await callback.message.edit_text("در حال ساخت فلش کارت‌ها...\nCreating flashcards...")
    client = _get_ai_client()
    if not client:
        await callback.message.edit_text(AI_NOT_AVAILABLE)
        await callback.answer()
        return
    try:
        from PyPDF2 import PdfReader
        reader = PdfReader(docs[0].file_path)
        text = ""
        for page in reader.pages[:10]:
            text += page.extract_text() or ""
        response = await client.chat.completions.create(
            model=_get_model(),
            messages=[
                {"role": "system", "content": "You are a bilingual educational assistant. Create 10 flashcards from the text. Use the SAME language as the text. Return JSON array with 'front' and 'back' fields."},
                {"role": "user", "content": f"Text:\n\n{text[:4000]}"},
            ],
            response_format={"type": "json_object"},
        )
        cards = json.loads(response.choices[0].message.content)
        if isinstance(cards, dict) and "flashcards" in cards:
            cards = cards["flashcards"]
        for card in cards[:10]:
            await service.flashcards.create({
                "user_id": callback.from_user.id,
                "course_id": course_id,
                "front": card.get("front", ""),
                "back": card.get("back", ""),
            })
        await callback.message.edit_text(AI_FLASHCARD_CREATED)
    except Exception as e:
        await callback.message.edit_text(f"⚠️ Error / خطا: {str(e)}")
    await callback.answer()


# ── Quiz ──────────────────────────────────────────────────
@router.callback_query(F.data.startswith("ai_course:quiz:"))
async def ai_quiz(callback: CallbackQuery, session):
    course_id = int(callback.data.split(":")[-1])
    service = BaseService(session)
    docs = await service.pdf_documents.get_by_user_and_course(callback.from_user.id, course_id)
    if not docs:
        await callback.message.edit_text("جزوه‌ای یافت نشد.\nNo notes found.")
        await callback.answer()
        return
    await callback.message.edit_text("در حال ساخت آزمون...\nCreating quiz...")
    client = _get_ai_client()
    if not client:
        await callback.message.edit_text(AI_NOT_AVAILABLE)
        await callback.answer()
        return
    try:
        from PyPDF2 import PdfReader
        reader = PdfReader(docs[0].file_path)
        text = ""
        for page in reader.pages[:10]:
            text += page.extract_text() or ""
        response = await client.chat.completions.create(
            model=_get_model(),
            messages=[
                {"role": "system", "content": "You are a bilingual educational assistant. Create 5 multiple-choice questions from the text. Use the SAME language as the text. Return JSON with 'questions' array, each having 'question', 'options' (array of 4), 'correct_index' (0-3)."},
                {"role": "user", "content": f"Text:\n\n{text[:4000]}"},
            ],
            response_format={"type": "json_object"},
        )
        data = json.loads(response.choices[0].message.content)
        questions = data.get("questions", data)
        quiz = await service.quizzes.create({
            "user_id": callback.from_user.id,
            "course_id": course_id,
            "title": f"Quiz / آزمون - {docs[0].file_name}",
            "question_count": len(questions),
        })
        for q in questions:
            await service.session.execute(
                __import__("bot.models.quiz", fromlist=["QuizQuestion"]).QuizQuestion.__table__.insert(),
                {"quiz_id": quiz.id, "question": q["question"], "options": q["options"], "correct_index": q["correct_index"]}
            )
        await service.session.commit()
        await callback.message.edit_text(AI_QUIZ_CREATED.format(count=len(questions)))
    except Exception as e:
        await callback.message.edit_text(f"⚠️ Error / خطا: {str(e)}")
    await callback.answer()


# ── Ask from PDF ──────────────────────────────────────────
@router.callback_query(F.data.startswith("ai_course:ask:"))
async def ai_ask(callback: CallbackQuery, session, state: FSMContext):
    course_id = int(callback.data.split(":")[-1])
    await state.update_data(ai_course_id=course_id)
    await state.set_state(AIAskState.waiting_question)
    await callback.message.edit_text(AI_ASK_PROMPT)
    await callback.answer()


@router.message(AIAskState.waiting_question)
async def process_ai_question(message: Message, state: FSMContext, session):
    if message.text in ("لغو", "/cancel"):
        await state.clear()
        await message.answer(MAIN_MENU, reply_markup=main_menu_keyboard())
        return

    data = await state.get_data()
    course_id = data.get("ai_course_id")
    service = BaseService(session)
    docs = await service.pdf_documents.get_by_user_and_course(message.from_user.id, course_id)
    if not docs:
        await message.answer("جزوه‌ای یافت نشد.\nNo notes found.", reply_markup=main_menu_keyboard())
        await state.clear()
        return

    try:
        from PyPDF2 import PdfReader
        reader = PdfReader(docs[0].file_path)
        text = ""
        for page in reader.pages[:10]:
            text += page.extract_text() or ""

        client = _get_ai_client()
        if not client:
            await message.answer(AI_NOT_AVAILABLE, reply_markup=main_menu_keyboard())
            await state.clear()
            return

        response = await client.chat.completions.create(
            model=_get_model(),
            messages=[
                {"role": "system", "content": "You are a bilingual educational assistant. Answer questions about the provided text. Match the language of the user's question. Be helpful and concise."},
                {"role": "user", "content": f"Text context:\n\n{text[:3000]}\n\n\nQuestion: {message.text}"},
            ],
        )
        answer = response.choices[0].message.content
        await message.answer(f"💬 {AI_ASK_ANSWER.format(answer=answer)}")
    except Exception as e:
        await message.answer(f"⚠️ Error / خطا: {str(e)}")

    await state.clear()
