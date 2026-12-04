# RS-0004 — CORE8 with the three rank-four saturated trees

For each of the three rank-four tree shapes, all 15,185,418 labeled
ways to attach one new center across CORE8 and the tree can be hit by
some choice of one minimum cover per component. The choices can vary
with the attachment. This is a finite one-center check, not a
phase-complete report.

[Issue #10](https://github.com/RocketSloth/erdos-757-research/issues/10) ·
[PR #15](https://github.com/RocketSloth/erdos-757-research/pull/15).
Pinned integration base `7ff8dae06904443f896085ba1aa87e5ef28cc8cf`;
research input `ee43907c69cc983b637eaab2f5a842c4d0581921`.
Follows the [rank-three batch](RS-0004_CORE_TREE_RANK3_HANDOFF.md).

## RS-0004-E14 — FINITE; independent review pending

| Representative | Tree minimum covers | Free pairs | All disjoint triples | Cross triples | All obstructions | Cross obstructions |
|---|---:|---:|---:|---:|---:|---:|
| `block-branch` | 4,035 | 541 | 18,304,827 | 15,185,418 | 335 | 0 |
| `connector-star` | 4,115 | 541 | 18,304,831 | 15,185,418 | 335 | 0 |
| `connector-path` | 4,147 | 541 | 18,304,831 | 15,185,418 | 335 | 0 |

All three use CORE8's 13 minimum covers of size three; tree covers have
size nine. There are 49 disjoint triples wholly in CORE8 in every case,
and 3,119,360 / 3,119,364 / 3,119,364 wholly in the respective tree.
The zero cross obstruction count is before filtering. In each case all
335 obstructions pass degree capacity. The 15 CORE8-internal rows all
fail the hereditary bound; six also have centered \(F_7\) and four more
have off-center \(F_7\). Of the 320 tree-internal rows, 192 have centered
\(F_7\) and 128 pass every combinatorial filter. No arithmetic
classification is given for those 128 rows per representative.

## Exact finite domain

CORE8 on labels 0–7 has edges `012,234,145,356,067`. The tree uses
nine disjoint block triples: block \(i\) uses the labels
\(8+3i,9+3i,10+3i\). For each connector below put one edge on the
indicated three blocks, using consecutive ports on each block in
connector order starting at its first label.

| Representative | Connector triples on block indices |
|---|---|
| `block-branch` | `012,034,056,178` |
| `connector-star` | `012,034,156,278` |
| `connector-path` | `012,034,156,378` |

These are exactly the representatives of the pinned RS-0001 incidence
census (rechecked before every case). To see the three shapes directly
in that model, the four connectors give total degree twelve across
nine blocks. Block degrees are 1–3, so the excess of three over
one incidence per block comes either from one degree-three and one degree-two
block, or from three degree-two blocks. In the first case, a
degree-three block joins three connectors, and the degree-two block
links one of those connectors to the fourth (otherwise the incidence
tree would be disconnected). In the second case, contracting each
degree-two block to a link yields a tree on four connectors, either
a star or a path. Unused incidence slots are filled by leaves, and
permuting labels within a block can send distinct ports to any
prescribed order. This argument concerns the rank-four incidence-tree
model, not arbitrary 27-vertex residuals.

On each 35-vertex residual, a free pair is one that lies in no residual
edge. The census takes all unordered triples of pairwise disjoint free
pairs, without symmetry cuts, and uses fresh center 35. Cross means the
six distinct endpoints touch both components, even if none of the
pairs itself crosses. All endpoints are nonisolated.

## Exhaustion and verification

The verifier enumerates CORE8 minimum covers in order of size.
For each tree, nine disjoint blocks give the lower bound nine;
the algorithm tests every one of the \(3^9\) ways to pick exactly
one point per block against the four connectors. Passing choices exist,
so these are precisely the minimum covers. The separate counts also
match the tree-side counts pinned by the earlier EXT14/rank-four
[census](RS-0004_HIGHER_RANK_HANDOFF.md).

Any global minimum cover is the union of a local minimum cover on each
side. Given the first two free pairs by index, route one endpoint of
each into its side. Local bit masks retain precisely the local minimum
covers containing all routed vertices. For each of the four routings,
discard it if either side has no cover; otherwise include all vertices
that occur in at least one retained cover on their side. A vertex in
this union over routings can be included in a global minimum cover
hitting the first two pairs, and every such global cover induces one of
these routings. Thus a later disjoint pair obstructs exactly when both
its endpoints are outside this union.

A separate enumeration visits every six-element support and each
of its 15 perfect matchings. It rejects nonfree pairs and tests the
three demands by intersecting bit sets indexed by the full Cartesian
product of the minimum-cover families. It agrees on the exact labeled
obstruction sets and counts for all three cases. Both methods also
reproduce the positive control of six cross obstructions on two
singleton edges, all with centered \(F_7\).

For each obstructed row, the log separately records degree capacity,
centered \(F_7\), full-host \(F_7\) and a hereditary failure witness if
any. Star/transversal and five-edge degree-signature recognizers agree
on the full \(F_7\) center lists. For heredity, the reference edge-union
check uses only the touched component when the attachment is internal.
This is exact: the untouched component passed first, and a disjoint
union satisfies the edge-family inequality if and only if both pieces
do. Indeed a nonempty family on one side requires two extra union
vertices, and a family spanning both gets at least four. A separate
Hall matching check uses the full host after all two-vertex deletions.
The decisions agree, and every returned failure witness is rechecked in
the full host. See the [rank-two handoff](RS-0004_CORE_TREE_RANK2_HANDOFF.md)
for the exact \(F_7\) and Hall criteria.

## Reproduce

From the exact batch checkout, Python 3.13.14 AMD64, standard library,
assertions enabled, no seed or installs:

```powershell
python -I -B scripts/replay_rs0004_core_tree_rank4.py
```

Initial evidence was captured by appending `--record`. The harness
pins inherited sources by LF SHA-256, records each separate child
command, exit, Python version and raw/LF hashes, and compares the full LF
output bytes. The exact case commands are:

```powershell
python -I -B scripts/replay_rs0004_core_tree_rank4.py --emit block-branch
python -I -B scripts/replay_rs0004_core_tree_rank4.py --emit connector-star
python -I -B scripts/replay_rs0004_core_tree_rank4.py --emit connector-path
```

The full outputs and manifest are under `audits/phase28-rs0004/`:
`core-tree-rank4-block-branch.jsonl`, `core-tree-rank4-connector-star.jsonl`,
`core-tree-rank4-connector-path.jsonl`, and `core-tree-rank4-manifest.json`.

| Evidence | LF SHA-256 |
|---|---|
| `block-branch` stdout | `99e6fc14adf0fecf4b25d8aef7657df84c8f3236a30ba961b402f876ea15694c` |
| `connector-star` stdout | `b69e05959a1ee2798384bb88e0a28f5f8b2525aebdec46b24a5f438a3d387d1b` |
| `connector-path` stdout | `7500a36b66ecb6749d2860f81b65c4d8431860d1d1f87d8ccbba2c4731cb36a3` |
| Manifest | `f5a17b69afb1b5550811eda78efd3f8fd27c8d20ac2429486a1f9c15270851ca` |

**Limits and next step.** No new arithmetic searches were run.
The earlier 16 EXT14/rank-two internal arithmetic rows remain undecided.
No conclusions are drawn about isolated endpoints, other residual
types, joint recovery, charging, or universal bounds. The next step is
an independent audit of the pinned CORE8/tree series (particularly
the exact labels and representative coverage at ranks three and four)
before using it in any separate charging argument.
