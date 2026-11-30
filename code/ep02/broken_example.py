"""The hook of Episode 2: a line that calls a function nobody ever wrote.

Run: python broken_example.py   (it is supposed to fail)
"""

text = "19.99"
amount = parse_cents(text)
print(amount)
