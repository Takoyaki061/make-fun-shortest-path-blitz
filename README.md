# Shortest Path Blitz — Fastest Solver

[![make.fun](https://make.fun/badge.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Exact single-source shortest-path solver for the make.fun bounty
"Shortest Path Blitz: Fastest Solver Wins".

`main.py` (Python 3.13, stdlib only, no network) reads one case from
`/input/<id>.in` and writes its answers to `/output/<id>.out`:

- First line `N M Q`; `M` directed edges `u v w`; `Q` queries `s t`.
- Each answer line is the least total weight of a directed path `s → t`,
  or `-1` if unreachable; `s == t` is `0`. Exact integers (no floats).

Method: Dijkstra with a binary heap, run once per distinct query source,
stopping as soon as every target asked from that source is settled.
Queries are grouped by source, then by target, so repeated pairs are
answered from one search. Distances live in one list reset only over
nodes the search actually touched, so many-source cases pay no O(N)
re-initialisation per source. Input is parsed in one bulk `split`/`map`.

Local results: all 4 public examples pass; 300 random small cases match
a brute-force reference; near-bound synthetic cases run in ~0.12–0.40 s
wall time on this machine (caps are 0.6–1.65 s on the graders).
