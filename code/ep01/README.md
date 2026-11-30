# Episode 1 — a next-token predictor in pure Python

A toy "language model" trained on the source code of Splitpea, the practice
project in `code/shared/splitpea/`. It shows the one thing every LLM does:
forecast the next token, append it, repeat.

No API key, no account and no paid service is needed for this episode.
(From Episode 3 the series calls real models. From Episode 4 every episode also
runs on a free local model through Ollama; each README will say how.)

## Run it

Needs Python 3.11 or newer. Recorded and tested with Python 3.13.

```
cd code/ep01
python demo_tokens.py      # text -> tokens
python demo_predict.py     # the forecast after one token
python demo_generate.py    # predict, append, repeat
```

`demo_predict.py` takes an optional token, in quotes, with its leading space:
`python demo_predict.py " return"`.

## Tests

```
pip install -r requirements.txt
python -m pytest -q
```

## Files

| File | What it is |
|---|---|
| `corpus.py` | Loads the Splitpea source as one string and checks it is the recorded version |
| `tokenizer.py` | Rule-based tokenizer: text in, list of tokens out, lossless |
| `predictor.py` | `train`, `next_token_probs`, `top`, `generate` |
| `demo_*.py` | The three terminal demos shown in the video |
| `test_ep01.py` | Eight tests |

## Notes

- Output is fully repeatable: there is no randomness in this episode.
- The demos read `code/shared/splitpea/src/splitpea/*.py`. Those files contain
  deliberate bugs. Do not fix them by hand: the agent fixes them from Episode 8,
  and changing them changes the output of this episode.
- This is a teaching toy, not a small LLM. It counts pairs of tokens. Real models
  compute their forecast with a neural network; the input and output are the same
  kind of thing.
