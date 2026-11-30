"""Choosing the next token: always the favourite, or a weighted roll of the dice."""

import random


def apply_temperature(probs: dict[str, float], temperature: float) -> dict[str, float]:
    """Reshape a forecast. Below 1 sharpens it, above 1 flattens it."""
    weights = {tok: p ** (1 / temperature) for tok, p in probs.items()}
    total = sum(weights.values())
    return {tok: w / total for tok, w in weights.items()}


def sample(probs: dict[str, float], rng: random.Random) -> str:
    """Pick one token at random, in proportion to its probability."""
    tokens = sorted(probs)
    return rng.choices(tokens, weights=[probs[tok] for tok in tokens])[0]


def pick(probs: dict[str, float], temperature: float, rng: random.Random) -> str:
    """Temperature zero means no dice: always take the most likely token."""
    if temperature == 0:
        return min(probs, key=lambda tok: (-probs[tok], tok))
    return sample(apply_temperature(probs, temperature), rng)
