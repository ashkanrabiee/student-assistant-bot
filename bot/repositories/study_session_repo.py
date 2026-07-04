"""StudySession repository."""

from datetime import datetime, date
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from bot.models.study_session import StudySession
from bot.repositories.base import BaseRepository


class StudySessionRepository(BaseRepository[StudySession]):
    def __init__(self, session: AsyncSession):
        super().__init__(StudySession, session)

    async def get_active(self, user_id: int) -> StudySession | None:
        stmt = (
            select(StudySession)
            .where(StudySession.user_id == user_id, StudySession.ended_at == None)
            .order_by(StudySession.started_at.desc())
            .limit(1)
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_daily_total(self, user_id: int, target_date: date) -> int:
        start = datetime.combine(target_date, datetime.min.time())
        end = datetime.combine(target_date, datetime.max.time())
        stmt = select(func.coalesce(func.sum(StudySession.duration_minutes), 0)).where(
            StudySession.user_id == user_id,
            StudySession.started_at >= start,
            StudySession.started_at <= end,
            StudySession.ended_at.isnot(None),
        )
        result = await self.session.execute(stmt)
        return result.scalar() or 0

    async def get_weekly_totals(self, user_id: int, start_date: date) -> list[dict]:
        from datetime import timedelta
        end_date = start_date + timedelta(days=7)
        start = datetime.combine(start_date, datetime.min.time())
        end = datetime.combine(end_date, datetime.min.time())
        stmt = (
            select(StudySession)
            .where(
                StudySession.user_id == user_id,
                StudySession.started_at >= start,
                StudySession.started_at < end,
                StudySession.ended_at.isnot(None),
            )
            .order_by(StudySession.started_at)
        )
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def get_by_user(self, user_id: int, limit: int = 50) -> list[StudySession]:
        stmt = (
            select(StudySession)
            .where(StudySession.user_id == user_id, StudySession.ended_at.isnot(None))
            .order_by(StudySession.started_at.desc())
            .limit(limit)
        )
        result = await self.session.execute(stmt)
        return list(result.scalars().all())
