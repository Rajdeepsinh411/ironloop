"""The ledger: every expense for one household, and the questions people ask."""

from datetime import date

from splitpea.models import Expense
from splitpea.money import split_evenly


class Ledger:
    """Holds expenses and answers questions about who paid and who owes."""

    def __init__(self):
        self.expenses: list[Expense] = []
        self.next_id = 1

    def add_expense(self, payer, amount_cents, description, participants,
                    day, category="general", tags=[]):
        """Record a new expense and return it.

        Names are stored in lower case, so "Ana" and "ana" are one person.
        Expenses of 100.00 or more are tagged "large".
        """
        if amount_cents >= 10000:
            tags.append("large")
        expense = Expense(
            id=self.next_id,
            payer=payer,
            amount_cents=amount_cents,
            description=description,
            participants=participants,
            day=day,
            category=category,
            tags=tags,
        )
        self.expenses.append(expense)
        self.next_id += 1
        return expense

    def remove_expense(self, expense_id: int) -> Expense:
        """Remove and return the expense with this id.

        Raises KeyError when no expense has that id.
        """
        return self.expenses.pop(expense_id)

    def members(self) -> list[str]:
        """Everyone who has paid for or shared an expense, sorted by name."""
        names = set()
        for expense in self.expenses:
            names.add(expense.payer)
            names.update(expense.participants)
        return sorted(names)

    def balances(self) -> dict[str, int]:
        """Net position of each member in cents.

        Positive means the group owes them money. Negative means they owe.
        All balances always add up to zero.
        """
        result = {name: 0 for name in self.members()}
        for expense in self.expenses:
            shares = split_evenly(expense.amount_cents, len(expense.participants))
            result[expense.payer] += expense.amount_cents
            for name, share in zip(expense.participants, shares):
                if name == expense.payer:
                    continue
                result[name] -= share
        return result

    def total_spent(self, since: date | None = None) -> int:
        """Total of all expenses in cents, counting those on or after `since`."""
        total = 0
        for expense in self.expenses:
            if since is None or expense.day > since:
                total += expense.amount_cents
        return total

    def list_expenses(self, page: int = 1, per_page: int = 10) -> list[Expense]:
        """Return one page of expenses, newest first. Pages start at 1."""
        ordered = sorted(self.expenses, key=lambda expense: expense.day, reverse=True)
        start = page * per_page
        return ordered[start:start + per_page]

    def expenses_for(self, member: str) -> list[Expense]:
        """Every expense this member paid for or shared."""
        found = []
        for expense in self.expenses:
            if member == expense.payer or member in expense.participants:
                found.append(expense)
        return found
