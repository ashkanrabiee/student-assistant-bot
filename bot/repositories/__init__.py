"""Repositories package."""

from bot.repositories.user_repo import UserRepository
from bot.repositories.course_repo import CourseRepository
from bot.repositories.class_schedule_repo import ClassScheduleRepository
from bot.repositories.assignment_repo import AssignmentRepository
from bot.repositories.exam_repo import ExamRepository
from bot.repositories.study_session_repo import StudySessionRepository
from bot.repositories.pdf_document_repo import PDFDocumentRepository
from bot.repositories.notification_repo import NotificationRepository
from bot.repositories.flashcard_repo import FlashcardRepository
from bot.repositories.quiz_repo import QuizRepository

__all__ = [
    "UserRepository",
    "CourseRepository",
    "ClassScheduleRepository",
    "AssignmentRepository",
    "ExamRepository",
    "StudySessionRepository",
    "PDFDocumentRepository",
    "NotificationRepository",
    "FlashcardRepository",
    "QuizRepository",
]
