"""Demo 2: the forecast for the next token. Run: python demo_predict.py"""

import sys

from corpus import load_corpus
from predictor import next_token_probs, top, train
from tokenizer import show, tokenize


def main(token: str = " import") -> None:
    counts = train(tokenize(load_corpus()))
    probs = next_token_probs(counts, token)
    print(f"After {show(token)!r} the model has seen {len(probs)} different tokens.")
    for candidate, p in top(probs, 5):
        print(f"{show(candidate):<10} {p:6.1%}  {'#' * round(p * 40)}")
    learned = sum(len(followers) for followers in counts.values())
    print(f"Numbers learned in training: {learned}")


if __name__ == "__main__":
    main(*sys.argv[1:2])
