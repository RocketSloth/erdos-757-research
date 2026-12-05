# Exact finite arithmetic classification of all80 EXT14 internal pairs

Of the80 two-center internal-pair candidates,72 have joint integer-coordinate
certificates. The other8 have an independently exhaustive exact obstruction
to any(4,5) integer realization. Every underlying graph has exact recovery k=1;
only the72 realizable ones supply arithmetic hosts. The initial512-trial pass
is preserved below, including its8 then-undecided statuses; the complete
obstruction in the final section supersedes those arithmetic-unknown verdicts.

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

## Initial512-trial pass, preserved

| Domain | Graphs | Integer certificates | Undecided at512 | n | m | tau(R) | tau(H) | k |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Submitted II survivor list |80|72|8|16|14|5|6|1|

All80 exact forced-extra profiles are(0,1,1,1) for kept-out center masks0,1,2,3.
Keeping a center out of the cover means covering its star through residual
endpoints. Routing both stars jointly costs only one extra residual cover
vertex. Thus tau(H)=tau(R)+1 and k=tau(R)+2-tau(H)=1. This finite result does
not justify a general count-to-recovery rule or global packing theorem.

The eight initially undecided indices are45,55,65,75,76,77,78,79. Each exhausted512
full-host orientations in the pinned order; that budget alone gives no nonrealizability claim.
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

## Complete independent obstruction for the remaining8

All8 rows are in one orbit under residual EXT14 automorphisms and optional
center exchange. The independent verifier explicitly checks a full16-vertex
edge-preserving permutation from each to row45; these maps are recorded in
the final line of `orientation-obstructions.jsonl`. Thus one representative
suffices. An attempted shortcut transporting a positive certificate from the72
failed: these8 form their own orbit. No unproved symmetry cut is used in the
orientation enumeration for row45.

Row45 has pairs((0,8),(10,12),(11,13)) at14 and
((4,9),(10,13),(11,12)) at15, in addition to EXT14. In any realization each
of its14 AP edges has one of its3 vertices as middle. A(4,5) set has distinct
coordinates and distinct sums of distinct-index pairs: a collision between
disjoint pair sums makes the four ordered points satisfy u+z=v+w, giving at
most4 different positive distances among them. Shared-index pair-sum equality
already makes two coordinates equal. Two different APs cannot share a middle,
since their endpoint sums would then be equal. Consequently all injective
middle choices must be considered, and no other choice can yield a(4,5) set.

`scripts/prove_rs0004_internal_pair_obstruction.py` imports no submitted solver
or arithmetic routines. It recursively enumerates *all3232* injective middle
choices directly on the full14-edge host, without component viability filters.
For each it uses primitive-integer elimination in descending columns, followed
by rational back-substitution, to construct a complete nullspace basis of the
AP equations x_a+x_b-2x_m=0. Free-coordinate identity, all original equations
and echelon rank are checked; every rank is14, so each solution space has
dimension2. Every assignment forces either a coordinate collision(692 cases)
or a distinct-pair-sum collision(2540 cases). These identities hold for every
real solution of the respective equations, and hence exclude any integer
(4,5) realization. Every orientation, rank, reason and offending vertex/pair
indices is retained, rather than merely a final counter.

The complete-basis argument is elementary: nonzero echelon pivots give14
independent equations; the2 free coordinates and back-substituted vectors
parametrize every solution. Equal coefficient vectors therefore imply equal
linear forms on the entire solution space. The collision tests are sufficient
obstructions, so no claim about extra APs or a search-radius cutoff is needed.
Three previously certified positive orientations(II indices0,1,20) pass the
same independent algebra routine as controls.

The distinct submitted rational-kernel code also exhausts row45 in a4096-budget
replay, stopping after3200 viable-component full-host orientations:660
collision and2540 pair-sum failures, with no witness. Its component filter
excludes the additional32 collisions seen by the independent full enumeration.
The independent3232 enumeration is the nonexistence justification. The extended
source replay and manifests are retained separately from the initial512 pass.

Reproduce the final stage with:

```sh
python3 -I -B scripts/replay_rs0004_internal_pair45.py
python3 -I -B scripts/prove_rs0004_internal_pair_obstruction.py
```

Both commands exit0 with empty stderr. CI pins their source and compares full
golden outputs, including all3232 obstruction rows and the8 explicit maps.
Exact raw/LF hashes, Python version, argv and exits are retained in
`extended-manifest.json` and `obstruction-manifest.json`.

| Final-stage artifact | SHA256 of LF bytes |
| --- | --- |
| Extended source replay |02affb91524a38b1f0de78251ba59b5ac0e14c8fd16663edd0481222ab4c9dec|
| Extended source stdout |2aac860afc5a6b83dc6f720746fdd747feec1cbbdba50e3a1df8dfa6e1a6c4e2|
| Independent exhaustive verifier |1cebebd63ca56cb75554fd583a40782ca2fbccd7229e39abdd614e3db22a412f|
| Full independent obstruction stdout |93310df2c42faea3515dc5bc6a3a73fb900b9a007cf4f92016d72719597843ce|

This completes this80-row finite arithmetic list:72 realizable,8 excluded.
Next inventory and analyze the separate16 older individual/internal undecided
rows at their exact source pins. They are not reclassified by this two-center
result. General joint recovery, universally good routed pools and the universal
weighted inequality remain open. This is exact finite computation and AI audit,
not independent human or formal certification.
