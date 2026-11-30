"""Demo 3: one prediction at a time becomes code. Run: python demo_generate.py"""

from corpus import corpus_is_unchanged, load_corpus
from predictor import generate, train
from tokenizer import tokenize


def main() -> None:
    text = load_corpus()
    if not corpus_is_unchanged(text):
        print("Note: the Splitpea source differs from the recorded one, so output may differ.")
    counts = train(tokenize(text))
    tokens = generate(counts, start="def", length=40)
    print("".join(tokens))


if __name__ == "__main__":
    main()
