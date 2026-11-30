"""Tests for Episode 1. Run: python -m pytest -q"""

from corpus import corpus_is_unchanged, load_corpus
from predictor import generate, next_token_probs, top, train
from tokenizer import tokenize


def test_tokens_join_back_to_the_text():
    text = load_corpus()
    assert "".join(tokenize(text)) == text


def test_identifiers_are_cut_into_pieces():
    assert tokenize("parse_amount") == ["parse", "_", "amount"]
    assert tokenize("ValueError") == ["Value", "Error"]


def test_leading_space_stays_with_the_word():
    assert tokenize("return total") == ["return", " total"]


def test_corpus_matches_the_recording():
    assert corpus_is_unchanged(load_corpus())


def test_probabilities_add_up_to_one():
    counts = train(tokenize(load_corpus()))
    assert abs(sum(next_token_probs(counts, "def").values()) - 1) < 1e-9


def test_counts_follow_the_training_text():
    counts = train(["a", "b", "a", "c", "a", "b"])
    assert next_token_probs(counts, "a") == {"b": 2 / 3, "c": 1 / 3}
    assert top(next_token_probs(counts, "a"), 1) == [("b", 2 / 3)]


def test_generation_is_repeatable_and_starts_with_the_prompt():
    counts = train(tokenize(load_corpus()))
    first = generate(counts, "def", 20)
    assert first == generate(counts, "def", 20)
    assert first[0] == "def" and len(first) == 21


def test_unknown_token_stops_generation():
    counts = train(["a", "b"])
    assert generate(counts, "zzz", 5) == ["zzz"]
