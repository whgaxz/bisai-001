"""Shortest-path solver for the make.fun Shortest Path Blitz bounty.

Reads one case from /input/<id>.in and writes its answers to
/output/<id>.out. Standard input is closed at grading time and standard
output is not read, so this program never touches either.

Task: for each query (s, t), the least total weight of a directed path
from s to t, or -1 when t is unreachable from s; s == t answers 0.

Method: group the queries by source and run Dijkstra (heapq) once per
distinct source, stopping as soon as every target of that source has
been settled. One distance table is shared by all sources: each run
records the nodes it reaches and resets exactly those afterwards, so
a case with very many sources never pays a fresh length-N table per
source. Exact Python integers throughout: weights run to 10**12
and path totals can pass 2**53, so no float is ever used.

Python 3.13 standard library only; no network; no files besides the
single case in /input.
"""

import heapq
import os

INF = 1 << 62  # above any possible path total: (N - 1) * 10**12 < 2.5e16


def main():
    in_names = os.listdir("/input")
    in_name = next(n for n in in_names if n.endswith(".in"))
    case_id = in_name[:-3]

    with open("/input/" + in_name, "rb") as f:
        data = f.read()

    it = iter(map(int, data.split()))
    n = next(it)
    m = next(it)
    q = next(it)

    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = next(it)
        v = next(it)
        w = next(it)
        adj[u].append((v, w))

    ans = [0] * q
    by_source = {}
    for i in range(q):
        s = next(it)
        t = next(it)
        if s == t:
            ans[i] = 0
            continue
        lst = by_source.get(s)
        if lst is None:
            by_source[s] = [(t, i)]
        else:
            lst.append((t, i))

    heappush = heapq.heappush
    heappop = heapq.heappop
    dist = [INF] * n

    for s, qlist in by_source.items():
        targets = {}
        for t, i in qlist:
            prev = targets.get(t)
            if prev is None:
                targets[t] = [i]
            else:
                prev.append(i)
        pending = set(targets)

        touched = [s]
        dist[s] = 0
        pq = [(0, s)]
        while pq and pending:
            d, u = heappop(pq)
            if d != dist[u]:
                continue
            if u in pending:
                pending.discard(u)
                for i in targets[u]:
                    ans[i] = d
                if not pending:
                    break
            du = d
            for v, w in adj[u]:
                nd = du + w
                dv = dist[v]
                if nd < dv:
                    if dv == INF:
                        touched.append(v)
                    dist[v] = nd
                    heappush(pq, (nd, v))
        for t in pending:
            for i in targets[t]:
                ans[i] = -1
        for u in touched:
            dist[u] = INF

    os.makedirs("/output", exist_ok=True)
    with open("/output/" + case_id + ".out", "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


if __name__ == "__main__":
    main()
