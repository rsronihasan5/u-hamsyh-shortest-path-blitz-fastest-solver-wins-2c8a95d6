# Shortest Path Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?ref=p48a8h6x)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rsronihasan5/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rank.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?ref=p48a8h6x)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rsronihasan5/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/reward.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?ref=p48a8h6x)

Entry for the [make.fun bounty "Shortest Path Blitz: Fastest Solver Wins"](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?ref=p48a8h6x) — $2 prize pool (1st $1.00 / 2nd $0.60 / 3rd $0.40), deadline Dec 12, 2026. A metric code bounty: fastest CPU time among entries passing all hidden tests.

## What it does

`main.py` (Python 3.13, standard library only) reads one case from
`/input/<id>.in` and writes its answers to `/output/<id>.out`.
File I/O only — stdin is closed in grading and stdout is not read.

Input: `N M Q`, then `M` directed edges `u v w` (weights 0 to 10^12,
self-loops, parallel edges and zero-weight cycles allowed), then `Q`
queries `s t`. Output: one exact integer per query, in input order —
the least total weight from `s` to `t`, or `-1` if unreachable
(`s == t` is `0`). Answers can pass 2^53, so exact Python ints
throughout, never floats.

## Design (built for least CPU time)

- **Dijkstra once per distinct source** (heapq), queries grouped by
  source, each run stopping as soon as that source's targets are all
  settled — never a search per query, never past the last target asked.
- **Repeated (s, t) pairs cached** per source.
- **C-level parse**: one read, one split, ints consumed with
  `islice(zip(...))`.
- **No fresh N-sized list per source**: a single distance array plus a
  generation-stamp array, so a many-sources test pays no O(N) reset.
- **M == 0 fast path**: no adjacency, no search; `s == t` is `0`,
  else `-1`.

## Results (local, Python 3.12)

All 4 public examples byte-equal to the reference outputs:

| case | cap | wall (median of 7) |
| --- | --- | --- |
| ex1-brief | 1000 ms | 0.030 s |
| ex2-edges | 1000 ms | 0.029 s |
| ex3-single | 1000 ms | 0.028 s |
| p1-practice | 1600 ms | 0.128 s |

Also verified against an independent brute-force Dijkstra on 50 random
small graphs (zero weights, parallel edges, self-loops, weights up to
10^12): all match. The uid-65534 gate passes: run as uid 65534 on a
fresh output dir and on a populated output dir both exit 0 with
byte-identical outputs, byte-equal to the reference.

## Run it

```sh
python3 main.py
```

Reads the single case in `/input/` and writes `/output/<id>.out`.
