# Closing the 96 low-rank CORE8 arithmetic coverage gaps

All 96 exact gap identities from PR28 now have checked arithmetic verdicts:
72 actual integer realizations and24 exclusions by local forbidden patterns.
The updated finite ledger links all1,224 admitted row instances in its27
stored canonical tables:1,024 integer,200 excluded, zero unmapped. This does
not finish the broader assignment or prove global recovery/a universal bound.

## Frozen inputs and exact domain

Research is pinned at817c171f997f62960ea675a69a0991f313bfbebe. The historical
coverage ledger/gap list is pinned at PR28 5b61dea2f002d09826ec3281d6852a0f67b65e25
and remains unchanged. The gap LF hash is
c883ae7261e9775421a35ea3faaa7e0d497b1fb7dacdc4c8d50187c9c4204b29.
All96 rows belong to source core-tree-rank2.jsonl (LFaffa0865ec6d5d3f803be72408a77720091eff6b84f88ba4bbde9c6118d72597):
record1 has32 rank-one internal survivors and record2 has64 rank-two internal
survivors. The checker independently recovers exactly those admitted identities.
Source path/record/raw-row/pairs and whole-row digests must match in every case.

CORE8 is012,234,145,356,067 on0..7. Rank one has the9-point tree036,012,345,678
shifted by8, with center17: full18 points. The source orders its connector
before the blocks, which is checked when validating midpoint lists. Rank two
has five disjoint blocks(3i,3i+1,3i+2), i=0..4, plus036,{1,9,12}, shifted by8,
with center23: full24 points. Literal residual edge equality is checked.

|Finite source domain|Rows|Integer|Excluded|Unknown|
|---|---:|---:|---:|---:|
|CORE8+rank1 tree+center|32|24|8|0|
|CORE8+rank2 tree+center|64|48|16|0|
|Total|96|72|24|0|

## Actual positive restrictions

The corresponding parent tables are EXT14+claw in mixed.jsonl record2 and
EXT14+rank2 tree in rank2.jsonl record0. Each labeled pair triple maps to
exactly one parent row by adding6 to its tree labels. For positive parents,
retain vertices0..7 and14..last, removing precisely extension vertices8..13.
The retained parent edges, relabeled consecutively, must equal the target
source host. Actual coordinates are restricted and actual midpoint labels are
transported, not replaced by an abstract existence assertion. All72 resulting
coordinate/midpoint lists and all96 parent/source correspondences are saved.
No new bounded midpoint search is used. Historical parent cutoffs remain intact.

The separate checker imports no producer or submitted mathematical solver.
It uses literal target edges and directly validates every positive coordinate
list: distinct integers, distinct pair sums, complete AP/midpoint hypergraph
equality, unique middles and every583,488 four-point subset. It also verifies
the saved coordinates equal the actual parent restriction. Translation by
1-min(x) gives positive integers without altering APs/differences. These are
standalone union hosts, not arbitrary prescribed-coordinate global extensions.

Every one of96 underlying graphs passes linearity, degree<=3, full F7 absence
and hereditary checks. A reused independent exact hitting-set oracle gives
tauR6,tauH7 for rank one and tauR8,tauH9 for rank two; hence selected-center k=0.
Excluded graphs are not arithmetic examples despite their graph-only minima.

## Local exclusion proof and directly checked maps

Nonrealizability of a larger parent union does not imply that of a smaller
restriction. Instead, each negative target has an explicit injective map of
an independently reverified local forbidden AP pattern into its mandatory
edges. Extra edges/components cannot undo forced coordinate identities.

Pattern A on ten vertices is036,012,345,678,{1,4,9},{2,7,9},{5,8,9}.
Pattern B on16 vertices consists of five disjoint blocks0..14, connectors036
and{1,9,12}, and center edges{0,10,15},{2,13,15},{11,14,15}.
Eight rank-one negatives receive checked10-to18 maps of A. Sixteen rank-two
negatives receive checked16-to24 maps of B; the prior local maps are inverted
and relabeled, then every mandatory-edge image is checked directly.

