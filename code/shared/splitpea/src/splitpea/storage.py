"""Save and load ledgers, and import expenses from CSV files."""

import json
from datetime import date

from splitpea.dates import parse_date
from splitpea.ledger import Ledger
from splitpea.models import Expense
from splitpea.money import parse_amount


def save_ledger(ledger: Ledger, path: str) -> None:
    """Write every expense in the ledger to a JSON file."""
    rows = []
    for expense in ledger.expenses:
        row = dict(vars(expense))
        row["day"] = expense.day.isoformat()
        rows.append(row)
    with open(path, "w") as handle:
        json.dump(rows, handle, indent=2)


def load_ledger(path: str) -> Ledger:
    """Load a ledger from a JSON file. A missing file gives an empty ledger."""
    ledger = Ledger()
    with open(path) as handle:
        rows = json.load(handle)
    for row in rows:
        row["day"] = date.fromisoformat(row["day"])
        ledger.expenses.append(Expense(**row))
    ledger.next_id = len(ledger.expenses) + 1
    return ledger


def import_csv(ledger: Ledger, path: str) -> int:
    """Add expenses from a CSV file and return how many rows were added.

    Columns: date, payer, amount, description, participants.
    Participants are separated by semicolons. Blank lines are skipped.
    """
    added = 0
    with open(path) as handle:
        lines = handle.readlines()
    for line in lines[1:]:
        day, payer, amount, description, people = line.strip().split(",")
        ledger.add_expense(
            payer=payer,
            amount_cents=parse_amount(amount),
            description=description,
            participants=people.split(";"),
            day=parse_date(day),
        )
        added += 1
    return added
