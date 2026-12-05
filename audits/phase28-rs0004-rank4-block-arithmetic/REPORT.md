# Finite arithmetic classification of128 rank-four block-branch internal rows

All128 admitted internal block-branch candidates are classified:96 have full
36-point integer realizations and32 are excluded by explicit embeddings of a
completely checked10-point AP obstruction. This is specific to the verified
rank-four template, not an extrapolation from lower ranks. Both research
assignments and general/global recovery remain open.

## Exact source and domain

Research source is PR15 `817c171f997f62960ea675a69a0991f313bfbebe`.
Input `audits/phase28-rs0004/core-tree-rank4-block-branch.jsonl` has LF hash
99e6fc14adf0fecf4b25d8aef7657df84c8f3236a30ba961b402f876ea15694c.
The335 complete obstruction rows were combinatorially audited in PR18.
Degree capacity, full-host F7 and hereditary filters leave128 tree-internal
rows and0 CORE8-internal/cross rows; arithmetic_tested0 remains unchanged in
the original log. This report supplies arithmetic verdicts for precisely
those128 raw rows, preserving all earlier sources and failure histories.

Locally the tree has nine original blocks(3i,3i+1,3i+2), i=0..8,
plus036,{1,9,12},{2,15,18},{4,21,24}. They expand block connectors
012,034,056,178. Add local center27 and its three pairs. The local system
has28 points; the full source host has CORE8 on0..7, tree on8..34 and
center35, hence36 points. Exact residual-edge equality with the source is
checked, as are labels, dimensions and all row/map domains.

This is existing local Codex coordinator computation/audit under standing
PhaseXXVIII authorization. It is not resumed/new Sol Medium work, a model
substitution, a third independent team, human review, formal certification,
approval or merge. Prior independent libraries are reused transparently and
pinned. The specific worker-status access/dispatch hold is unchanged, with
no retry/bypass, extra paid capacity or spending.

## Results and retained bounded failures

|128 admitted internal rows|Integer|Excluded|Unknown|
|---|---:|---:|---:|
|Full CORE8+tree+center hosts|96|32|0|

New enumeration checks2048 tree automorphisms fixing the center and20 orbits.
Sixteen representatives produce positive local/full certificates; four reach
the256-middle-choice bound. All1071 trials and their failures are retained,
including32 construction-unknown host records. Those cutoffs are not proofs
of nonexistence. The separate complete obstruction/embedding stage gives the
final negative verdicts for every one of those32 rows.

For every positive full host, n36,m21,tau(R)12,tau(H)13 and k=0 for the one
selected center. The same graph cover numbers hold on all128 combinatorial
hosts, but excluded graphs are not arithmetic witnesses. These finite examples
establish neither a general simultaneous-recovery rule nor a universal bound.

## Positive certificates and separate verification

The inspected/pinned rational-kernel constructor uses28 coordinates locally
and36 for the full CORE8 union. A separately checked CORE8 midpoint assignment
combines with each successful local assignment to give exact full-host
coordinates. New template-specific vertex maps transport them to all96
positive raw rows. All coordinates and edge middles are retained; translating
by1-min(x) gives positive integers while preserving APs/differences. These are
standalone union realizations, not extension with already prescribed coordinates.

The independent checker imports no submitted solver or producer geometry
helper. It reconstructs rows and literal edges directly from the pinned input,
then checks every one of128 records/maps. All96 full certificates pass distinct
integer-coordinate/pair-sum tests, complete AP/midpoint hypergraph comparison,
unique middles and5,654,880 four-point subsets. Sixteen local representative
certificates separately pass327,600 four-point checks. All128 graphs pass
linearity, degree<=3, F7 absence and hereditary bounds, and a separate exact
hitting-set oracle gives tauR12,tauH13. Prior independent matching/cover code
is explicitly reused, not represented as another research team.

## Complete forbidden-pattern exclusion

The seven-edge10-point AP pattern036,012,345,678,{1,4,9},{2,7,9},{5,8,9}
has no(4,5) realization. Distinct coordinates and distinct sums of distinct-index
pairs are necessary: disjoint equal sums give u+z=v+w on four ordered points
and at most4 positive distances; a shared index gives point collision. Two
distinct AP edges cannot share a midpoint, since their endpoint sums repeat.

All282 injective middle assignments of this small pattern are independently
checked. Complete rank7 kernel bases force30 coordinate and252 disjoint-pair-sum
collisions. The pinned16-coordinate primitive-integer/rational library is used
only on this10-point system padded by six explicit isolates. The isolate unit
directions and zero coefficients on the original10 points are checked before
projection to a complete3-dimensional kernel. It is never applied to or
truncated onto a28- or36-point system. Equal coefficient vectors in a complete
kernel force equality for every real solution, excluding integer(4,5) sets.
All282 orientations, ranks, reasons and offending indices are retained.

Each of the32 negative rows has an explicit injective10-to28 vertex map
carrying every forbidden edge into mandatory local-host edges. Every map is
checked and retained in `independent.jsonl`; an induced copy is not required.
A realization would restrict to the forbidden pattern, so external components
or extra edges cannot remove the obstruction. Every positive row is also
checked to contain no such mapped pattern. Final verdicts cover all128 raw
rows directly; neither orbit completeness nor a search cutoff substitutes
for checking each certificate or map.

## Reproduction and exact evidence

Python3.12.16 standard library, assertions enabled, no packages installed:

```sh
python3 -I -B scripts/replay_rs0004_rank4_block_arithmetic.py
python3 -I -B scripts/independent_rs0004_rank4_block_arithmetic.py
```

Both commands exit0 with empty stderr. Source/input/library SHA pins are checked
before execution. Manifests retain exact argv, version, exit codes and
source/input/stdout/stderr raw+LF hashes. Golden outputs retain all20 searches,
1071 trials,128 source records/maps,96 full certificates,282 small-obstruction
cases and128 final verdicts. CI pins all3 new source files, executes both
replays and compares full output. No historical Git objects are needed.

|Artifact|SHA256 of LF bytes|
|---|---|
|Geometry/orbit helper|38916ce18e8b646f358093d03f511e3cea998017d024cf2998877d7d224307d0|
|Construction source|98d912fed6dc4b180f27fda65879b41db454f7c32fa9dda22a163cf2a2795b99|
|Construction stdout|fde1ab2ad9c43d0731373ad9cfc6ded7cd635a9a36ee602b36a0c710966175d4|
|Separate checker|0b072f40a2222e40ccbd8d92d9726feeb93c154a3827f1956b0af7fc549b2748|
|Separate stdout|7c1fc9f22f3181d90bd230c4fcc7865541c7629d22f8a95eb2196f8e857e66b0|

## Next bounded task and limits

The separate rank-four connector-path table core-tree-rank4-connector-path.jsonl
at817c171f (LF7500a36b66ecb6749d2860f81b65c4d8431860d1d1f87d8ccbba2c4731cb36a3)
has335 obstruction rows,128 admitted tree-internal survivors and arithmetic
untested. Its connectors012,034,156,378 differ from this block-branch template.
Verify labels,28/36 dimensions, raw coverage and any maps anew. The connector-star
template, general simultaneous recovery and universal weighted inequality remain
open. No human/formal certification or general numerical improvement is claimed.
