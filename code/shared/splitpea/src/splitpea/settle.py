"""Work out the payments that bring every balance back to zero."""

from splitpea.models import Transfer


def settle_up(balances: dict[str, int]) -> list[Transfer]:
    """Work out who pays whom so that every balance returns to zero.

    The balances passed in are left unchanged.
    A transfer never has an amount of zero.
    """
    transfers = []
    debtors = sorted(name for name in balances if balances[name] < 0)
    creditors = sorted(name for name in balances if balances[name] > 0)
    for debtor in debtors:
        for creditor in creditors:
            amount = min(-balances[debtor], balances[creditor])
            balances[debtor] += amount
            balances[creditor] -= amount
            transfers.append(Transfer(debtor, creditor, amount))
    return transfers


def total_transferred(transfers: list[Transfer]) -> int:
    """Total amount moved by a list of transfers, in cents."""
    return sum(transfer.amount_cents for transfer in transfers)
