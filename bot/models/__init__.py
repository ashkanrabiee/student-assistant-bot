"""Models package - import all models for Alembic discovery."""

from bot.models.user import User
from bot.models.course import Course
from bot.models.class_schedule import ClassSchedule
from bot.models.assignment import Assignment
from bot.models.exam import Exam
from bot.models.study_session import StudySession
from bot.models.pdf_document import PDFDocument
from bot.models.notification import Notification
from bot.models.flashcard import Flashcard
from bot.models.quiz import Quiz, QuizQuestion

__all__ = [
    "User",
    "Course",
    "ClassSchedule",
    "Assignment",
    "Exam",
    "StudySession",
    "PDFDocument",
    "Notification",
    "Flashcard",
    "Quiz",
    "QuizQuestion",
]
