"""Plain-text reports built from a ledger."""

from splitpea.ledger import Ledger
from splitpea.money import format_amount


def by_category(ledger: Ledger) -> dict[str, int]:
    """Total spent in each category, in cents."""
    totals: dict[str, int] = {}
    for expense in ledger.expenses:
        totals[expense.category] = totals.get(expense.category, 0) + expense.amount_cents
    return totals


def top_spender(ledger: Ledger) -> str | None:
    """The member who has paid the most, or None for an empty ledger."""
    paid: dict[str, int] = {}
    for expense in ledger.expenses:
        paid[expense.payer] = paid.get(expense.payer, 0) + expense.amount_cents
    if not paid:
        return None
    return max(sorted(paid), key=lambda name: paid[name])


def summary(ledger: Ledger) -> str:
    """A short report: the total, then one line per member with their balance."""
    lines = [f"Total spent: {format_amount(ledger.total_spent())}"]
    for name, cents in ledger.balances().items():
        lines.append(f"{name}: {format_amount(cents)}")
    return "\n".join(lines)
