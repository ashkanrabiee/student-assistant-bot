"""Course repository."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from bot.models.course import Course
from bot.repositories.base import BaseRepository


class CourseRepository(BaseRepository[Course]):
    def __init__(self, session: AsyncSession):
        super().__init__(Course, session)

    async def get_by_user(self, user_id: int) -> list[Course]:
        stmt = select(Course).where(Course.user_id == user_id).order_by(Course.name)
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def get_with_classes(self, course_id: int) -> Course | None:
        stmt = (
            select(Course)
            .options(selectinload(Course.classes))
            .where(Course.id == course_id)
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_user_courses_with_classes(self, user_id: int) -> list[Course]:
        stmt = (
            select(Course)
            .options(selectinload(Course.classes))
            .where(Course.user_id == user_id)
            .order_by(Course.name)
        )
        result = await self.session.execute(stmt)
        return list(result.scalars().all())