Distinct coordinates and distinct sums of distinct-index pairs are necessary
for a(4,5) realization: a shared-index sum equality forces point collision;
a disjoint one makes four ordered points satisfy u+z=v+w, with at most four
different positive differences. Distinct AP edges therefore cannot share a
midpoint. Exhaust all injective choices of one midpoint per mandatory edge.
Primitive integer elimination and rational back substitution verify complete
kernel bases; identical coordinate/pair-sum coefficient vectors force forbidden
equalities in every real solution. The separate checker reruns both proofs:

|Pattern|Complete assignments|Rank|Coordinate collisions|Pair-sum collisions|
|---|---:|---:|---:|---:|
|A|282|7|30|252|
|B|4149|10|432|3717|

All4,431 assignments/ranks/reasons/offending indices are retained. The prior
fixed16-coordinate algebra is used exactly on B. For A it is used with six
explicit isolates: their unit directions and zero effects on original points
are checked before projection to the complete three-dimensional kernel. It is
never applied or truncated onto an18/24-point host. Complete kernels and
exhausted necessary midpoint choices exclude every integer(4,5) realization.
This reuses earlier independent AI algebra/cover libraries explicitly; it does
not claim a third team, human review or formal certification. Shared new code
between producer/checker is limited to CLI/evidence I/O.

## Updated stored-domain coverage

coverage.jsonl changes exactly96 row outcomes/evidence links and two domain
summaries in the preserved PR28 ledger. The other4,392 raw-row entries and
all58 source-record entries are unchanged. Literal identities, original
arithmetic statuses and raw row hashes are preserved. Final counts are4,488
stored row instances:3,264 filtered,1,024 integer,200 excluded, zero unmapped.
remaining-gaps.jsonl is empty. The old4574-line ledger and96-gap file remain
unchanged as historical evidence; each new link points to actual certificates
and its separate mathematical verification record.

This is coverage of the declared27 canonical top-level tables, not arbitrary
nested arrays, distinct graph classes, arbitrary ranks or all possible hosts.
No individual count implies simultaneous recovery. Both assignments and
universal weighted closure remain open; the numerical ledger is unchanged.

## Reproduction

Python3.12.16 standard library, assertions enabled, no packages installed:

```sh
python3 -I -B scripts/restrict_rs0004_core_low.py
python3 -I -B scripts/verify_rs0004_core_low.py
python3 -I -B scripts/update_rs0004_core_low_coverage.py
```

All exit0 with empty stderr. Nine base inputs plus stage-specific logs are
SHA-pinned before use. Each manifest retains actual interpreter/version/argv,
source/input/stdout/stderr raw+LF hashes and exit. Default replays compare all
certificate/proof/coverage bytes and the empty remaining-gap file. CI pins
all four new executable sources before running the three stages.

|Artifact|SHA256 of LF bytes|
|---|---|
|Input pins|1cd51f31b6d9422d903278c6f7bce05786ab66630a335eeef12b0a69ab464c61|
|Certificates|b3351f67852df58e0d77836e098978c56fd34efd575dcf5b32a7386c9b806e04|
|Separate math verification|d1aced3cae4be2da242574c8f98d31a24246ff1a2e7d9e8f95942ffc3627a8d9|
|Updated coverage|c87afaf74ad978ce73910b830c68a389b48ba9714d0aeacf29e4c14c9f339537|

## Next bounded audit

Test finite tightness of the E15 scoped individual-obstruction count in
docs/phase-reports/RS-0004_MIXED_CHARGE_HANDOFF.md at817c171f,
LFc41265d0ebd225e1d0b69242ff0cf4fc0de5b34cdef155740dc883e7a9a7364a.
Candidate target is(r,a,e,b)=(1,2,1,4), y=z=0, combining one rank-one tree,
two CORE8s and one EXT14 through already verified local building blocks.
This is an unverified next candidate, not a supplied witness. Require actual
full-host integer coordinates/all geometry, all host/selected-center hypotheses,
individual minimum-cover obstruction checks and exact tau/k. Keep a count
equality witness separate from a lower bound on joint recovery or a global
weighted theorem. Record any failed assembly rather than assuming disjoint
component coordinates combine automatically.

Existing coordinator computation/audit under standing authorization only;
assigned Medium/High desktop execution is not attested. Prior specific worker-
status access/dispatch hold remains unchanged, without retry/bypass, repeated
alert, additional workers/model substitution, spending, own approval, automatic
merge, outside contact or an unauthorized later phase.
