"""Tests for text utilities."""

from bot.utils.text import format_time_persian, format_date_persian, countdown_text
from datetime import datetime, timedelta


def test_format_time_persian():
    dt = datetime(2024, 9, 15, 14, 30)
    assert format_time_persian(dt) == "14:30"


def test_format_date_persian():
    dt = datetime(2024, 9, 15, 14, 30)
    assert format_date_persian(dt) == "2024/09/15 14:30"


def test_countdown_text_future():
    future = datetime.now() + timedelta(days=2, hours=3)
    result = countdown_text(future)
    assert "روز" in result
    assert "ساعت" in result


def test_countdown_text_past():
    past = datetime.now() - timedelta(hours=1)
    result = countdown_text(past)
    assert result == "الان"
