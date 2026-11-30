# Ironloop: Agentic AI, Zero to Production

Code for the Ironloop video series. Across the playlist we build **Debu**, a coding agent, from scratch, and let it practise on **Splitpea**, a small expense-splitting tool with bugs planted in it on purpose.

## What is here

| Folder | What it is |
|---|---|
| `code/ep01/` | Episode 1, "Your AI Coder Is Just Guessing the Next Word": a next-token predictor in pure Python |
| `code/ep02/` | Episode 2, "Why Your AI Invents Functions That Don't Exist": sampling, temperature, the context window and hallucination, on the same toy model |
| `code/shared/splitpea/` | Splitpea, the practice repository every episode works on |

Each episode folder has its own `README.md` with the exact commands to run. Episodes 1 and 2 need only Python 3.11 or newer: no API key, no account and nothing to install.

## Please do not fix Splitpea's bugs

The bugs in `code/shared/splitpea/src/` are deliberate, and the demos in Episodes 1 and 2 depend on that source staying exactly as it is. Later in the series the agent fixes them, on a copy.

## Licence

MIT. See `LICENSE`.
