#!/usr/bin/env python3
"""Shortest Path Blitz: fastest exact Dijkstra solver.

Reads one case from /input/<id>.in, writes answers to /output/<id>.out.
File I/O only: stdin is closed in grading and stdout is not read.

Design: Dijkstra (heapq) once per distinct source, queries grouped by
source, each run stopping as soon as that source's targets are all
settled. Repeated (s, t) pairs are answered from a per-source cache.
Exact Python ints throughout (answers can pass 2**53); no floats.

Speed notes (scoring is least CPU time among entries passing all tests):
- C-level parse: one read, one split, ints consumed with islice(zip()).
- No fresh N-sized list per source: a single dist array plus a
  generation-stamp array, so a many-sources test pays no O(N) reset.
- M == 0 fast path: no adjacency, no search; s == t is 0, else -1.
- Heap loop with bound locals; early stop at the last settled target.
"""

import os
import sys
from heapq import heappop, heappush
from itertools import islice

INF = 1 << 62


def solve(in_path, out_path):
    with open(in_path, "rb") as f:
        data = f.read()
    it = iter(map(int, data.split()))
    n = next(it)
    m = next(it)
    q = next(it)

    # Group query indices by source, then by target (dedupe repeats).
    # NOTE: input order is header, then M edge triples, then Q query
    # pairs -- edges must be consumed from the iterator first.
    if m == 0:
        adj = None
    else:
        adj = [[] for _ in range(n)]
        for u, v, w in islice(zip(it, it, it), m):
            adj[u].append((v, w))

    by_source = {}
    for qi, (s, t) in enumerate(islice(zip(it, it), q)):
        by_source.setdefault(s, {}).setdefault(t, []).append(qi)

    ans = [-1] * q

    if m == 0:
        # No edges: only s == t is reachable, at distance 0.
        for s, targets in by_source.items():
            if s in targets:
                for qi in targets[s]:
                    ans[qi] = 0
    else:
        dist = [0] * n
        seen = [0] * n
        gen = 0
        push = heappush
        pop = heappop

        for s, targets in by_source.items():
            if s in targets:
                for qi in targets.pop(s):
                    ans[qi] = 0
            if not targets:
                continue
            gen += 1
            dist[s] = 0
            seen[s] = gen
            heap = [(0, s)]
            remaining = len(targets)
            while heap:
                d, u = pop(heap)
                if d != dist[u]:
                    # Stale heap entry: u was re-relaxed shorter since.
                    # (seen[u] == gen always holds here: every heap entry
                    # was pushed by this source's run.)
                    continue
                got = targets.pop(u, None)
                if got is not None:
                    for qi in got:
                        ans[qi] = d
                    remaining -= 1
                    if not remaining:
                        break
                du = adj[u]
                for v, w in du:
                    nd = d + w
                    if seen[v] != gen or nd < dist[v]:
                        dist[v] = nd
                        seen[v] = gen
                        push(heap, (nd, v))

    with open(out_path, "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


def main():
    if len(sys.argv) >= 3:
        in_path, out_path = sys.argv[1], sys.argv[2]
    else:
        names = os.listdir("/input")
        in_name = names[0]
        in_path = os.path.join("/input", in_name)
        stem = in_name[:-3] if in_name.endswith(".in") else in_name
        out_path = os.path.join("/output", stem + ".out")
    solve(in_path, out_path)


if __name__ == "__main__":
    main()
