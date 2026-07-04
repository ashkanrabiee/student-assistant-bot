"""Notification repository."""

from datetime import datetime
from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession

from bot.models.notification import Notification
from bot.repositories.base import BaseRepository


class NotificationRepository(BaseRepository[Notification]):
    def __init__(self, session: AsyncSession):
        super().__init__(Notification, session)

    async def get_pending(self) -> list[Notification]:
        now = datetime.now()
        stmt = (
            select(Notification)
            .where(Notification.is_sent == False, Notification.scheduled_at <= now)
            .order_by(Notification.scheduled_at)
        )
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def mark_sent(self, notification_id: int) -> None:
        stmt = (
            update(Notification)
            .where(Notification.id == notification_id)
            .values(is_sent=True, sent_at=datetime.now())
        )
        await self.session.execute(stmt)
        await self.session.commit()
