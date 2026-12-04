# Independent audit of higher EXT14 interfaces — December 4, 2026

The higher-rank EXT14 tables and the CORE8 low-rank control reproduce at the
pinned revision. A separate implementation checks the total cross-domain sizes
for all five higher-rank templates, all recorded pendant/block obstruction
patterns, and independently exhausts the full global minimum-cover product for
one rank-three and one rank-four representative. No defect was found in this
bounded scope. This is AI proof/computational audit, not human review, formal
certification, completion of RS0004, or a universal density theorem.

## Exact scope and provenance

Source: PR15 `79e39f8dc7502ca3a5ec708995ef56ad362a6e38`, based on accepted
main `7ff8dae06904443f896085ba1aa87e5ef28cc8cf`. The audited additions are
E8–E10 in `RS-0004_HIGHER_RANK_HANDOFF.md` and E11 in
`RS-0004_CORE_TREE_LOW_RANKS_HANDOFF.md`. The earlier finite certificates and
rank-two capacity were independently audited in PR16 at aeb52fa.

Although the checkout also contains later CORE8/tree files, E12–E14 are
**outside this audit**. E15's later mixed charge at3881500 is also outside it.
Neither a passing broad CI job nor the existence of those files extends this
report's scientific scope. The original author reports and exact logs remain
unchanged.

## Inspected source and replay

The coordinator fully read `check_rs0004_tree_cross.py`,
`replay_rs0004_tree_cross.py`, `check_rs0004_cross_pattern.py` and
`check_rs0004_core_tree_low_ranks.py` before isolated execution. Their local
dependencies had already been inspected and were checked against the recorded
LF pins. The new Hall matching test is an augmenting-path algorithm; no network,
package install or arbitrary remote execution is involved. Replay subprocesses
execute only the pinned local scripts and do not record/overwrite source logs.

Python3.12.16 AMD64, standard library, assertions enabled, no seeds:

```text
python -I -B scripts/replay_rs0004_tree_cross.py 3
python -I -B scripts/replay_rs0004_tree_cross.py 4
python -I -B scripts/check_rs0004_cross_pattern.py audits/phase28-rs0004
python -I -B scripts/check_rs0004_core_tree_low_ranks.py audits/recovery-2026-12-04/rs0002-full.stdout.txt
```

All four commands exit0 with empty stderr; both higher-rank replays check the
complete child stdout LF bytes, source/input pins and recorded hashes. The
pattern and low-rank stdout match committed LF bytes. Exact argv, version,
durations, exits and raw/LF stdout/stderr hashes are retained in
`audits/phase28-rs0004-higher-independent/replay-manifest.json` and companion
outputs. The input author ran Python3.13.14; this supplies another runtime.

## Independent checks and their limits

`scripts/independent_rs0004_higher.py` imports no submission algorithm. It pins
the two JSONL tables and reconstructs the component minimum-cover families.
For a graph G of free pairs, it counts three-edge matchings by summing over an
edge uv: delete u,v, count pairs of remaining edges as
`C(m',2)-sum_w C(d'_w,2)`, then divide by three. Each three-matching contributes
once for each of its edges. Subtracting wholly internal matchings gives the
cross count independently of the author's third-pair masks. The identity is
also checked against direct enumeration on640 small graph controls.

This independently obtains17,773,860 cross triples for each rank-three tree
and49,932,042 for each rank-four tree, totaling185,343,846. Reconstructed tree
minimum-cover counts are675,691,4035,4115,4147, matching the pinned incidence
representatives and tables. All492 recorded cross obstructions equal the
explicit pendant-edge/original-block bijections. Each chosen residual edge is
hit exactly once by every local minimum cover; three matched demands cannot
all be hit by the two available choices. The two residual edges are
complementary transversals of the added center's star, so each row contains
centered F7 and is excluded under the advertised host hypotheses.

For representative index1 at rank3 and index2 at rank4, the separate checker
materializes bitsets for the **full Cartesian product** of minimum covers,
intersects the first two pair-hit sets, and enumerates third pairs on vertices
unsupported by any surviving global cover. This exhausts the obstruction set
without using the original local endpoint-routing or third-pair-tail method;
the exact84/108 patterns agree. The other three templates' completeness is
supported by the fully inspected/replayed exhaustive source and reviewed
algorithm equivalence, rather than a second full independent classification.
This distinction is deliberate.

Independent command:

```text
python -I -B scripts/independent_rs0004_higher.py audits/phase28-rs0004
```

It exits0 with empty stderr. Source LF SHA256
`c0e20357a3bb04e112eb3da0f2b1f2da75875b693b0cb966f0387a4eaf4fe566`;
stdout LF SHA256
`bf3d18af1882579ba7bd145783ca3e13b813785f62f40341c43d24872d08a4b5`.
Full records are in `independent-manifest.json`. An initial checker-development
failure compared a permuted edge tuple with an unordered hyperedge; canonical
edge membership corrected it before this passing capture. It was not a defect
in the research table.

## Proof review and adversarial controls

The source's unsupported-third-vertex criterion is exact: any minimum cover
hitting the first two pairs selects one endpoint from each, producing one of
the four local demand routings. A third vertex is possible precisely when its
local cover mask meets a surviving local demand mask and the other component
has a witness. Thus a third pair is obstructed precisely when both endpoints
are outside the union of possible vertices. Disjointness, increasing indices
and the exclusion of wholly internal triples give the declared labeled domain.

The hereditary replacement is also exact. Every nonempty edge family needs
union size at least its edge count plus two. This implies Hall after deletion
of any two vertices. Conversely delete two vertices in a violating nonempty
union and Hall fails; such a union contains at least three vertices. The
augmenting-path failure returns a vertex set whose inequality is directly
checked. The separate regression compares this implementation with all vertex
subsets on7,220 small hypergraphs: all edge families on five vertices and all
families of at most four triples on six vertices. It includes4,807 passes and
2,413 failures, and verifies every returned witness. These controls supplement
the proof; they are not a universal proof by finite sampling.

```text
python -I -B scripts/test_rs0004_hereditary_matching.py
```

E10's extension of the cap follows in the stated scope from the earlier
two-component localization, absence of admissible higher-rank cross rows, and
the unchanged34-support capacity relaxation already independently checked in
PR16. An actual two-center host attains two. Isolated endpoints remain excluded
and can attain18 instead. The earlier16 internal rank-two arithmetic rows are
still undecided. None of this establishes simultaneous recovery, a lower bound
on k, unrestricted mixed charging, or a new universal numerical bound.

## Coordination and next audit

The desktop Sol Medium picker was observed directly, and the saved session was
resumed to reconcile actual source heads and duplicate claims. Its bounded E15
submission is saved separately. Newer background source commits appeared in
both PR13 and PR15 without matching fresh issue claims; footer IDs alone do not
attest actual models or current execution. The coordinator therefore withheld
further desktop mathematical dispatch after its saved batch while finishing
this audit, and requested capacity/status reconciliation. No new worker,
model substitution, paid review, approval, merge or protection change occurred.

Next audit priorities are the independently scoped CORE8/rank2–4 source and
E15 inference, and PR13's later forced-cover/spoke/short-loss source at its
exact refreshed pin. Keep those separate from this accepted audit scope.
Both assignments and all global recovery obligations remain open.
