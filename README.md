# shortest-path-blitz

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/luichengshuo-bit/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/luichengshuo-bit/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A lightning-fast, memory-efficient single-source shortest path solver engineered in Python 3 for high-throughput competitive graph benchmarks.

## What It Does
Computes exact shortest path distances between specified `(s, t)` pairs on directed weighted graphs (with support for non-negative weights, parallel edges, self-loops, disconnected components, and large coordinate ranges).

## Algorithm Summary
1. **Adjacency Lists**: Flattened parallel arrays (`head`, `to`, `weight`, `nxt`) to maximize CPU cache locality and avoid Python object overhead.
2. **Query Grouping**: Groups queries by source node $s$ to amortize shortest-path traversals.
3. **Adaptive Shortest-Path Engine**:
   - **Dial's Bucket Algorithm**: Automatically selected when maximum edge weight $\le 8$ (`max_w <= 8`), executing in $O(M + N \cdot W)$ time without heap overhead.
   - **Binary Heap Dijkstra**: Standard $O(M \log N)$ priority queue Dijkstra for larger edge weights.
4. **Early Stopping**: Halts the Dijkstra/Dial traversal the exact moment all query targets for the current source have been settled.

## How to Run

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=t2wmw3mn&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
