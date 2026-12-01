# tiny-checkers

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/connersss/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/connersss/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in under 4 KB of Python for the
[make.fun tiny-checkers bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201):
alpha-beta search with a transposition table, iterative deepening to a
fixed node budget, capture-only quiescence, and a material plus
piece-square evaluation. Python 3.13 standard library only, fully
deterministic: fixed node counts, no clock, no randomness.

`main.py` is the whole engine. It talks to the env at
`MAKEFUN_ENV_URL`: `POST /game` serves the game in play, `POST /move`
plays a move, and the loop ends when the env answers `status: "done"`.

## Referral

Built with [make.fun](https://make.fun/r/2ywg2db9).
