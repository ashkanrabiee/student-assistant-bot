"""ClassSchedule repository."""

from datetime import time
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from bot.models.class_schedule import ClassSchedule
from bot.models.course import Course
from bot.repositories.base import BaseRepository


class ClassScheduleRepository(BaseRepository[ClassSchedule]):
    def __init__(self, session: AsyncSession):
        super().__init__(ClassSchedule, session)

    async def get_by_course(self, course_id: int) -> list[ClassSchedule]:
        stmt = select(ClassSchedule).where(ClassSchedule.course_id == course_id)
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def get_by_user_and_day(self, user_id: int, day_of_week: int) -> list[dict]:
        stmt = (
            select(ClassSchedule, Course)
            .join(Course, ClassSchedule.course_id == Course.id)
            .where(Course.user_id == user_id, ClassSchedule.day_of_week == day_of_week)
            .order_by(ClassSchedule.start_time)
        )
        result = await self.session.execute(stmt)
        return [(cs, course) for cs, course in result.all()]

    async def get_upcoming_for_user(self, user_id: int, current_time: time, current_day: int) -> list[dict]:
        stmt = (
            select(ClassSchedule, Course)
            .join(Course, ClassSchedule.course_id == Course.id)
            .where(
                Course.user_id == user_id,
                ClassSchedule.day_of_week == current_day,
                ClassSchedule.start_time > current_time,
            )
            .order_by(ClassSchedule.start_time)
        )
        result = await self.session.execute(stmt)
        return [(cs, course) for cs, course in result.all()]
