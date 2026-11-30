"""Tests for Episode 2. Run: python -m pytest -q"""

import random

from corpus import corpus_is_unchanged, load_corpus
from generate import generate, load_model
from ngram import next_token_probs, train
from sampling import apply_temperature, pick, sample

FORECAST = {"a": 0.5, "b": 0.3, "c": 0.2}


def test_corpus_matches_the_recording():
    assert corpus_is_unchanged(load_corpus())


def test_temperature_one_changes_nothing():
    shaped = apply_temperature(FORECAST, 1.0)
    assert all(abs(shaped[tok] - FORECAST[tok]) < 1e-9 for tok in FORECAST)


def test_low_temperature_sharpens_and_high_flattens():
    assert apply_temperature(FORECAST, 0.3)["a"] > 0.5
    assert apply_temperature(FORECAST, 2.0)["a"] < 0.5


def test_reshaped_forecast_still_adds_up_to_one():
    for temperature in (0.1, 0.7, 1.5, 3.0):
        assert abs(sum(apply_temperature(FORECAST, temperature).values()) - 1) < 1e-9


def test_temperature_zero_always_takes_the_favourite():
    rng = random.Random(0)
    assert {pick(FORECAST, 0, rng) for _ in range(50)} == {"a"}


def test_sampling_follows_the_probabilities():
    rng = random.Random(1)
    draws = [sample(FORECAST, rng) for _ in range(5000)]
    assert abs(draws.count("a") / 5000 - 0.5) < 0.03
    assert abs(draws.count("c") / 5000 - 0.2) < 0.03


def test_tokens_outside_the_window_are_ignored():
    counts = train(["x", "a", "b", "y", "a", "c"], max_context=2)
    with_x = next_token_probs(counts, ["x", "a"], context_size=1)
    with_y = next_token_probs(counts, ["y", "a"], context_size=1)
    assert with_x == with_y == {"b": 0.5, "c": 0.5}
    assert next_token_probs(counts, ["x", "a"], context_size=2) == {"b": 1.0}


def test_unseen_context_still_gets_a_confident_forecast():
    counts = train(["a", "b", "a", "b"], max_context=2)
    probs = next_token_probs(counts, ["never-seen"], context_size=2)
    assert abs(sum(probs.values()) - 1) < 1e-9


def test_same_seed_same_output_and_zero_limit_adds_nothing():
    counts = load_model()
    first = generate(counts, "def", max_tokens=12, temperature=0.7, seed=5)
    assert first == generate(counts, "def", max_tokens=12, temperature=0.7, seed=5)
    assert first.startswith("def")
    assert generate(counts, "def", max_tokens=0) == "def"
