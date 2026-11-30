"""Demo 4: the output limit and the knowledge cutoff. Run: python demo_limits.py"""

from corpus import load_corpus
from generate import generate, load_model
from tokenizer import tokenize


def main() -> None:
    counts = load_model()
    print("--- output limit: 12 tokens ---")
    print(generate(counts, "def", max_tokens=12, context_size=4, temperature=0.7, seed=3))
    print("\n--- a word from after training: 'refund' ---")
    seen = " refund" in set(tokenize(load_corpus()))
    print(f"'refund' appears in the training text: {seen}")
    print(generate(counts, "def refund(", max_tokens=14, temperature=0.7, seed=1))


if __name__ == "__main__":
    main()
