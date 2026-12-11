[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/lboge2-afk/mst-blitz-20261212/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/lboge2-afk/mst-blitz-20261212/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# MST Blitz

A fast exact minimum spanning tree solver in Python 3.13 (standard library only), built for the [make.fun Minimum Spanning Tree Blitz bounty](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

It reads one undirected weighted graph from `/input/<id>.in` and writes the total weight of its minimum spanning tree (or `-1` when the graph is not connected) to `/output/<id>.out`.

## How it works

Kruskal's algorithm with an index sort, an iterative union-find (path halving, union by size with negated sizes), a fast C-level JSON-scanner parse, and a connectivity precheck for isolated vertices. Exact Python integers throughout — no floating point, so weights up to 2^62 and answers past 2^63 stay exact.

## Run

```sh
python3 main.py
```

The program reads the graph from `/input/<id>.in` (or `$MAKEFUN_INPUT_DIR`) and writes the answer to `/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR`).
