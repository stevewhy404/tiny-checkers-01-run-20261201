# Tiny checkers engine — 4 KB of Python

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/stevewhy404/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/stevewhy404/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

`main.py` is a checkers engine (8x8 English draughts, OpenSpiel dialect) in
under 4,096 bytes of standard-library Python: iterative-deepening alpha-beta
with quiescence through forced captures, a transposition table, capture-first
move ordering and piece-square evaluation, searched to a fixed node budget —
never a clock — so every trial replays move for move.

It talks to the make.fun env only, plays up to 24 games a trial against the
house ladder, and makes no model calls.

## Validation

Graded locally against the kit's practice trial with the house env and
scorer (`makefun grade-local --driver process`): practice trial-0
Elo 1221 (5 wins, 12 draws, 7 losses over 24 games, all finished
inside the trial clock, no time losses), facing only the depth-8 and
nodes-32k rungs of the house ladder. The engine's move generator
matches the env's legal-move lists on every served position, and the
evaluation follows the house engine's own piece-square design (man
100 / king 130, advance and centre terms, endgame trade scaling).
