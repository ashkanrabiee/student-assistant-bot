"""Exam repository."""

from datetime import datetime
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from bot.models.exam import Exam
from bot.models.course import Course
from bot.repositories.base import BaseRepository


class ExamRepository(BaseRepository[Exam]):
    def __init__(self, session: AsyncSession):
        super().__init__(Exam, session)

    async def get_by_course(self, course_id: int) -> list[Exam]:
        stmt = select(Exam).where(Exam.course_id == course_id)
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def get_upcoming_by_user(self, user_id: int) -> list[dict]:
        now = datetime.now()
        stmt = (
            select(Exam, Course)
            .join(Course, Exam.course_id == Course.id)
            .where(
                Course.user_id == user_id,
                Exam.exam_date > now,
            )
            .order_by(Exam.exam_date)
        )
        result = await self.session.execute(stmt)
        return [(e, course) for e, course in result.all()]

    async def get_needing_reminder(self, days_before: int = 1) -> list[dict]:
        from datetime import timedelta
        now = datetime.now()
        deadline_limit = now + timedelta(days=days_before)
        stmt = (
            select(Exam, Course)
            .join(Course, Exam.course_id == Course.id)
            .where(
                Exam.reminder_sent == False,
                Exam.exam_date <= deadline_limit,
                Exam.exam_date > now,
            )
        )
        result = await self.session.execute(stmt)
        return [(e, course) for e, course in result.all()]
