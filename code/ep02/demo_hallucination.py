"""Demo 3: count the functions the model calls that do not exist.

Run: python demo_hallucination.py
"""

import re
from collections import Counter

from corpus import load_corpus
from generate import generate, load_model

CALL = re.compile(r"\b([a-z]+(?:_[a-z]+)+)\(")
RUNS = 200


def real_function_names() -> set[str]:
    """Every snake_case name that is defined or called in the real project."""
    return set(CALL.findall(load_corpus()))


def count_invented(counts, real: set[str], context_size: int) -> tuple[int, Counter]:
    """Generate RUNS snippets and collect every function name that is not real."""
    invented = Counter()
    written = 0
    for seed in range(RUNS):
        text = generate(counts, "def", max_tokens=40, context_size=context_size,
                        temperature=1.0, seed=seed)
        for name in CALL.findall(text):
            written += 1
            if name not in real:
                invented[name] += 1
    return written, invented


def main() -> None:
    counts = load_model()
    real = real_function_names()
    for context_size in (1, 2):
        written, invented = count_invented(counts, real, context_size)
        fake = sum(invented.values())
        print(f"context window {context_size}: {written} function names written, "
              f"{fake} ({fake / written:.0%}) do not exist")
        for name, n in invented.most_common(4):
            print(f"    {name}()  x{n}")


if __name__ == "__main__":
    main()
