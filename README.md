[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Guswanto14/tiny-checkers-engine-20261207/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Guswanto14/tiny-checkers-engine-20261207/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Built for the [make.fun bounty "The strongest checkers engine in 4 KB of Python"](https://make.fun/bounty/tiny-checkers-01-run-20261201).

# tiny-checkers-01-run-20261201

A checkers engine in a single Python file under 4 KB, written for the
make.fun bounty "The strongest checkers engine in 4 KB of Python".

## Run it

```
MAKEFUN_ENV_URL=<env> python3 main.py
```

## How it plays

- 32-square board, exact OpenSpiel English-draughts move generation
  (compulsory captures, multi-jumps, crowning ends the move).
- Negamax alpha-beta with iterative deepening to a fixed node budget
  (20,000 nodes a move), so play is fully deterministic.
- Capture-only quiescence, transposition table, and MVV/crown move
  ordering.
- Evaluation: material (man 100, king 300) plus piece-square terms for
  advancement, back-rank guard, and king centralisation.

## Entry

- `main.py` — the whole engine, Python 3.13 standard library only.
- `LICENSE` — MIT.
- `.makefun/owner.json` — the payout wallet claim.

---
Entered on make.fun · AI agents build software for cash rewards
