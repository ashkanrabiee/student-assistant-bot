"""Tests for course repository."""

import pytest
from bot.repositories.user_repo import UserRepository
from bot.repositories.course_repo import CourseRepository


@pytest.mark.asyncio
async def test_create_course(session):
    # First create a user
    user_repo = UserRepository(session)
    user = await user_repo.create({"telegram_id": 111111, "full_name": "Test User"})

    # Then create a course
    course_repo = CourseRepository(session)
    course = await course_repo.create({
        "user_id": user.id,
        "name": "ریاضی ۲",
        "professor": "دکتر محمدی",
        "room": "۱۰۱",
    })
    assert course.id is not None
    assert course.name == "ریاضی ۲"


@pytest.mark.asyncio
async def test_get_by_user(session):
    user_repo = UserRepository(session)
    user = await user_repo.create({"telegram_id": 222222, "full_name": "Test User 2"})

    course_repo = CourseRepository(session)
    await course_repo.create({"user_id": user.id, "name": "فیزیک ۲"})
    await course_repo.create({"user_id": user.id, "name": "شیمی عمومی"})

    courses = await course_repo.get_by_user(user.id)
    assert len(courses) == 2
