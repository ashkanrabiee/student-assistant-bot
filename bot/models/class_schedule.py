"""ClassSchedule model."""

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, SmallInteger, Time, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from bot.database.base import Base

if TYPE_CHECKING:
    from bot.models.course import Course


class ClassSchedule(Base):
    __tablename__ = "class_schedule"

    id: Mapped[int] = mapped_column(primary_key=True)
    course_id: Mapped[int] = mapped_column(ForeignKey("courses.id", ondelete="CASCADE"), index=True)
    day_of_week: Mapped[int] = mapped_column(SmallInteger, nullable=False)  # 0=Saturday ... 5=Thursday
    start_time: Mapped[str] = mapped_column(Time, nullable=False)
    end_time: Mapped[str] = mapped_column(Time, nullable=False)
    reminder_minutes: Mapped[int] = mapped_column(SmallInteger, default=15)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())

    # Relationships
    course: Mapped["Course"] = relationship(back_populates="classes")
