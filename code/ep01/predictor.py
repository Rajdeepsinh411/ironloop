"""A next-token predictor that looks at one token: the previous one."""

from collections import Counter, defaultdict


def train(tokens: list[str]) -> dict[str, Counter]:
    """Count, for every token, which tokens come right after it."""
    counts = defaultdict(Counter)
    for current, following in zip(tokens, tokens[1:]):
        counts[current][following] += 1
    return counts


def next_token_probs(counts: dict[str, Counter], token: str) -> dict[str, float]:
    """Turn the counts after one token into probabilities that add up to 1."""
    followers = counts.get(token, Counter())
    total = sum(followers.values())
    return {tok: n / total for tok, n in followers.items()}


def top(probs: dict[str, float], k: int) -> list[tuple[str, float]]:
    """The k most likely tokens, most likely first. Ties go in alphabetical order."""
    return sorted(probs.items(), key=lambda item: (-item[1], item[0]))[:k]


def generate(counts: dict[str, Counter], start: str, length: int) -> list[str]:
    """Predict, append, repeat. Each new token becomes the next input."""
    tokens = [start]
    for _ in range(length):
        probs = next_token_probs(counts, tokens[-1])
        if not probs:
            break
        best_token, _ = top(probs, 1)[0]
        tokens.append(best_token)
    return tokens
