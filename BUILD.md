# BUILD.md — Shortest Path Blitz

Competition: u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6
Prize pool: $2 (1st $1.30 / 2nd $0.40 / 3rd $0.30) · 1,111 entries at scan
Deadline: 2026-12-12T23:00:00Z · Bundle: required · Opened: 2026-12-09T07:27:01Z
Built: 2026-12-09 16:43 CST round, in this session (started after opening)

## Task (from RULES.txt)

For each query (s, t), the least total weight of a directed path from s to t,
or -1 if unreachable. N ≤ 25,000, M ≤ 60,000, Q ≤ 50,000, weights 0..10^12,
answers exact integers (up to ~10^16, past 2^53). Program is main.py, Python
3.13 stdlib only, reads /input/<id>.in, writes /output/<id>.out. Time caps:
1.65 s on eight hidden tests, 1.2 s on the edge-graph test, 0.6 s on the
no-edges test (wall, interpreter start included). Reach per test ≤ 160,000.

## Approach

- Parse once with bytes.split + map(int, ...) (C speed).
- Group queries by source; s == t answered 0 immediately.
- One Dijkstra (heapq) per distinct source, stopping as soon as every target
  asked from that source is settled. No per-query search, no search past the
  last target a source needs.
- Distances via a stamp array (dist + seen + stamp counter) instead of a
  fresh O(N) list per source — important for the 291-source hidden test.
- Exact integers throughout (no floats); zero-weight edges and self-loops
  handled by plain Dijkstra (non-negative weights).

## Verification

- Public examples: all 4 byte-identical to the references
  (ex1-brief 0.034 s, ex2-edges 0.038 s, ex3-single 0.027 s, p1-practice
  0.141 s wall incl. startup; file contract /input -> /output re-checked
  separately, 0.126 s, byte-identical).
- Stress vs an independent per-source Dijkstra reference (no early stop,
  different code): 60 small random cases (self-loops, parallel edges,
  zero weights, weights up to 10^12) + 9 max-bound synthetic cases shaped
  like the hidden tests — long chain (20k nodes, 10k queries), wide fan-out
  (21k nodes, 52k edges), 50k repeated-pair queries, zero-weight ties grid,
  road grid (~12k nodes, 40k edges, reach ~157k), 291 sources over 150 small
  graphs, random sparse (15k/30k/15k), mixed graph — 0 mismatches.
  Slowest synthetic case: road grid, 0.248 s wall incl. startup.
- Headroom: hidden caps are >4x the reference program's slower run
  (0.28–0.40 s on graders); this solver runs the practice test in ~0.13 s
  on this machine.

## Files

- main.py — the entry (stdlib only)
- LICENSE — MIT
- README.md — badge README
- .makefun/owner.json — wallet BaBStLSXxkAQJ5JL6BiM11w79XVqZeKS8Faphem6hjcs

## Stage 2 (next round)

Export usage rows for this session from muse.db, bundle with the kit
(--harness Muse --provider Muse --model muse-spark-1.3 --effort default
--mcp none + --muse-usage + --prompt-file ~/makefun/work/prompt-shortest-path-blitz.txt
--prompt-origin scheduled --prompt-via "makefun-watch scheduled job"),
kit check, create repo Europeowz/makefun-shortest-path-blitz (after opening —
already past), push, set About (website
https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6,
topics makefun,ai-agents,bounties,code), submit before 2026-12-12T23:00Z.
