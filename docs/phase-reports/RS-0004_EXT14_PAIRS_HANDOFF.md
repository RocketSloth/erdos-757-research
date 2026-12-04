# RS-0004 — Can two obstructed centers share an EXT14?

This batch checks two centers at a time, retaining the attachment pairs
instead of just their endpoint sets. It tests whether each pair of
individually admissible attachments can appear in the same linear,
subcubic, \(F_7\)-free host satisfying the hereditary edge bound.
It is a local combinatorial test, not an arithmetic realizability
search or a simultaneous-recovery result.

[Issue #10](https://github.com/RocketSloth/erdos-757-research/issues/10) ·
[PR #15](https://github.com/RocketSloth/erdos-757-research/pull/15).
Pinned integration base `7ff8dae06904443f896085ba1aa87e5ef28cc8cf`;
research input `3881500756329302b96ac663cff03d4d3488996f`.
The [E15 handoff](RS-0004_MIXED_CHARGE_HANDOFF.md) supplies the scoped
one-center classification; this batch neither re-derives nor
independently audits E15.

## RS-0004-E16 — FINITE

| Roles | Other components | Candidates | Linear | Degree pass | Both | Both + \(F_7\)-free | Both + hereditary | Joint survivors |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `II` | none | 1,128 | 568 | 136 | 84 | 84 | 80 | 80 |
| `IC` | one CORE8 | 192 | 120 | 16 | 16 | 16 | 16 | 16 |
| `IE` | one EXT14 | 192 | 120 | 16 | 16 | 16 | 16 | 16 |
| `CC` | shared | 6 | 0 | 0 | 0 | 0 | 0 | 0 |
| `CC` | distinct | 16 | 8 | 0 | 0 | 0 | 0 | 0 |
| `CE` | distinct | 16 | 8 | 0 | 0 | 0 | 0 | 0 |
| `EE` | shared | 6 | 0 | 0 | 0 | 0 | 0 | 0 |
| `EE` | distinct | 16 | 8 | 0 | 0 | 0 | 0 | 0 |

“Both” means linearity and degree capacity pass; the \(F_7\) and
hereditary columns are separate tests after that common gate. The
`II` control reproduces the earlier E4 totals 1,128 / 84 / 84 / 80.
For each mixed internal/cross case, degree capacity holds precisely
when the internal support avoids the three crossing endpoints in
\(A\), all of which have residual degree two. Every one of those
16 candidates also passes linearity, full-host \(F_7\) and heredity.
Thus neither linearity nor heredity rules out one internal and one
cross obstruction on the same EXT14. For example, take internal
pairs `((0,8),(10,12),(11,13))` and crossing pairs
`((4,6),(7,21),(14,18))`, with the other component offset by 14.
This gives a verified combinatorial host with either other-component
type. It does not give a new integer realization for either host.

## RS-0004-E17 — CONDITIONAL cross-incidence refinement

Under precisely the E15 host, center and nonisolated endpoint hypotheses,
every cross obstruction touching an EXT14 uses its local vertices 4
and 7: these occur in each of the four crossing rows of each type.
The component labels are fixed once, and the complete labeled
one-center tables apply with those labels. Each vertex has residual
degree two. Two distinct crossing centers at that component would
therefore give degree at least four, since the incident edges are
distinct (each edge meets the center set at most once). Thus an EXT14
touches at most one cross obstruction. With \(e,y,z\) as in E15 this
adds the constraint \(y+2z\le e\). In particular the EXT14–EXT14
crossings form a matching and are vertex-disjoint from the EXT14
components used by CORE8–EXT14 crossings. No new derivation of the
E15 total count is claimed.

This is a restriction on the mix of obstruction types, not a local
cap of one for all obstruction types: the E4 two-internal integer
example is unchanged, and the mixed combinatorial examples above
rule out forbidding an internal companion using just these filters.

## Exact finite domain and filters

Fix a distinguished labeled EXT14 component \(A\). Use CORE8 edges
`012,234,145,356,067`; EXT14 adds `789,{8,10,11},{9,12,13}`.
The pinned one-center tables give 48 internal rows (`I`), four crossing
to a CORE8 (`C`) and four crossing to another EXT14 (`E`).
These are filtered by degree capacity, full-host \(F_7\), and heredity,
**not** by arithmetic status. The verifier checks the individual
obstruction by routing endpoints into the recorded local minimum
cover families for each input pattern. Swapping the two EXT14 sides
preserves the set of four `E` rows.

For `II`, check all unordered pairs of distinct patterns. For `IC`
and `IE`, use the whole Cartesian product of the internal and crossing
lists. For two crossings, the other component can be shared or
distinct (shared is impossible for differing types). For identical
roles with a shared other component, use unordered pairs of distinct
patterns; repeated patterns are automatically nonlinear because both
centers would use the same pair. For distinct labeled neighbors, use
the whole product, including repeated normalized patterns. These
conventions count each candidate as stated without relying on any
further component automorphism. The host consists of exactly these
residual components and two new degree-three centers. The tests extend
to restrictions of hosts under E15's nonisolated endpoint assumptions:
linearity, degree, \(F_7\)-freeness, and heredity pass to the restriction,
and minimum covers on untouched components can be chosen independently.

Linearity is checked by every pair of host edges; this agrees with
checking for a repeated attachment pair between centers, since each
star is linear over the residual individually. Degree capacity is
tested separately on the whole union. For every candidate passing both,
the verifier checks full-host \(F_7\) by star/transversal and five-edge
degree signature, and heredity independently by edge unions and Hall
matching after deletion of each pair of vertices. These tests are
exact; see the [rank-two handoff](RS-0004_CORE_TREE_RANK2_HANDOFF.md)
for the equivalences. The output includes every tested candidate and
any hereditary failure witness for candidates reaching that stage.

## Reproduce

From the exact batch checkout, Python 3.13.14 AMD64, standard library,
assertions enabled, no seed or installs:

```powershell
python -I -B scripts/replay_rs0004_ext14_pairs.py
```

Initial evidence was captured by appending `--record`. The harness
pins all sources and inputs by LF SHA-256, records the child command
`python -I -B scripts/replay_rs0004_ext14_pairs.py --emit`, and compares
its full LF output and digests. The row data and hash manifest are
`audits/phase28-rs0004/ext14-pairs.jsonl` and
`audits/phase28-rs0004/ext14-pairs-manifest.json`.

| Evidence | LF SHA-256 |
|---|---|
| stdout | `7cf0c15313a54bdecd36196a3c21e2e0c8e161d21f2adce91286b246b07c8f68` |
| Manifest | `4b0116f7ff5f2c72feaf036f473ea14dc673ef37b65c5eb8251882b0aba11e57` |

**Next open step:** independent exact-head audit of this batch.
A separate possible assignment is exact arithmetic realizability of
the 16 `IC` and 16 `IE` two-center candidates; individual integer
realizations of the constituent attachments do not establish this.
This batch does not address the previous 16 undecided internal
rank-two rows, shared covers, global charging, or a universal bound.
