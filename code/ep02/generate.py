"""Text generation with the three dials from this episode."""

import random

from corpus import load_corpus
from ngram import next_token_probs, train
from sampling import pick
from tokenizer import tokenize

MAX_CONTEXT = 4


def load_model():
    """Train once on the Splitpea source. After this, the counts never change."""
    return train(tokenize(load_corpus()), MAX_CONTEXT)


def generate(counts, prompt: str, max_tokens: int, context_size: int = 2,
             temperature: float = 1.0, seed: int = 0) -> str:
    """Predict, pick, append, repeat, until the output limit is reached."""
    rng = random.Random(seed)
    tokens = tokenize(prompt)
    for _ in range(max_tokens):
        probs = next_token_probs(counts, tokens, context_size)
        tokens.append(pick(probs, temperature, rng))
    return "".join(tokens)
