# code/shared — the practice project every episode works on

## splitpea/

Splitpea is a small, fictional command-line tool for splitting shared household
expenses. It is the repository that Debu, the coding agent built in this
series, reads, tests and repairs.

It is deliberately imperfect:

- **20 seeded bugs** in `src/splitpea/`. Each one contradicts the docstring of
  the function it lives in, so "correct" is always defined in the code itself.
- **A missing feature**: uneven (weighted) splits.
- **Messy documentation**: the README is out of date in places.

### What ships when

| Part | Ships with | Why then |
|---|---|---|
| `src/splitpea/*.py` (with all 20 bugs) | Episode 1 | Episodes 1–2 train a toy model on this text |
| `tests/` (one failing test per bug, plus passing tests) | Episode 7 | First `run_tests` tool |
| `issues/` (bug reports and the feature request, as text files) | Episode 6 | Structured output from a bug report |
| `vendor_docs/` (documentation of a fictional dependency) | Episode 15 | RAG over library docs |
| `make_history.py` (rebuilds an identical git history) | Episode 22 | Git inside the workspace |
| Attack fixtures (malicious README, comment, issue, dependency) | Episode 33 | Prompt injection, kept in a separate folder |

### The frozen-source rule

The files in `src/splitpea/` do not change after Episode 1. Later episodes add
folders next to them. `code/ep01/corpus.py` holds a SHA-256 of the source text
and the demos warn if it differs, because Episodes 1–2 produce different output
on different text.

Do not fix the bugs by hand. From Episode 8 the agent works on a throwaway copy,
never on this folder.
