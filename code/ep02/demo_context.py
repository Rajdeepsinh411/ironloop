"""Demo 2: the same model with a small and a larger context window.

Run: python demo_context.py
"""

from generate import generate, load_model

PROMPT = "def parse_date(text: str) -> date:\n    "


def main() -> None:
    counts = load_model()
    for context_size in (1, 2, 4):
        print(f"--- context window: {context_size} token(s) ---")
        print(generate(counts, PROMPT, max_tokens=30, context_size=context_size,
                       temperature=0.7, seed=3))
        print()


if __name__ == "__main__":
    main()
