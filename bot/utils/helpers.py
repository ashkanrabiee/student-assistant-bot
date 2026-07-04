"""Persian date and time helpers."""

from datetime import datetime, time, timedelta
from zoneinfo import ZoneInfo

TEHRAN_TZ = ZoneInfo("Asia/Tehran")

PERSIAN_WEEKDAYS = {
    0: "شنبه",
    1: "یکشنبه",
    2: "دوشنبه",
    3: "سه‌شنبه",
    4: "چهارشنبه",
    5: "پنجشنبه",
    6: "جمعه",
}


def now_tehran() -> datetime:
    return datetime.now(TEHRAN_TZ)


def get_current_day_of_week() -> int:
    """Get current day of week (0=Saturday ... 6=Friday) for Iranian calendar."""
    today = now_tehran()
    # Python: Monday=0 ... Sunday=6
    # Iranian: Saturday=0 ... Friday=6
    python_day = today.weekday()  # Monday=0
    return (python_day + 2) % 7  # Shift: Monday(0)->Tuesday(2)


def parse_persian_datetime(text: str) -> datetime | None:
    """Parse Persian datetime string like '1403/06/15 23:59' or '1403-06-15 23:59'.

    Note: This returns the raw datetime as-is. For proper Jalali conversion,
    use the jdatetime library if needed.
    """
    formats = ["%Y/%m/%d %H:%M", "%Y-%m-%d %H:%M", "%Y/%m/%d", "%Y-%m-%d"]
    for fmt in formats:
        try:
            dt = datetime.strptime(text.strip(), fmt)
            return dt.replace(tzinfo=TEHRAN_TZ)
        except ValueError:
            continue
    return None


def parse_time_string(text: str) -> time | None:
    """Parse time string like '08:30'."""
    try:
        return datetime.strptime(text.strip(), "%H:%M").time()
    except ValueError:
        return None


def time_to_string(t: time) -> str:
    """Format time for display."""
    return t.strftime("%H:%M")


def format_duration(minutes: int) -> str:
    """Format duration in minutes to Persian text."""
    if minutes < 60:
        return f"{minutes} دقیقه"
    hours = minutes // 60
    remaining = minutes % 60
    if remaining == 0:
        return f"{hours} ساعت"
    return f"{hours} ساعت و {remaining} دقیقه"
