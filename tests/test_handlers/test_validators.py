"""Tests for validators."""

from bot.utils.validators import validate_time, validate_date, validate_datetime, validate_semester


def test_validate_time_valid():
    assert validate_time("08:30") is True
    assert validate_time("23:59") is True
    assert validate_time("00:00") is True


def test_validate_time_invalid():
    assert validate_time("25:00") is False
    assert validate_time("12:60") is False
    assert validate_time("abc") is False


def test_validate_date_valid():
    assert validate_date("1403/06/15") is True
    assert validate_date("1403-06-15") is True


def test_validate_date_invalid():
    assert validate_date("1403/13/01") is False
    assert validate_date("abc") is False


def test_validate_semester_valid():
    assert validate_semester("1") is True
    assert validate_semester("16") is True
    assert validate_semester("8") is True


def test_validate_semester_invalid():
    assert validate_semester("0") is False
    assert validate_semester("17") is False
    assert validate_semester("abc") is False
