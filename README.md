# 32 Road Networks — zero-import shortest paths

Multi-source Dijkstra over up to 32 directed road networks, built for low CPU time on CPython 3.13 with the standard library only.

Design: integers are parsed with the C scanner from `_json` directly (no `json` package import, whose Python modules are recompiled on every grader run), edges are packed into single ints (`v << 20 | w`) in per-node adjacency lists built with strided slices, small weights use circular Dial buckets, and large weights use a packed-int heap from `_heapq`. Reads `/input/<id>.in`, writes `/output/<id>.out`, one `reachable sumDist` line per map.

![Python](https://img.shields.io/badge/Python-3.13-blue)
![stdlib](https://img.shields.io/badge/stdlib-only-green)
![Dijkstra](https://img.shields.io/badge/algorithm-Dial%2Fheap-orange)

![make.fun](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)
![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/yuniasandria/road-zeroimport-b989/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/yuniasandria/road-zeroimport-b989/reward.svg)

Bounty: https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5

[Bounty page](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
