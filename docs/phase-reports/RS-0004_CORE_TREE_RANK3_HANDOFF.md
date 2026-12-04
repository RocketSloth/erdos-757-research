# RS-0004 — CORE8 with the two rank-three saturated trees

For each of the two rank-three tree shapes, all 4,497,534 ways to
attach one center across CORE8 and the tree can be hit by choosing one
minimum cover from each component. The choices may depend on the
attachment; this does not produce a common choice for several centers.
This is a finite one-center check, not a phase-complete report.

[Issue #10](https://github.com/RocketSloth/erdos-757-research/issues/10) ·
[PR #15](https://github.com/RocketSloth/erdos-757-research/pull/15).
Pinned integration base `7ff8dae06904443f896085ba1aa87e5ef28cc8cf`;
research input `0717895e74472bbaf013d5a1292201d6fde2ce48`.
Follows the [rank-two batch](RS-0004_CORE_TREE_RANK2_HANDOFF.md).

## RS-0004-E13 — FINITE; independent review pending

| Representative | Tree minimum covers | Free pairs | All disjoint triples | Cross triples | All obstructions | Cross obstructions |
|---|---:|---:|---:|---:|---:|---:|
| `star` | 675 | 361 | 5,010,463 | 4,497,534 | 219 | 0 |
| `path` | 691 | 361 | 5,010,467 | 4,497,534 | 219 | 0 |

Both use CORE8's 13 minimum covers of size three; tree covers have size
seven. The raw internal triple counts are 49 in CORE8 for both and
512,880 / 512,884 on the tree side. Neither census has a cross
obstruction even before filtering. In each, all 219 obstructions pass
degree capacity. Of the 15 CORE8-internal rows, all fail the hereditary
bound; six also have centered \(F_7\) and four more have off-center
\(F_7\). Of the 204 tree-internal rows, 108 have centered \(F_7\)
and the remaining 96 pass all combinatorial filters. These 96 rows per
representative have no new arithmetic classification.

## Exact finite domain

CORE8 on labels 0–7 has edges `012,234,145,356,067`. On the right
there are seven disjoint block triples: block \(i\) uses the three
labels \(8+3i,9+3i,10+3i\). Replace each connector below by an edge on
the indicated blocks, using consecutive ports on each block in connector
order starting at its first label:

| Representative | Connector triples on block indices |
|---|---|
| `star` | `012,034,056` |
| `path` | `012,034,156` |

These are the two representatives from the pinned RS-0001 incidence
census (rechecked before either run). In the rank-three incidence tree
the seven blocks have total degree nine, since there are three
degree-three connectors. The excess over degree one is therefore
two: either one block is incident with all three connectors, or two
blocks each link two connectors. In the latter case connectivity and
acyclicity join the three connectors as a path. Remaining blocks are
leaves. The distinct ports on each block are equivalent up to
permutation of its labels, so the two labeled templates suffice for
these two residual isomorphism types.

On each 29-vertex residual enumerate every unordered triple of disjoint
free pairs (pairs not contained in any residual edge). Add a fresh
vertex 29 to each pair to construct the three attachment edges.
A triple crosses if its six endpoints touch both components, even if
no pair itself crosses. All endpoints are nonisolated. No attachment
symmetries are factored out.

## Exhaustion and verification

Each local minimum-cover family is enumerated by increasing size.
For the tree this agrees with choosing exactly one point from each
disjoint block and keeping the choices that hit all three connectors.
The retained family is nonempty, proving the block lower bound on
cover size is tight. A minimum cover of the union consists of one
minimum cover on each side.

The masks from E12 index the local minimum-cover families separately.
Given the first two free pairs in increasing index order, route one
endpoint from each into its local component. Intersect the respective
vertex masks; ignore routings without a surviving cover on both sides.
The union of vertices appearing in any surviving local cover on either
side, over all four routings, is exactly the set of third vertices that
can appear in a global minimum cover hitting the first two pairs. Thus
a later disjoint pair obstructs if and only if both its endpoints
are outside this union.

A separate enumeration visits six-element supports and all 15 perfect
matchings per support. It tests free pairs and intersects masks indexed
by the full product of the minimum-cover families. It agrees with the
local masks on the exact labeled obstruction set and all counts,
separately for the two representatives. As a positive control both
methods find all six cross obstructions on the union of two singleton
edges: the six bijections pair the two triples. The two local minimum
covers together can hit at most two of the three pairs, so all six
attachments are obstructed and have the added center as an exact
\(F_7\) center. The verifier checks this before each representative.

The row data distinguish degree capacity, centered \(F_7\), full-host
\(F_7\), and hereditary \(m(S)\le |S|-2\) for \(|S|\ge 2\).
The two \(F_7\) recognizers (star/transversal versus five-edge degree
signature) agree on the full center list for every obstruction. The
two hereditary checks (edge subfamily unions versus Hall matching
after each deletion of two vertices) agree on feasibility; the
underlying criteria are proved in the rank-two handoff. No arithmetic
search was run. The 16 earlier EXT14/rank-two internal arithmetic
rows remain undecided.

## Reproduce

From the exact batch checkout, Python 3.13.14 AMD64, standard library,
assertions enabled, no seed or installs:

```powershell
python -I -B scripts/replay_rs0004_core_tree_rank3.py
```

Initial evidence was captured by appending `--record`. The harness
pins the inherited sources by LF SHA-256, runs the cases as separate
commands, requires zero exits and empty stderr, and compares the full
LF output bytes and digests. The exact case commands are:

```powershell
python -I -B scripts/replay_rs0004_core_tree_rank3.py --emit star
python -I -B scripts/replay_rs0004_core_tree_rank3.py --emit path
```

Full results: `audits/phase28-rs0004/core-tree-rank3-star.jsonl` and
`audits/phase28-rs0004/core-tree-rank3-path.jsonl`. The manifest at
`audits/phase28-rs0004/core-tree-rank3-manifest.json` records exact argv,
version, exits and raw/LF SHA-256 for both outputs and all sources.

| Evidence | LF SHA-256 |
|---|---|
| `star` stdout | `d87937d78e6992812083f61682c20481868a08f3d4428ed0290d471f90fc6346` |
| `path` stdout | `8566de14b6a1ba708951fb72fc8e18acff93a1340415e1a18fc3e1bdd0b2596e` |
| Manifest | `32ceb50e3a9e7c560771ab98b0116b9ba5765659f0b8a8e0d414b2b6f52a9c9e` |

**Next open step:** independently audit this pinned batch and separately
census CORE8 against the three rank-four representatives. No claims are
made here about rank four, isolated endpoints, simultaneous recovery,
mixed charging, or universal bounds.
