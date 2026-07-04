"""Input validation helpers."""

import re


def validate_time(text: str) -> bool:
    """Validate time format (HH:MM)."""
    return bool(re.match(r"^([01]\d|2[0-3]):[0-5]\d$", text.strip()))


def validate_date(text: str) -> bool:
    """Validate date format (YYYY/MM/DD or YYYY-MM-DD)."""
    return bool(re.match(r"^\d{4}[/-]\d{1,2}[/-]\d{1,2}$", text.strip()))


def validate_datetime(text: str) -> bool:
    """Validate datetime format."""
    return bool(re.match(r"^\d{4}[/-]\d{1,2}[/-]\d{1,2}\s+\d{1,2}:\d{2}$", text.strip()))


def sanitize_text(text: str) -> str:
    """Remove potentially dangerous characters."""
    return re.sub(r"[<>]", "", text).strip()


def is_valid_file_name(name: str) -> bool:
    """Check if filename is safe."""
    return bool(re.match(r"^[a-zA-Z0-9\u0600-\u06FF\s._-]{1,255}$", name))


def validate_semester(text: str) -> bool:
    """Validate semester number (1-16)."""
    try:
        num = int(text.strip())
        return 1 <= num <= 16
    except ValueError:
        return False
