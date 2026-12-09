# Shortest Path Blitz — fastest exact solver (Python 3.13, stdlib only)
#
# Task: for each query (s, t) of one case, the least total weight of a directed
# path from s to t, or -1 when t is unreachable from s. Weights are integers
# in [0, 10**12]; answers are exact integers (they can pass 2**53).
#
# Grading contract (RULES.txt): the program runs once per test, reads the one
# case file from /input/<id>.in and writes its answers to /output/<id>.out.
# Standard input/output are not used in grading. (A stdin/stdout fallback is
# kept only so the file can be exercised locally without the /input mount.)
#
# Method: Dijkstra with a binary heap (heapq), once per distinct query source,
# stopping as soon as every target asked from that source is settled. Sources
# are grouped first, so repeated query pairs and repeated sources cost nothing
# extra. Distances use a stamp array instead of a fresh list per source, so a
# run over many sources never pays O(N) setup per source.
#
# Why this is fast enough: the reach of a test (reachable nodes + outgoing
# edges, summed over its distinct sources) is at most 160,000, so the total
# heap work is bounded by the reach, not by N * sources. Parsing is one
# C-speed pass (bytes.split + map(int, ...)). No per-query search, no fresh
# O(N) lists per source, no search past the last target a source needs.

import heapq
import os
import sys

INF = 1 << 62  # larger than any possible path weight (<= ~1e16)


def build_adjacency(nums, n, m):
    """Read the m edges starting at nums[3] into an adjacency list.

    Returns (adj, next_index): adj[u] is the list of (v, w) pairs for the
    directed edges out of u, and next_index is where the queries begin.
    Parallel edges and self-loops are kept as-is; Dijkstra handles them.
    """
    adj = [[] for _ in range(n)]
    i = 3
    for _ in range(m):
        u = nums[i]
        v = nums[i + 1]
        w = nums[i + 2]
        i += 3
        adj[u].append((v, w))
    return adj, i


def dijkstra_from_source(adj, dist, seen, stamp, s, targets):
    """Run Dijkstra from source s, settling distances into dist/seen.

    `targets` is the set of nodes this source is asked about; the search
    stops as soon as every target is settled, so no work is spent past the
    last answer this source needs. `seen`/`stamp` mark which entries of
    `dist` belong to this run, so no O(N) reset is needed per source.
    Zero-weight edges and self-loops are handled by plain Dijkstra.
    """
    dist[s] = 0
    seen[s] = stamp
    heap = [(0, s)]
    remaining = len(targets)
    while heap and remaining:
        d, u = heapq.heappop(heap)
        if seen[u] != stamp or dist[u] != d:
            continue
        if u in targets:
            targets.discard(u)
            remaining -= 1
            if remaining == 0:
                break
        du = d
        for v, w in adj[u]:
            nd = du + w
            if seen[v] != stamp or nd < dist[v]:
                seen[v] = stamp
                dist[v] = nd
                heapq.heappush(heap, (nd, v))


def solve(data):
    """data: bytes of one case. Returns the answer text (one integer per line)."""
    nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]

    adj, i = build_adjacency(nums, n, m)

    # Group queries by source; answer s == t at once (0, never a cycle).
    by_source = {}
    answers = [-1] * q
    for qi in range(q):
        s = nums[i]
        t = nums[i + 1]
        i += 2
        if s == t:
            answers[qi] = 0
        else:
            lst = by_source.get(s)
            if lst is None:
                by_source[s] = [(qi, t)]
            else:
                lst.append((qi, t))

    if by_source:
        dist = [0] * n          # valid only where seen[node] == stamp
        seen = [0] * n
        stamp = 0
        for s, qlist in by_source.items():
            targets = set()
            for _, t in qlist:
                targets.add(t)
            stamp += 1
            dijkstra_from_source(adj, dist, seen, stamp, s, targets)
            for qi, t in qlist:
                if seen[t] == stamp:
                    answers[qi] = dist[t]
                # else: unreachable, stays -1

    return "\n".join(map(str, answers)) + "\n"


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = []
    try:
        names = [nm for nm in os.listdir(in_dir) if nm.endswith(".in")]
    except OSError:
        names = []
    if names:
        case_id = names[0][:-3]
        with open(os.path.join(in_dir, names[0]), "rb") as f:
            data = f.read()
        text = solve(data)
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, case_id + ".out"), "w") as f:
            f.write(text)
    else:
        # Local-testing fallback only: read the case from stdin, write to stdout.
        text = solve(sys.stdin.buffer.read())
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
