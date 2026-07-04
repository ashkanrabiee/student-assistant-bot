"""PDFDocument repository."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from bot.models.pdf_document import PDFDocument
from bot.repositories.base import BaseRepository


class PDFDocumentRepository(BaseRepository[PDFDocument]):
    def __init__(self, session: AsyncSession):
        super().__init__(PDFDocument, session)

    async def get_by_user(self, user_id: int) -> list[PDFDocument]:
        stmt = (
            select(PDFDocument)
            .where(PDFDocument.user_id == user_id)
            .order_by(PDFDocument.created_at.desc())
        )
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def get_by_user_and_course(self, user_id: int, course_id: int) -> list[PDFDocument]:
        stmt = (
            select(PDFDocument)
            .where(PDFDocument.user_id == user_id, PDFDocument.course_id == course_id)
            .order_by(PDFDocument.created_at.desc())
        )
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def search_by_name(self, user_id: int, query: str) -> list[PDFDocument]:
        stmt = (
            select(PDFDocument)
            .where(
                PDFDocument.user_id == user_id,
                PDFDocument.file_name.ilike(f"%{query}%"),
            )
            .order_by(PDFDocument.created_at.desc())
        )
        result = await self.session.execute(stmt)
        return list(result.scalars().all())
