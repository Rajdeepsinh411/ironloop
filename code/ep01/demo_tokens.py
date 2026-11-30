"""Demo 1: what the model actually sees. Run: python demo_tokens.py"""

from corpus import load_corpus
from tokenizer import show, tokenize

LINE = "def parse_amount(text: str) -> int:"


def main() -> None:
    tokens = tokenize(LINE)
    print(LINE)
    print(" | ".join(show(token) for token in tokens))
    print(f"{len(LINE)} characters -> {len(tokens)} tokens")
    project = tokenize(load_corpus())
    print(f"Whole project: {len(project)} tokens, {len(set(project))} different ones")


if __name__ == "__main__":
    main()
