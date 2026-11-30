"""A next-token predictor with an adjustable context window."""

from collections import Counter, defaultdict


def train(tokens: list[str], max_context: int) -> dict[tuple, Counter]:
    """Count what follows every run of 0 to max_context tokens."""
    counts = defaultdict(Counter)
    for size in range(max_context + 1):
        for i in range(size, len(tokens)):
            context = tuple(tokens[i - size:i])
            counts[context][tokens[i]] += 1
    return counts


def next_token_probs(counts, tokens: list[str], context_size: int) -> dict[str, float]:
    """Predict from the last context_size tokens. Anything older is invisible."""
    window = tokens[-context_size:]
    while tuple(window) not in counts:
        window = window[1:]
    followers = counts[tuple(window)]
    total = sum(followers.values())
    return {tok: n / total for tok, n in followers.items()}
