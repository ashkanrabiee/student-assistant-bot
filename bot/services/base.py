"""Base service with dependency injection via constructor."""

from sqlalchemy.ext.asyncio import AsyncSession

from bot.repositories import (
    UserRepository,
    CourseRepository,
    ClassScheduleRepository,
    AssignmentRepository,
    ExamRepository,
    StudySessionRepository,
    PDFDocumentRepository,
    NotificationRepository,
    FlashcardRepository,
    QuizRepository,
)


class BaseService:
    def __init__(self, session: AsyncSession):
        self.users = UserRepository(session)
        self.courses = CourseRepository(session)
        self.classes = ClassScheduleRepository(session)
        self.assignments = AssignmentRepository(session)
        self.exams = ExamRepository(session)
        self.study_sessions = StudySessionRepository(session)
        self.pdf_documents = PDFDocumentRepository(session)
        self.notifications = NotificationRepository(session)
        self.flashcards = FlashcardRepository(session)
        self.quizzes = QuizRepository(session)
        self.session = session
