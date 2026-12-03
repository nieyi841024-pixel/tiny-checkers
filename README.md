[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/nieyi841024-pixel/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/nieyi841024-pixel/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# tiny-checkers

A checkers engine in 4,093 bytes of Python (stdlib only) for the Make.fun
bounty **"The strongest checkers engine in 4 KB of Python"**
($250, 10 places, ends 2026-12-08 12:00 CST).

## How it plays

- **Board:** 32-square bitboards (one int per side, one for kings).
  Moves are packed ints (5 bits per square), so move generation allocates
  almost nothing.
- **Search:** alpha-beta with a transposition table, killer moves and a
  history heuristic, capture quiescence, and iterative deepening to a
  fixed **15,000-node** budget per iteration (depth 2–12). Fully
  deterministic: fixed node count, never a clock, no randomness.
- **Evaluation:** material (man 100, king 130) + piece-square tables
  (advance, centre, edge, back-rank guard, king centrality) + a
  trade-when-ahead term. Same shape as the house ladder's own eval.
- **Rules:** 8×8 English draughts (OpenSpiel): compulsory captures,
  multi-jumps, crowning ends the move, 40 quiet plies / 400 plies draws.
  Talks to the env at `MAKEFUN_ENV_URL` (`POST /game`, `/move`, `/resign`).

## Measured locally (practice trial-0, kit's own env + scorer)

| version | Elo | W–D–L | think |
|---|---|---|---|
| final (this file, LIM 15000) | 1149 | 2–17–5 | 216 s / 360 s |
| same engine, LIM 20000 | 1150 | 4–14–6 | 329 s / 360 s |

It draws the house depth-8 (1235) and nodes-32k (1285) levels and beats
depth-6 (1087); the house baseline proxy (checkers-lite port, depth 7)
measured 897 on the same trial. Elo varies ±~80 between trials (fresh
house seed each run), so the 15000-node cap was chosen: same Elo as
20000, but ~110 s of clock margin instead of ~30 s.

## Grade it locally

Download the kit (`curl https://make.fun/c/tiny-checkers-01-run-20261201/kit`)
and run `makefun grade-local --kit . --bot <this repo> --driver docker`.
`main.py` is 4,093 bytes (limit 4,096); the whole repo is under 8,192.
