"""Handlers package - include all routers."""

from bot.handlers.start import router as start_router
from bot.handlers.schedule import router as schedule_router
from bot.handlers.assignment import router as assignment_router
from bot.handlers.exam import router as exam_router
from bot.handlers.study import router as study_router
from bot.handlers.notes import router as notes_router
from bot.handlers.ai_features import router as ai_router
from bot.handlers.notifications import router as notifications_router
from bot.handlers.admin import router as admin_router

__all__ = [
    "start_router",
    "schedule_router",
    "assignment_router",
    "exam_router",
    "study_router",
    "notes_router",
    "ai_router",
    "notifications_router",
    "admin_router",
]
