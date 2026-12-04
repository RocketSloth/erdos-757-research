# RS-0004 — EXT14 cross attachments with rank-three and rank-four trees

- Base `7ff8dae06904443f896085ba1aa87e5ef28cc8cf`, predecessor `aeb52fa39789f7666c3b1e3907bfa03732acb716`.
- Existing desktop GPT-6.2 Sol Medium session `ba764cce-8515-47e2-a2ee-a78b09fc6f26` on `DESKTOP-G77E434`. [Claim](https://github.com/RocketSloth/erdos-757-research/issues/10#issuecomment-7422923209).
- [PR #15](https://github.com/RocketSloth/erdos-757-research/pull/15); independent review pending on the new batches.
- Exact worktree path: `E:/erdos-757-rs-0004/docs/phase-reports/RS-0004_HIGHER_RANK_HANDOFF.md`.

## What this tests

The [rank-two batch](RS-0004_RANK2_HANDOFF.md) found no admissible
individually obstructed attachment spanning EXT14 and a rank-two
tree. This work checks both rank-three and all three rank-four
saturated trees with the same filters, using smaller component-local
cover masks. The word “cross” means the six endpoints touch both
components, whether or not a pair itself crosses. This search does
not classify internal tree attachments or joint recovery of several
centers.

## Rank-three batch — RS-0004-E8 (finite)

The rank-two check matched 4,953,888 cross triples, after subtracting
56,575 internal triples, and every field of the 60 cross obstruction
rows except the choice of hereditary witness (only the decision is compared).
Both rank-three templates have 541 free pairs and 17,773,860 cross
triples. The minimum-cover counts on the tree side are respectively
675 and 691, with 73 on EXT14. Each has 84 cross obstructions: all
84 pass capacity and the hereditary test but contain an exact
\(F_7\) centered at the added vertex. There are zero admissible cross
obstructions for either template. The pooled EXT14 capacity remains
two, with the same 34 support patterns and 10 inclusion-minimal ones.
The rank-four run uses the recorded rank-three support pool.

## Rank-four batch — RS-0004-E9 (finite)

Each of the three rank-four templates has 757 free pairs and
49,932,042 cross triples. The minimum-cover counts on the tree side
are 4,035, 4,115 and 4,147, with 73 on EXT14. Each has 108 cross
obstructions, all satisfying degree capacity and the hereditary
bound but containing centered \(F_7\). Zero admissible rows remain,
so no new EXT14 endpoint support enters the packing. Together, the
two rank-three and three rank-four searches cover 185,343,846
cross triples.

## Exact pattern and scoped consequence — RS-0004-E10

A separate check compares the obstruction sets at ranks 2–4 with
an explicit formula: choose either pendant EXT14 edge
`{8,10,11}` or `{9,12,13}`, one original block edge on the tree side,
and any of the six bijections between their vertices. The three
matched pairs are always free and disjoint. Both edges contain
exactly one vertex of every local minimum cover: on the EXT14 side
the disjoint CORE8 requires at least three vertices, and the two
disjoint pendant edges already exhaust the remaining two of the
five; on the tree side one per original block is forced.
Consequently one local minimum cover per component can hit at
most two of the three demands. The two edges are complementary
transversals of the pairs, producing centered \(F_7\).
These constructions give exactly \(12(2r+1)\) labeled patterns
for rank \(r\); equality with all cross obstructions is verified
only in the enumerated ranks, not asserted for arbitrary rank.

Under the original E3 host and selected-center hypotheses, count
only centers whose endpoints are in the nonisolated CORE8, EXT14,
or rank 0–4 saturated-tree components. E5 reduces obstructions to
one or two touched components. For a counted obstruction touching
an EXT14, the one-/two-component census is now complete in that
family: earlier batches supplied EXT14 alone, CORE8, EXT14 and
ranks 0–2, and the new batches exclude every admissible cross row
with rank 3 or 4. Each qualifying center consumes a unit of degree
capacity at every endpoint in its EXT14 projection. The complete
pool remains 34 patterns, 10 inclusion-minimal; capacity relaxation
gives two, attained by the earlier exact two-center example. This
is a conditional **local** cap, pending independent review; it
does not imply mixed GOL1 or global simultaneous recovery.
The isolated-endpoint example still refutes dropping the scope.

## Exact domain and proof of completeness

Take the fixed labeled EXT14 on vertices 0–13 and one shifted
representative of each rank from the integrated RS-0001 incidence
census. Each chosen tree has \(2r+1\) disjoint original triples
and \(r\) connecting triples. A cover needs at least one vertex
from each original triple; the program enumerates all \(3^{2r+1}\)
choices of one per triple, keeping those that also hit the
connectors. The retained set is nonempty, so this is the complete
minimum-cover family. EXT14 uses the exact increasing-cardinality
cover enumeration. No cut by symmetries is applied to attachment
pairs.

Three disjoint free pairs are three distinct increasing indices in
the list of pairs absent from every residual edge. For each disjoint
first two pairs, the third-pair index mask removes indices no larger
than the second and every pair touching a used vertex. It also
removes pairs on the same side when both preceding pairs are internal
to that side. The resulting bit count counts every cross triple
exactly once.

For each vertex store a bit mask of the local minimum covers that
contain it. Choose one hit endpoint in each of the first two pairs.
Intersect those vertex masks separately in each component (no
constraint gives its full mask). If either intersection is empty,
discard that choice. Otherwise any vertex whose local mask
intersects the surviving mask can satisfy the third obligation:
choose such a local cover and any surviving cover in the other
component. Conversely any minimum global cover hitting the three
pairs induces this choice and a supported third vertex. Union the
supported vertices over the four endpoint choices, and keep exactly
those third pairs with both endpoints outside the union as
obstructions. This is equivalent to taking the retained minimum
cover product without constructing it.

Rank-two validation compares the **entire ordered cross obstruction
list** against the existing table, including pairs, endpoint
projections, degree capacity, centered and full-host \(F_7\)
and whether the hereditary test fails. The actual violating set may
differ between algorithms; each new witness is checked directly.
It separately checks the count of all cross
triples by subtracting an independent count of both wholly internal
families from the exact previous total. Both \(F_7\) implementations
agree on every new obstruction.

The original edge-union enumerator was too slow at larger ranks.
The replacement uses Hall's marriage theorem. For each unordered pair
of deleted vertices, match every hyperedge to a distinct remaining
vertex in that edge. The hereditary condition is equivalent to every
nonempty edge subfamily having union size at least its edge count plus
two. That condition implies Hall after any deletion of two vertices.
Conversely, if it fails, delete two vertices of the offending union
(a nonempty union has at least three) and Hall fails. A failed
augmenting-path search gives a witness: collect the reachable
unbanned vertices and both banned vertices. Each reachable unbanned
vertex is matched to a distinct reached edge, and the unmatched
root provides one additional edge. Those edges lie entirely in the
collected set. The verifier directly tests the inequality on that set.

No arithmetic search is used in this cross census. Every cross
obstruction surviving the combinatorial filters enters the packing,
whether or not arithmetic realizability is known. Prior internal
rows are unchanged; in particular the 16 rank-two-only arithmetic
rows remain budget-undecided. An absence of admissible cross rows
is a different, stronger restriction on that specific domain.

## Reproducibility

From the worktree root, Python 3 standard library, assertions enabled,
no random seeds or installs:

```powershell
python -I -B scripts/replay_rs0004_tree_cross.py 3
python -I -B scripts/replay_rs0004_tree_cross.py 4
python -I -B scripts/check_rs0004_cross_pattern.py audits/phase28-rs0004
```

The harness checks LF source and input digests before each run and
compares the output digest and complete LF bytes. `--record` regenerates
the evidence in the stated worktree. Exact child commands, Python
version, exit status, empty stderr and raw/LF hashes are in
`audits/phase28-rs0004/rank{3,4}-cross-manifest.json`; all rows are in
the matching `.jsonl` files. CI now runs both replays.
The pattern checker has its own output and manifest, `cross-pattern.jsonl`
and `cross-pattern-manifest.json`, in the same directory.

**Next bounded task:** classify CORE8–tree cross obstructions for rank one
first (use narrow component-local masks and cross-check against the pinned
CORE8+one-edge table), then rank two to four, to determine whether there
is an unaccounted non-EXT14 term in the mixed obstruction charge. Keep
the tree-only \(F_7\)-free TOL2 corollary scoped as before and check all
new support projections before deriving any additional charge. A
classification for selected templates does not apply to other residual
types, isolates, or arbitrary prescribed integer coordinates.
