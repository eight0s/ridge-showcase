# RIDGE

### Most trading bots show you a backtest. RIDGE shows you why it doesn't believe its own.

**ML-first quantitative research and risk-management system for XAU/USD** — built to answer one question honestly: *is this an edge, or curve-fitting with extra steps?*

| | |
|---|---|
| **15 strategy ideas** evaluated | **0 qualified** — and the system said so |
| **18 years** of M5 gold data (2007–2024) | Every result vs **random-entry controls** |
| **5,266 tests** passing | **No live performance claimed** |

*Showcase only: production code, data, and parameters are private.*

## Why this exists

Anyone can manufacture a beautiful equity curve by testing enough ideas on enough history. RIDGE is engineered against that:

- **Pre-registered evaluations** — pass bars fixed before results are seen. No tweaking after.
- **Controls or it didn't happen** — beat random baselines, survive walk-forward purge/embargo and stress tests, or get rejected.
- **Negative results are results** — 15 ideas failed the bar; the register recorded it instead of lowering the bar. A system that can't say "no" is a random number generator with a dashboard.
- **ML-first** — models choose long / short / flat; rule strategies are just baselines a model must beat.
- **Risk gate with veto** — independent risk layer between any proposal and execution. Missing inputs fail closed.

## Architecture

```
market data → features → ML model (long/short/flat) → simulator
            → independent risk gate → execution → monitoring
walk-forward evaluation + stress tests + experiment registry throughout
```

Python · ML modelling · backtesting infrastructure · Tailscale-secured remote ops

## Snippets

Simplified examples of the engineering principles (not production code):

- `snippets/purged_split.py` — leakage-safe walk-forward splitting with purge/embargo
- `snippets/risk_gate.py` — independent risk approval/rejection, fail-closed
- `snippets/experiment_manifest.py` — deterministic experiment identity and reproducibility hashes
