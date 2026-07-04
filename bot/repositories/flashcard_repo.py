"""Flashcard repository."""

from datetime import datetime
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from bot.models.flashcard import Flashcard
from bot.repositories.base import BaseRepository


class FlashcardRepository(BaseRepository[Flashcard]):
    def __init__(self, session: AsyncSession):
        super().__init__(Flashcard, session)

    async def get_by_user(self, user_id: int) -> list[Flashcard]:
        stmt = (
            select(Flashcard)
            .where(Flashcard.user_id == user_id)
            .order_by(Flashcard.created_at.desc())
        )
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def get_due_for_review(self, user_id: int) -> list[Flashcard]:
        now = datetime.now()
        stmt = (
            select(Flashcard)
            .where(
                Flashcard.user_id == user_id,
                Flashcard.next_review <= now,
            )
            .order_by(Flashcard.next_review)
        )
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def get_by_user_and_course(self, user_id: int, course_id: int) -> list[Flashcard]:
        stmt = (
            select(Flashcard)
            .where(Flashcard.user_id == user_id, Flashcard.course_id == course_id)
            .order_by(Flashcard.created_at.desc())
        )
        result = await self.session.execute(stmt)
        return list(result.scalars().all())
