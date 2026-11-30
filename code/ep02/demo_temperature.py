"""Demo 1: one prompt, three temperatures, three runs each.

Run: python demo_temperature.py
"""

from generate import generate, load_model
from ngram import next_token_probs
from sampling import apply_temperature
from tokenizer import show, tokenize

PROMPT = "def"
SEEDS = (4, 5, 8)


def show_forecast(counts, temperature: float) -> None:
    """Print the top of the forecast after ' import' at one temperature."""
    probs = next_token_probs(counts, tokenize("from splitpea.dates import"), 1)
    shaped = apply_temperature(probs, temperature)
    best = sorted(shaped.items(), key=lambda item: (-item[1], item[0]))[:4]
    row = "  ".join(f"{show(tok)} {p:.0%}" for tok, p in best)
    print(f"temperature {temperature}: {row}")


def main() -> None:
    counts = load_model()
    for temperature in (0.3, 1.0, 2.0):
        show_forecast(counts, temperature)
    for temperature in (0, 0.7, 1.5):
        print(f"\n--- temperature {temperature} ---")
        for run, seed in enumerate(SEEDS, start=1):
            text = generate(counts, PROMPT, max_tokens=16, temperature=temperature, seed=seed)
            print(f"run {run}: " + text.replace("\n", "⏎"))


if __name__ == "__main__":
    main()
