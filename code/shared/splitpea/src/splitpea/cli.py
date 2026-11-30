"""Command-line interface: splitpea add, list, balances, settle, import."""

import argparse
from datetime import date

from splitpea.dates import parse_date
from splitpea.money import format_amount, parse_amount
from splitpea.report import summary
from splitpea.settle import settle_up
from splitpea.storage import import_csv, load_ledger, save_ledger


def build_parser() -> argparse.ArgumentParser:
    """Describe every command and option the tool accepts."""
    parser = argparse.ArgumentParser(prog="splitpea")
    parser.add_argument("--file", default="ledger.json")
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("add")
    add.add_argument("payer")
    add.add_argument("amount")
    add.add_argument("description")
    add.add_argument("--with", dest="people", required=True)
    add.add_argument("--date", default=None)
    listing = commands.add_parser("list")
    listing.add_argument("--page", type=int, default=1)
    commands.add_parser("balances")
    commands.add_parser("settle")
    importer = commands.add_parser("import")
    importer.add_argument("csv_path")
    return parser


def main(argv=None) -> int:
    """Run one command and return the exit code."""
    args = build_parser().parse_args(argv)
    ledger = load_ledger(args.file)
    if args.command == "add":
        day = parse_date(args.date) if args.date else date.today()
        ledger.add_expense(args.payer, parse_amount(args.amount),
                           args.description, args.people.split(","), day)
    elif args.command == "list":
        for expense in ledger.list_expenses(page=args.page):
            print(expense.day, expense.payer, format_amount(expense.amount_cents),
                  expense.description)
    elif args.command == "balances":
        print(summary(ledger))
    elif args.command == "settle":
        for transfer in settle_up(ledger.balances()):
            print(f"{transfer.sender} pays {transfer.receiver} "
                  f"{format_amount(transfer.amount_cents)}")
    elif args.command == "import":
        print(f"Imported {import_csv(ledger, args.csv_path)} expenses")
    save_ledger(ledger, args.file)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
