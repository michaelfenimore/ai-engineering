# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A personal, hands-on 8-week AI engineering curriculum (Python → ML → LLMs/GenAI → RAG → agents/MCP → production), with an emphasis on healthcare use cases. It is a learning repo, not an application: there is no build system, test suite, linter or package config yet (`requirements.txt` is empty).

## Layout

- `week-NN-<topic>/` holds each week's lesson scripts. Only `week-01-python/` has content so far; weeks 02-08 are `.gitkeep` placeholders.
- `projects/` holds three planned capstone projects (`healthcare-ai-platform`, `healthcare-predictive-analytics`, `medical-education-assistant`), all empty placeholders.
- `notes/` is for study notes.
- Each week folder has a `README.md` with objectives, technologies and assessment status (mostly "Pending" placeholders).

## Python Coding Standards

- **Money uses `Decimal`:** For money, currency, accounting, tax, pricing and billing calculations (including token-cost estimates), use `decimal.Decimal`, never `float`.
- **Everything else uses `float`:** For non-monetary numbers (ML metrics, probabilities, percentages, statistics, measurements, model weights, progress calculations), use `float`. Do not use `Decimal` there.
- **String initialization:** Always create `Decimal` values from strings (`Decimal('0.10')`), never from floats (`Decimal(0.10)`), to avoid binary floating-point error.
- **Boundaries:** Don't mix the two in one expression. Convert a float to `Decimal` through `Decimal(str(x))` only when a non-monetary value (for example a tax rate computed by a model) feeds into a money calculation.

## Running code

Scripts are standalone, with no shared package. Run them from the repo root or the week folder:

```bash
source .venv/bin/activate        # venv is local and gitignored
python week-01-python/challenge_01.py
```

Dependencies go in the root `requirements.txt` (`pip install -r requirements.txt`). API keys belong in a local `.env`, which is gitignored; `.env.example` is the tracked template.

## Conventions specific to this repo

- Scripts are standalone lesson exercises that run top-to-bottom at import time (no `main()` or `__main__` guard). Importing one executes it, including its prints. That is why `challenge_01.py` re-defines its cost helper instead of importing `calculate_cost` from `functions.py`.
- Round money with `Decimal.quantize(Decimal("0.01"))` (or `:.Nf` formatting, which uses round-half-even) rather than `round()` on floats.
- Code uses type hints on variables and function signatures.
- Token pricing is expressed as dollars **per million tokens**. The cost formula is `Decimal(tokens) / 1_000_000 * price_per_million` (prices are `Decimal`), and it appears in `functions.py`, `challenge_01.py` and, inline, `token_costs.py`. Keep the three in sync if the formula changes.
- `.gitignore` ignores `.env.*` but keeps `.env.example` and `.env.*.example` tracked.
- `TerminalCommands.rtf` at the repo root is a personal scratch file. Leave it untracked and don't commit it.
