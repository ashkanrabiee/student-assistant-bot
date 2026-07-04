"""Tests for user repository."""

import pytest
from bot.repositories.user_repo import UserRepository


@pytest.mark.asyncio
async def test_create_user(session):
    repo = UserRepository(session)
    user = await repo.create({
        "telegram_id": 123456789,
        "full_name": "علی رضایی",
        "university": "دانشگاه تهران",
        "major": "کامپیوتر",
        "semester": 5,
    })
    assert user.id is not None
    assert user.telegram_id == 123456789
    assert user.full_name == "علی رضایی"


@pytest.mark.asyncio
async def test_get_by_telegram_id(session):
    repo = UserRepository(session)
    await repo.create({
        "telegram_id": 987654321,
        "full_name": "محمد محمدی",
    })
    user = await repo.get_by_telegram_id(987654321)
    assert user is not None
    assert user.full_name == "محمد محمدی"


@pytest.mark.asyncio
async def test_get_by_telegram_id_not_found(session):
    repo = UserRepository(session)
    user = await repo.get_by_telegram_id(999999999)
    assert user is None


@pytest.mark.asyncio
async def test_count_users(session):
    repo = UserRepository(session)
    await repo.create({"telegram_id": 111, "full_name": "User 1"})
    await repo.create({"telegram_id": 222, "full_name": "User 2"})
    count = await repo.count_users()
    assert count == 2
