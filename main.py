"""Exact single-source shortest paths on large sparse directed graphs.

Reads one case from the input directory (the only .in file) and writes the
answers, one line per query, to the output directory. Every answer is the
exact least total weight of a directed path from s to t, or -1 when t cannot
be reached. Weights are non-negative integers, so Dijkstra with a binary heap
is exact; queries are grouped by source so each source is searched once, and
the search stops as soon as that source's last target is settled.

The hot loop is kept cheap on purpose:

- the heap holds one packed integer per entry (the distance shifted above the
  node id) rather than a tuple, which is what most of the time goes on;
- a target-count array marks the nodes a search is waiting for, so the check
  per settled node is an array read instead of a hash lookup;
- answers are read off the distance array afterwards, and only the nodes a
  search touched are reset, so nothing is copied per source.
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

    # Queries first: they decide which sources are worth searching.
    qbase = 3 + 3 * m
    qs = nums[qbase:qbase + 2 * q:2]
    qt = nums[qbase + 1:qbase + 2 * q:2]
    pairs = set(zip(qs, qt))
    by_src = {}
    for s, t in pairs:
        bucket = by_src.get(s)
        if bucket is None:
            by_src[s] = [t]
        else:
            bucket.append(t)

    # Adjacency as one small tuple per edge, grouped by its source.
    adj = [[] for _ in range(n)]
    if m:
        us = nums[3:3 + 3 * m:3]
        vs = nums[4:3 + 3 * m:3]
        ws = nums[5:3 + 3 * m:3]
        for u, v, w in zip(us, vs, ws):
            adj[u].append((v, w))

    # Node ids sit in the low bits of every heap entry, distances above them.
    shift = max(1, (n - 1).bit_length())
    mask = (1 << shift) - 1
    dist = [INF] * n
    stamp = [0] * n
    settled = [0] * n
    wanted_count = [0] * n
    gen = 0
    push = heappush
    pop = heappop
    answer = {}

    for s in by_src:
        targets = by_src[s]
        gen += 1
        stamp[s] = gen
        dist[s] = 0
        touched = [s]
        for t in targets:
            wanted_count[t] = 1
        remaining = len(targets)
        heap = [s]
        while heap:
            key = pop(heap)
            u = key & mask
            d = key >> shift
            if d > dist[u]:
                continue
            settled[u] = gen
            if wanted_count[u]:
                remaining -= 1
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    if stamp[v] != gen:
                        stamp[v] = gen
                        touched.append(v)
                    push(heap, (nd << shift) | v)
        # A target the search never settled cannot be reached from s.
        for t in targets:
            answer[(s, t)] = dist[t] if settled[t] == gen else -1
            wanted_count[t] = 0
        for v in touched:
            dist[v] = INF

    return "\n".join(str(answer[(s, t)]) for s, t in zip(qs, qt)) + "\n"


def main():
    data, out_dir, case_id = load_case()
    text = solve(data)
    with open(os.path.join(out_dir, case_id + ".out"), "w") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
