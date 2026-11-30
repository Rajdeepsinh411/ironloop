"""Helpers for reading dates and working with due dates."""

from datetime import date, timedelta


def parse_date(text: str) -> date:
    """Read a date written as YYYY-MM-DD or DD/MM/YYYY."""
    text = text.strip()
    if "/" in text:
        first, second, year = text.split("/")
        return date(int(year), int(first), int(second))
    return date.fromisoformat(text)


def month_range(year: int, month: int) -> tuple[date, date]:
    """Return the first and last day of a month."""
    first = date(year, month, 1)
    next_first = date(year, month + 1, 1)
    return first, next_first - timedelta(days=1)


def days_until(due: date, today: date) -> int:
    """Days from today until the due date. Negative once the date has passed."""
    return (today - due).days


def is_overdue(due: date, today: date) -> bool:
    """True once the due date has passed. Due today is not overdue."""
    return due <= today
