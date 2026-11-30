# Episode 2 — context window, temperature and hallucination

The toy predictor from Episode 1, with three dials added: a context window you
can resize, sampling with temperature, and an output limit. Each demo makes one
classic LLM failure happen on purpose.

No API key, no account and no paid service is needed for this episode.
(From Episode 3 the series calls real models. From Episode 4 every episode also
runs on a free local model through Ollama; each README will say how.)

## Run it

Needs Python 3.11 or newer. Recorded and tested with Python 3.13.

```
cd code/ep02
python broken_example.py       # the hook: fails with NameError, on purpose
python demo_temperature.py     # one prompt, three temperatures, three runs each
python demo_context.py         # context window of 1, 2 and 4 tokens
python demo_hallucination.py   # counts invented function names
python demo_limits.py          # output limit and knowledge cutoff
```

## Tests

```
pip install -r requirements.txt
python -m pytest -q
```

## Files

| File | What it is |
|---|---|
| `corpus.py`, `tokenizer.py` | Unchanged from Episode 1 |
| `ngram.py` | Predictor with an adjustable context window |
| `sampling.py` | `apply_temperature`, `sample`, `pick` |
| `generate.py` | `load_model` and `generate` with all three dials |
| `demo_*.py` | The four terminal demos shown in the video |
| `broken_example.py` | Two lines that call a function that does not exist |
| `test_ep02.py` | Nine tests |

## What changed since Episode 1

- `predictor.py` is replaced by `ngram.py`: the model can now look at up to four
  previous tokens instead of exactly one.
- Choosing the next token moved into `sampling.py` and is no longer always the
  most likely one.
- Generation takes `max_tokens`, `context_size`, `temperature` and `seed`.

## Notes

- Every demo passes a fixed `seed`, so the output matches the video. Python's
  `random.Random` gives the same sequence for the same seed on the versions
  listed above; on other versions the samples may differ while the behaviour
  stays the same.
- When the model has never seen the current context it falls back to a shorter
  one, down to plain token frequency. It therefore always produces a forecast,
  even for words it has never seen. That is deliberate: it is the toy version of
  a model answering confidently past its knowledge.
