# Bounded arithmetic validation of all80 submitted EXT14 internal pairs

Of the80 two-center internal-pair candidates,72 now have joint integer-coordinate
certificates. Eight remain undecided after512 full-host midpoint trials each.
Every one of the80 underlying graphs has exact recovery k=1. For the eight
undecided rows, this is a graph calculation, not a certificate of integer realization.

## Scope and provenance

This is bounded computation and adversarial validation by the existing local
Codex coordinator under standing PhaseXXVIII authorization. It is not execution
of a newly dispatched/resumed Sol Medium worker, independent human review,
formal verification, approval or merge. The prior worker-status access hold
remains unchanged; no model substitution or new paid capacity is asserted.

Frozen research source is PR15 `817c171f997f62960ea675a69a0991f313bfbebe`.
The input is the II case of `audits/phase28-rs0004/ext14-pairs.jsonl`, already
combinatorially audited in PR18. Filter its1128 candidate rows for linearity,
degree capacity, no full-host F7 and no hereditary failure:80 survive. Indices
here are zero-based in that filtered list, preserving the source order. Both
centers' exact three attachment pairs are retained in `arithmetic.jsonl`.

The residual is one EXT14, edges012,234,145,356,067,789,{8,10,11},{9,12,13}.
Append centers14,15 and their six star edges. Both stars are individually
obstructed at every minimum residual cover. This list is distinct from the
16 older undecided individual/internal arithmetic rows and from PR20's32
IC/IE mixed-pair hosts. None of those older rows is silently reclassified here.

## Exact results and limits

| Domain | Graphs | Integer certificates | Undecided at512 | n | m | tau(R) | tau(H) | k |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Submitted II survivor list |80|72|8|16|14|5|6|1|

All80 exact forced-extra profiles are(0,1,1,1) for kept-out center masks0,1,2,3.
Keeping a center out of the cover means covering its star through residual
endpoints. Routing both stars jointly costs only one extra residual cover
vertex. Thus tau(H)=tau(R)+1 and k=tau(R)+2-tau(H)=1. This finite result does
not justify a general count-to-recovery rule or global packing theorem.

The eight undecided indices are45,55,65,75,76,77,78,79. Each exhausted512
full-host orientations in the pinned order; there is no nonrealizability claim.
The bounded pass tested4540 full-host orientations in total:72 successes and
4468 failed trials, with each row's failure-category counts retained. Component
viability precomputation is separate from that full-host trial count.
There are zero results labeled impossible. The weighted expression
88n+53m-300tau equals350 for each certified16-point integer host; this is
finite evaluation, not a universal bound.

For72 rows the full integer coordinate list and every edge midpoint are
stored. Negative coordinates cause no restriction: translating by1-min(x)
gives positive integers while preserving all APs, pair-sum equalities and
differences. No floating point or heuristic feasibility verdict is used.

## Separate validation and exact cover argument

The replay uses the previously inspected/pinned rational-kernel solver from
the research source. The separate checker never imports that mathematical
solver. It reuses only the inspected, SHA-pinned *independent* PR20 audit
library for direct arithmetic checks, all-cover superset minima, a distinct
branch-on-uncovered-edge minimum hitting-set oracle, and hereditary matching.
This is a separate implementation from the submitted solver, not a third
independent research team or human review.

For every positive coordinate certificate it checks distinct integer
coordinates, every distinct-index pair sum, every3-subset AP and its exact
middle, equality with the complete intended edge/midpoint list, uniqueness of
middles and the(4,5) difference condition on all4-subsets. These checks exhaust
131,040 four-point subsets. For all80 graphs it checks linearity, degree<=3,
independent incidence of the selected centers, full-host F7 absence by all
five-edge subsets, and hereditary e(S)<=|S|-2 by matching after each vertex-pair
deletion. As established in the prior audit, on a linear3-graph a five-edge
degree sequence(3,2,2,2,2,2,2) is exactly the centered F7 signature, and the
vertex-pair-deletion matching condition is Hall's equivalent union-slack test.

All covers of EXT14 are enumerated, including covers larger than its minimum5.
For each forced subset the superset-minimum table gives the smallest containing
cover. For each kept-out center mask the checker exhausts all endpoint choices
(64 routes for two stars). Let c(K) be the cheapest extra residual cover cost
for those stars. Every cover of H is represented by a center choice and routes
through its covered residual endpoints; conversely every such choice covers H.
Therefore tau(H)=5+min_K(2-|K|+c(K)). This yields6 on all80 rows, and the
independent direct host hitting-set optimization agrees. Positive rows also
pass the earlier independent checker end to end. The eight arithmetic-unknown
graphs retain separate status throughout; no fictitious coordinates are supplied.

## Reproduction and retained evidence

Python3.12.16 standard library, assertions enabled, no packages installed:

```sh
python3 -I -B scripts/replay_rs0004_internal_pairs.py
python3 -I -B scripts/independent_rs0004_internal_pairs.py
```

The replay verifies source/input SHA pins before executing, then compares its
entire stdout against the retained log. The separate checker pins its
independent library and input, checks every result's status/budget/failure
accounting, and emits the full80-row cover/status table. CI pins both new
scripts and compares that entire output with `independent.jsonl`. No runtime
Git history is needed. Both local commands exited0 with empty stderr.

Manifests retain exact argv, Python version, source/input hashes, exits and
raw/LF stdout/stderr hashes. Files are stored as canonical LF. Key LF hashes:

| Artifact | SHA256 |
| --- | --- |
| Replay source |9fc5fa467ffdca06d1920d57436a05693bd309d3a4bd435ea99958c1f8c8972b|
| Replay stdout |05d80110d7cfd43dcacbd0561ce231e9ef9bea89207cc0b8eec7939af3e9a910|
| Separate checker |a4b5ceb074cc926a6fd2aed573b0c43cf384b41e020050b1455f3d08a067aeb4|
| Separate stdout |38e7663cdc4a2c04588d7a0dd7e405d61574fda46707af636cf65454a1608bde|
| Prior independent library |22d93d0185f298071e5887cda7cf13013b2e6f91fd51b0467876c0dd89f92cd8|

## Next bounded task

Analyze the eight unresolved II rows at the same pin, retaining this512-budget
pass as history. A larger bounded pass must retain failures and classify
exhaustion as undecided; nonexistence requires complete orientation coverage
and a separately audited exact obstruction/certificate. Keep the older16
individual/internal undecided rows distinct. General joint recovery, the
universally good routed pool and the universal weighted inequality remain open.
