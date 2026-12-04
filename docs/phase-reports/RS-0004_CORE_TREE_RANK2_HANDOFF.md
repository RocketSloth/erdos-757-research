# RS-0004 — CORE8 with the rank-two saturated tree

**Plain English.** A new center can attach to both CORE8 and the rank-two
tree in 917,508 different labeled ways. In each, some pair of minimum
covers, one per component, can hit all three attachments. This is a
one-center result; it says nothing about whether one choice of covers
works for several centers at the same time.

[Issue #10](https://github.com/RocketSloth/erdos-757-research/issues/10),
[PR #15](https://github.com/RocketSloth/erdos-757-research/pull/15).
Pinned integration base `7ff8dae06904443f896085ba1aa87e5ef28cc8cf`;
research input `ed96f0db930447a3f9e061bcd5cd206cc5a77d78`.
Follow-up to the [low-rank controls](RS-0004_CORE_TREE_LOW_RANKS_HANDOFF.md).
This is a bounded batch handoff, not a phase-complete report.

## RS-0004-E12 — FINITE; independent review pending

Fix CORE8 on labels 0–7 with edges `012,234,145,356,067`. On local labels
0–14 the second component has the five consecutive blocks
`012,345,678,{9,10,11},{12,13,14}` and connectors `(0,3,6)` and
`(1,9,12)` (block triples `012,034`); shift that component by eight.
The rank-zero and rank-one controls use a single block and three blocks
with connector `(0,3,6)`, respectively, also shifted by eight.

For each template take every unordered triple of pairwise disjoint
free pairs from the residual. A pair is free when no residual edge
contains it. Attach a fresh center by adding one edge per pair. The
triple is obstructed if no minimum residual cover hits all three pairs.
Every endpoint lies in one of the two named nonisolated components.
Cross means the *six endpoints* touch both components, including when
no individual pair itself crosses. There are no symmetry cuts.

| Tree rank | Free pairs | All disjoint triples | Cross triples | All obstructions | Cross obstructions |
|---:|---:|---:|---:|---:|---:|
| 0 | 37 | 2,119 | 2,070 | 15 | 0 |
| 1 | 109 | 95,737 | 95,316 | 59 | 0 |
| 2 | 217 | 956,049 | 917,508 | 127 | 0 |

Rank two has 13 CORE8 minimum covers of size three and 115 tree
minimum covers of size five. Of the 127 obstructions, 15 are internal
to CORE8 and 112 are internal to the tree. All 127 pass degree capacity.
There are 54 centered \(F_7\) and 58 full-host \(F_7\) exclusions, and
15 hereditary failures (overlapping filters). The 15 CORE8-internal
rows all fail heredity (6 also have centered \(F_7\), 4 more have
off-center \(F_7\)); 48 tree-internal rows have centered \(F_7\)
and the other 64 pass all combinatorial filters. No cross row needs an
arithmetic test, and no new arithmetic tests were run. The matching
64 internal pair patterns in the earlier **EXT14** + rank-two
[batch](RS-0004_RANK2_HANDOFF.md) remain 48 integer / 16 undecided in
that earlier host. Those labels are not arithmetic classifications
of the new full hosts.

## Completeness and checks

A minimum cover of a disjoint union is exactly a union of one minimum
cover per component. The program enumerates each minimum-cover family
by increasing cardinality. A second check for the trees chooses one
point from each disjoint block and keeps the choices hitting all
connectors. The displayed count proves such choices exist, so the
block lower bound on cardinality is tight.

Index the local minimum covers separately on each side. Each vertex's
bit mask identifies the local covers containing it. Fix the two
lexicographically earliest pairs \(p,q\). For each of four ways of
choosing one endpoint of each, intersect the masks for those endpoints
separately on each side (the empty demand allows all local covers).
Discard a routing if either side has no remaining cover. For every other
routing, take the union of vertices that appear in a remaining local
cover on their side. This union over routings is exactly the set of
vertices that can appear in some minimum cover hitting \(p,q\): on the
other side there is at least one compatible local cover, and any cover
hitting \(p,q\) realizes one of the four routings. A third pair therefore
completes an obstruction if and only if both its endpoints are absent
from this union. Taking only later pairs disjoint from \(p,q\) lists
every allowable triple once.

A separate enumeration visits every six-element support and each of
its 15 perfect matchings. It discards nonfree pairs and tests the matched
pairs by intersecting masks indexed by the **full** product of the
cover families. It agrees in all three domains on internal and cross
totals and the exact labeled obstruction set. The verifier first
matches both pinned low-rank control summaries, and all labeled rank-zero
rows and their filters, before entering rank two. It also checks the
tree-internal rank-two labels and combinatorial filter outcomes against
the earlier table after relabeling.

Degree capacity tests residual degree at each endpoint (adding the
center raises it by one). For each obstruction, the star/transversal
and five-edge degree-signature recognizers agree on every \(F_7\) center
in the full host, distinguishing the added center. In a linear host the
five-edge signature \((3,2,2,2,2,2,2)\) is exact: the three edges at the
degree-three vertex supply disjoint pairs, and the other two edges
partition the six endpoints into complementary transversals. Hereditary
\(m(S)\le |S|-2\) for \(|S|\ge 2\) is checked both by unions of edge
subfamilies and by matching edges to distinct incident vertices after
every deletion of two vertices. Hall's condition holds after every
deletion exactly when every nonempty edge subfamily has union of size
at least its number of edges plus two.

## Reproduce

From the exact batch checkout, with Python 3.13.14 AMD64 and assertions
enabled, standard library only:

```powershell
python -I -B scripts/replay_rs0004_core_tree_rank2.py
```

Initial evidence was captured with the same command plus `--record`.
Both runs passed (exit zero, empty verifier stderr). The direct verifier
is `python -I -B scripts/check_rs0004_core_tree_rank2.py`; optional
`--controls-only` stops before rank two. Complete row-level output
is `audits/phase28-rs0004/core-tree-rank2.jsonl`; raw/LF SHA-256,
exact child argv and source/input manifest are in
`audits/phase28-rs0004/core-tree-rank2-manifest.json`.
Output LF SHA-256: `affa0865ec6d5d3f803be72408a77720091eff6b84f88ba4bbde9c6118d72597`.

**Limits and next step.** The zero cross count is before filtering.
It does not exclude internal rank-two obstructions; 64 are
combinatorially admissible. It does not cover isolated endpoints,
other components, higher ranks, or simultaneous recovery. Next bounded
step: CORE8 + rank-three cross census against its two pinned saturated-tree
representatives, with rank-four, internal arithmetic exhaustion, and
charging kept separate. The universal numerical ledger is unchanged.
