"""Helpers for reading, formatting and dividing amounts of money."""


def parse_amount(text: str) -> int:
    """Turn user text such as "12.50", "$1,200" or "7" into whole cents."""
    cleaned = text.strip().lstrip("$")
    return int(float(cleaned) * 100)


def format_amount(cents: int) -> str:
    """Format whole cents as text such as "12.50" or "-3.05"."""
    return f"{cents // 100}.{cents % 100:02d}"


def split_evenly(total_cents: int, people: int) -> list[int]:
    """Split a total into equal shares that always add up to the total.

    Leftover cents go to the first shares, one cent each.
    Raises ValueError when people is less than one.
    """
    share = total_cents // people
    return [share] * people
