"""Shortest Path Blitz — fastest exact solver.

Reads one case from /input/<id>.in, writes answers to /output/<id>.out.
Dijkstra (binary heap, exact ints) once per distinct query source, stopping
as soon as every target asked from that source is settled.
"""
import os
import sys
from heapq import heappush, heappop

INF = 1 << 62


def solve(in_path, out_path):
    with open(in_path, "rb") as f:
        nums = list(map(int, f.read().split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        adj[u].append((v, w))

    # Group queries by source only (one dict op per query); per-source
    # target->indices dicts are built lazily inside the source loop.
    by_src = {}
    for qi in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        lst = by_src.get(s)
        if lst is None:
            by_src[s] = [(t, qi)]
        else:
            lst.append((t, qi))

    ans = [""] * q
    dist = [INF] * n
    is_target = bytearray(n)
    push = heappush
    pop = heappop

    for s, qlist in by_src.items():
        targets = {}
        for t, qi in qlist:
            lst = targets.get(t)
            if lst is None:
                targets[t] = [qi]
            else:
                lst.append(qi)
        # s == t is always 0, no search needed for it.
        self_idx = targets.pop(s, None)
        if self_idx is not None:
            for qi in self_idx:
                ans[qi] = "0"
        if not targets:
            continue
        if not adj[s]:
            # Source has no outgoing edge: every other target unreachable.
            for lst in targets.values():
                for qi in lst:
                    ans[qi] = "-1"
            continue

        remaining = len(targets)
        for t in targets:
            is_target[t] = 1
        touched = [s]
        dist[s] = 0
        heap = [(0, s)]
        while heap:
            du, u = pop(heap)
            if du != dist[u]:
                continue
            if is_target[u]:
                is_target[u] = 0
                for qi in targets[u]:
                    ans[qi] = str(du)
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = du + w
                if nd < dist[v]:
                    if dist[v] == INF:
                        touched.append(v)
                    dist[v] = nd
                    push(heap, (nd, v))
        for t in targets:
            if is_target[t]:
                is_target[t] = 0
                for qi in targets[t]:
                    ans[qi] = "-1"
        for v in touched:
            dist[v] = INF

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as f:
        f.write("\n".join(ans))
        f.write("\n")


def main():
    if len(sys.argv) > 2:
        in_path, out_path = sys.argv[1], sys.argv[2]
    else:
        names = os.listdir("/input")
        in_path = os.path.join("/input", names[0])
        out_path = os.path.join("/output", names[0].replace(".in", ".out"))
    solve(in_path, out_path)


if __name__ == "__main__":
    main()
