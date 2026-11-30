"""A tiny rule-based tokenizer. Real tokenizers learn their pieces from data."""

import re

TOKEN_PATTERN = re.compile(
    r" ?[A-Z]?[a-z]+"        # a word piece with its leading space: " expense", "Value"
    r"| ?[A-Z]+(?![a-z])"    # a run of capitals: "CSV"
    r"| ?\d+"                # digits: "100"
    r"|\n *"                 # a new line together with its indentation
    r"| ?[^\sA-Za-z0-9]"     # one symbol: "(", " =", "_"
    r"|\s"                   # any other whitespace
)


def tokenize(text: str) -> list[str]:
    """Cut text into tokens. Joining the tokens gives the text back exactly."""
    return TOKEN_PATTERN.findall(text)


def show(token: str) -> str:
    """Make spaces and new lines visible when printing a token."""
    return token.replace(" ", "·").replace("\n", "⏎")
