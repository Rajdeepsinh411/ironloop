# Splitpea

Split shared household expenses from the command line.

    splitpea add ana 42.50 "groceries" --with ana,ben,cy
    splitpea balances
    splitpea settle

## Install

    pip install -e .

(Fictional project made for the Ironloop series. Do not `pip install splitpea`:
an unrelated package of that name exists on PyPI. Run this one from `src/` with
`python -m splitpea.cli`.)

## Commands

- `add PAYER AMOUNT DESCRIPTION --with A,B,C [--date DD/MM/YYYY]`
- `list [--page N]` shows ten expenses per page, newest first
- `balances` shows what everyone owes or is owed
- `settle` prints the payments that clear all debts
- `import FILE.csv` adds expenses from a spreadsheet export
- `export FILE.csv` writes all expenses to a file

## Amounts

Amounts are stored as whole cents. You can type `12.50`, `$12.50` or `1,200`.

## Uneven splits

Coming soon. For now every expense is split equally.

## Status

Version 0.4.1. Known problems are tracked in `issues/`.
