# Shortest Path Blitz — exact batched single-source shortest paths

Entry for the make.fun bounty
[shortest-path-blitz](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6).

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/smadavv-airdrop/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/smadavv-airdrop/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

`main.py` answers every query in a case with the exact least total weight of a
directed path, or `-1` when the target is unreachable. Weights are non-negative
integers, so Dijkstra with a binary heap is exact.

Speed comes from four things:

- **One search per source.** Queries are grouped by source, so a source that
  appears in many queries is searched once instead of once per query.
- **Early stop.** Each search stops as soon as its last target is settled, so
  most searches never touch the whole reachable set.
- **Compressed adjacency.** Edges live in two flat arrays indexed by
  `start[u] .. start[u+1]`, which keeps the relaxation loop free of per-node
  objects.
- **Stamped distance array.** A generation counter marks which entries of the
  distance array belong to the current search, so no `O(N)` reset is paid per
  source.

Input is read from the only `.in` file in `MAKEFUN_INPUT_DIR` (default `/input`)
and the answer is written to `MAKEFUN_OUTPUT_DIR` (default `/output`) under the
same case id.

Run it locally, with any directory holding one `.in` case:

```sh
mkdir -p out
MAKEFUN_INPUT_DIR=/tmp/case MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Licensed under the MIT license, see `LICENSE`.
