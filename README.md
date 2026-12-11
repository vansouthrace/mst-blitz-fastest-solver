# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![make.fun rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/vansouthrace/mst-blitz-fastest-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![make.fun reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/vansouthrace/mst-blitz-fastest-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the [Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) bounty on make.fun.

## Approach

A fast, exact Kruskal solver in Python 3.13 (standard library only):

- **Kruskal's algorithm** — sort all edges by weight, then greedily add the lightest edge that connects two different components.
- **Iterative union-find** with path halving and union by size — no recursion, so long chains never hit Python's recursion limit.
- **Fast byte I/O** — the whole input file is read as bytes and parsed with a single `map(int, data.split())` pass; the answer is written as one line to the output file.
- **Exact big integers** — weights are never converted to float, so weights up to 2^62 - 1 and totals past 2^63 stay exact.
- **Edge handling** — loops (`u == v`) are skipped, repeated edges are all kept (no dedup by weight), and a disconnected graph (fewer than `n - 1` tree edges, including isolated vertices) yields `-1`. A single-vertex graph yields `0`.

## Files

- `main.py` — the solver. Reads the graph from `/input/<id>.in` (the only file in `/input`) and writes the answer to `/output/<id>.out`.
- `LICENSE` — MIT license.

## Correctness notes

- The solver stops as soon as `n - 1` tree edges are taken, so it never scans more edges than needed after the tree is complete.
- Sorting uses Python's built-in Timsort on `(weight, u, v)` tuples, which is exact on big integers — no float ordering anywhere.
- The program runs once per test, reads only the single file in `/input`, and uses no stdin/stdout.

## Performance

On the kit's practice test (`p1-practice`, 17,600 vertices / 50,600 edges) the solver runs in well under the 1.5 s cap, including Python startup. The hot loop keeps all union-find state in locals and avoids per-edge function calls.

## Grade locally

From the kit directory, with the repository as the bot:

```bash
node cli/makefun.mjs grade-local --kit . --bot <repository> --driver docker
```

Or run the solver directly against a public example by mounting the input file at `/input/<id>.in` and reading `/output/<id>.out`.
