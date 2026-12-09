"""Exact single-source shortest paths on large sparse directed graphs.

Reads one case from the input directory (the only .in file) and writes the
answers, one line per query, to the output directory. Every answer is the
exact least total weight of a directed path from s to t, or -1 when t cannot
be reached. Weights are non-negative integers, so Dijkstra with a binary heap
is exact; queries are grouped by source so each source is searched once, and
the search stops as soon as that source's last target is settled.
"""

import os
from heapq import heappush, heappop

INF = 1 << 62


def load_case():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    with open(os.path.join(in_dir, name), "rb") as handle:
        data = handle.read()
    return data, out_dir, name[: -len(".in")]


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    # Queries first: they tell us which sources are worth searching.
    qbase = 3 + 3 * m
    qs = nums[qbase:qbase + 2 * q:2]
    qt = nums[qbase + 1:qbase + 2 * q:2]

    # Distinct (source, target) pairs, grouped by source.
    pairs = list(set(zip(qs, qt)))
    by_src = {}
    for s, t in pairs:
        bucket = by_src.get(s)
        if bucket is None:
            by_src[s] = [t]
        else:
            bucket.append(t)

    # Compressed adjacency: edges of u sit at [start[u], start[u+1]).
    deg = [0] * (n + 1)
    if m:
        us = nums[3:3 + 3 * m:3]
        for u in us:
            deg[u + 1] += 1
        total = 0
        for i in range(n + 1):
            total += deg[i]
            deg[i] = total
        start = deg
        to = [0] * m
        wt = [0] * m
        pos = start[:]
        k = 3
        for i in range(m):
            u = us[i]
            j = pos[u]
            pos[u] = j + 1
            to[j] = nums[k + 1]
            wt[j] = nums[k + 2]
            k += 3
    else:
        start = [0] * (n + 1)
        to = []
        wt = []

    dist = [INF] * n
    stamp = [0] * n
    gen = 0
    push = heappush
    pop = heappop
    answer = {}

    for s in by_src:
        targets = by_src[s]
        gen += 1
        stamp[s] = gen
        dist[s] = 0
        heap = [(0, s)]
        wanted = set(targets)
        remaining = len(wanted)
        while heap:
            d, u = pop(heap)
            if d > dist[u]:
                continue
            if u in wanted:
                answer[(s, u)] = d
                remaining -= 1
                if not remaining:
                    break
            j = start[u]
            end = start[u + 1]
            while j < end:
                v = to[j]
                nd = d + wt[j]
                if stamp[v] == gen:
                    if nd < dist[v]:
                        dist[v] = nd
                        push(heap, (nd, v))
                else:
                    stamp[v] = gen
                    dist[v] = nd
                    push(heap, (nd, v))
                j += 1
        # Anything the search never settled is unreachable from s.
        for t in targets:
            if (s, t) not in answer:
                answer[(s, t)] = -1

    return "\n".join(str(answer[(s, t)]) for s, t in zip(qs, qt)) + "\n"


def main():
    data, out_dir, case_id = load_case()
    text = solve(data)
    with open(os.path.join(out_dir, case_id + ".out"), "w") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
