"""Assignment repository."""

from datetime import datetime
from sqlalchemy import select, and_
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from bot.models.assignment import Assignment
from bot.models.course import Course
from bot.repositories.base import BaseRepository


class AssignmentRepository(BaseRepository[Assignment]):
    def __init__(self, session: AsyncSession):
        super().__init__(Assignment, session)

    async def get_by_course(self, course_id: int) -> list[Assignment]:
        stmt = select(Assignment).where(Assignment.course_id == course_id)
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def get_pending_by_user(self, user_id: int) -> list[dict]:
        stmt = (
            select(Assignment, Course)
            .join(Course, Assignment.course_id == Course.id)
            .where(
                Course.user_id == user_id,
                Assignment.is_completed == False,
            )
            .order_by(Assignment.deadline)
        )
        result = await self.session.execute(stmt)
        return [(a, course) for a, course in result.all()]

    async def get_overdue(self, user_id: int) -> list[dict]:
        now = datetime.now()
        stmt = (
            select(Assignment, Course)
            .join(Course, Assignment.course_id == Course.id)
            .where(
                Course.user_id == user_id,
                Assignment.is_completed == False,
                Assignment.deadline < now,
            )
            .order_by(Assignment.deadline)
        )
        result = await self.session.execute(stmt)
        return [(a, course) for a, course in result.all()]

    async def get_needing_reminder(self, hours_before: int = 24) -> list[dict]:
        from datetime import timedelta
        now = datetime.now()
        deadline_limit = now + timedelta(hours=hours_before)
        stmt = (
            select(Assignment, Course)
            .join(Course, Assignment.course_id == Course.id)
            .where(
                Assignment.is_completed == False,
                Assignment.reminder_sent == False,
                Assignment.deadline <= deadline_limit,
                Assignment.deadline > now,
            )
        )
        result = await self.session.execute(stmt)
        return [(a, course) for a, course in result.all()]
