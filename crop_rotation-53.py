# === Stage 53: Повторяющиеся напоминания ===
# Project: CropRotation
from datetime import date, timedelta


def _normalize_day(day: int) -> int:
    """Return a valid calendar day (1-28) so the target month can never be out of range."""
    return day if 1 <= day <= 28 else 1


def compute_next_date(base: date, interval: str, day: int = 1) -> date:
    """Compute the next reminder date after ``base`` for the given interval.

    ``interval`` is one of ``"daily"``, ``"weekly"`` or ``"monthly"``.
    Returns the earliest date strictly greater than ``base``.
    """
    if interval == "daily":
        return base + timedelta(days=max(1, day))
    if interval == "weekly":
        return base + timedelta(weeks=max(1, day))
    if interval == "monthly":
        target_year = base.year
        target_month = base.month + (day - 1)
        if target_month > 12:
            target_month -= 12
            target_year += 1
        return date(target_year, target_month, _normalize_day(day))
    raise ValueError(f"Unknown interval: {interval!r}")


def format_reminder(base: date, interval: str, day: int = 1) -> str:
    """Build a human-readable reminder line including the next date."""
    next_date = compute_next_date(base, interval, day)
    return f"Reminder ({interval}, day {day}): next on {next_date.isoformat()}"
