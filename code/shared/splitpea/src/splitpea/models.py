"""Data classes used across Splitpea."""

from dataclasses import dataclass, field
from datetime import date


@dataclass
class Expense:
    """One shared purchase. Amounts are whole cents, never floats."""

    id: int
    payer: str
    amount_cents: int
    description: str
    participants: list[str]
    day: date
    category: str = "general"
    tags: list[str] = field(default_factory=list)


@dataclass
class Transfer:
    """A payment from one member to another that settles part of a debt."""

    sender: str
    receiver: str
    amount_cents: int
