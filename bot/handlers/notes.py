"""Notes and PDF management handlers."""

from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext

from bot.services.base import BaseService
from bot.keyboards.reply import main_menu_keyboard, cancel_keyboard
from bot.keyboards.inline import pdf_keyboard, pdf_course_select_keyboard, back_to_menu_keyboard
from bot.utils.text import (
    BTN_MY_NOTES, PDF_UPLOAD, PDF_UPLOADED, PDF_TOO_LARGE, PDF_NOT_VALID,
    PDF_LIST, PDF_EMPTY, PDF_DELETED, SELECT_COURSE, CANCEL,
    CB_PDF_DELETE, CB_PDF_COURSE,
)
from bot.utils.file_utils import save_file, is_pdf, delete_file
from bot.config import get_settings

router = Router()


@router.message(F.text == BTN_MY_NOTES)
async def notes_list(message: Message, session):
    """Show user's PDF documents."""
    service = BaseService(session)
    user = await service.users.get_by_telegram_id(message.from_user.id)
    if not user:
        await message.answer("ابتدا ثبت نام کنید.", reply_markup=main_menu_keyboard())
        return

    documents = await service.pdf_documents.get_by_user(user.id)
    if not documents:
        await message.answer(PDF_EMPTY, reply_markup=main_menu_keyboard())
        return

    text = "📁 جزوات شما:\n\n"
    for doc in documents:
        text += f"📄 {doc.file_name}"
        if doc.page_count:
            text += f" | {doc.page_count} صفحه"
        text += "\n"

    await message.answer(text, reply_markup=main_menu_keyboard())


@router.message(F.text == "آپلود جزوه")
async def upload_pdf_start(message: Message):
    """Start PDF upload flow."""
    await message.answer(PDF_UPLOAD, reply_markup=cancel_keyboard())


@router.message(F.document)
async def process_pdf_upload(message: Message, session, state: FSMContext):
    """Handle PDF file upload."""
    if not message.document:
        return

    settings = get_settings()

    # Check file size
    if message.document.file_size and message.document.file_size > settings.max_file_size_mb * 1024 * 1024:
        await message.answer(PDF_TOO_LARGE.format(max_mb=settings.max_file_size_mb))
        return

    # Check if PDF
    file_name = message.document.file_name or "document.pdf"
    if not is_pdf(file_name):
        await message.answer(PDF_NOT_VALID)
        return

    # Download file
    file = await message.bot.get_file(message.document.file_id)
    file_content = await message.bot.download_file(file.file_path)

    # Save file
    service = BaseService(session)
    user = await service.users.get_by_telegram_id(message.from_user.id)
    if not user:
        await message.answer("ابتدا ثبت نام کنید.", reply_markup=main_menu_keyboard())
        return

    file_path = save_file(user.id, file_name, file_content.read())

    # Get page count
    page_count = None
    try:
        from PyPDF2 import PdfReader
        reader = PdfReader(file_path)
        page_count = len(reader.pages)
    except Exception:
        pass

    # Store file info in state for course selection
    await state.update_data(
        file_name=file_name,
        file_path=file_path,
        file_size=message.document.file_size,
        page_count=page_count,
    )

    # Ask for course selection
    courses = await service.courses.get_by_user(user.id)
    if courses:
        await message.answer(PDF_UPLOADED.format(name=file_name))
        await message.answer(SELECT_COURSE, reply_markup=pdf_course_select_keyboard(courses))
    else:
        # Save without course
        await service.pdf_documents.create({
            "user_id": user.id,
            "course_id": None,
            "file_name": file_name,
            "file_path": file_path,
            "file_size": message.document.file_size,
            "page_count": page_count,
        })
        await message.answer(PDF_UPLOADED.format(name=file_name), reply_markup=main_menu_keyboard())


@router.callback_query(F.data.startswith(CB_PDF_COURSE))
async def select_pdf_course(callback: CallbackQuery, state: FSMContext, session):
    """Handle course selection for PDF."""
    course_id_str = callback.data.split(":")[-1]
    course_id = None if course_id_str == "none" else int(course_id_str)

    data = await state.get_data()
    service = BaseService(session)
    user = await service.users.get_by_telegram_id(callback.from_user.id)

    await service.pdf_documents.create({
        "user_id": user.id,
        "course_id": course_id,
        "file_name": data.get("file_name", ""),
        "file_path": data.get("file_path", ""),
        "file_size": data.get("file_size"),
        "page_count": data.get("page_count"),
    })

    await state.clear()
    await callback.message.edit_text(f"جزوه «{data.get('file_name', '')}» ذخیره شد.")
    await callback.answer()


@router.callback_query(F.data.startswith(CB_PDF_DELETE))
async def delete_pdf(callback: CallbackQuery, session):
    """Delete PDF document."""
    pdf_id = int(callback.data.split(":")[-1])
    service = BaseService(session)

    doc = await service.pdf_documents.get(pdf_id)
    if doc:
        delete_file(doc.file_path)
        await service.pdf_documents.delete(pdf_id)
        await callback.message.edit_text(f"جزوه «{doc.file_name}» حذف شد.")

    await callback.answer()
