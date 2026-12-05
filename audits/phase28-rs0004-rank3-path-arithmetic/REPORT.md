# Finite arithmetic classification of the96 internal rank-three-path candidates

All96 admissible internal candidates now have an arithmetic verdict:72 have
full30-point integer-coordinate realizations, while24 contain a checked
forbidden10-point AP pattern and cannot occur in a(4,5) set. The source's
untested arithmetic flag is preserved as history. This is a finite local-host
classification, not a general recovery theorem or a new universal bound.

## Source, exact domain and attribution

Research source is PR15 `817c171f997f62960ea675a69a0991f313bfbebe`.
Input `audits/phase28-rs0004/core-tree-rank3-path.jsonl` has LF hash
8566de14b6a1ba708951fb72fc8e18acff93a1340415e1a18fc3e1bdd0b2596e.
Its219 complete combinatorial obstruction rows were audited in PR18.
Filtering degree capacity, no full-host F7 and no hereditary failure leaves96
tree-internal rows,0 cross rows and0 CORE8-internal rows; arithmetic_tested
was0. This report treats precisely those96 rows, without rerunning or extending
the earlier cross-interface census. Raw row indices refer to that219-row list.

The residual is CORE8 on0..7 and a21-point tree on8..28, with new center29.
Locally, the tree has seven disjoint block edges(3i,3i+1,3i+2), i=0..6,
plus connectors036,{1,9,12},{4,15,18}. These expand block triples012,034,156.
Append local center21 and the three attachment pairs from the selected row.
The complete local22-point host and the full CORE8-union30-point host are
checked against these literal labels. The source helpers in this branch do
not silently reuse a16-coordinate solver on the22-point problem.

This is existing local Codex coordinator computation/audit under standing
PhaseXXVIII authorization, not newly resumed Sol Medium execution or a model
substitution. Mathematical libraries from prior independent AI audits are
explicitly reused and pinned; this is not a third research team, human review,
formal certification, approving GitHub review or merge. The prior specific
worker-status access/dispatch hold is unchanged.

## Results

| Scope | Integer realizations | Excluded by exact obstruction | Still unknown |
| --- | ---: | ---: | ---: |
|96 admissible path-tree-internal source rows|72|24|0|

The labeled candidates fall into14 orbits under256 checked tree automorphisms
fixing the center. Ten representative searches succeed within256 injective
middle choices; four reach the bound. The1037 total trials and failure counts
are retained in `search.jsonl`, including24 *then-undecided* host records.
Those cutoffs are not the exclusion proof: the independent forbidden-pattern
argument below supplies the final negative verdicts.

Representatives17,21,23,24,33,36,38,89,94,103 supply the72 positive rows by
explicit checked vertex maps. Representatives40(size16),83(size2),87(size4)
and92(size2) give the24 excluded rows. Full raw-row lists/maps are retained,
and the separate checker validates every one of the96 rows individually.
No isomorphism/completeness assumption substitutes for checking row coverage.

For each positive row the full source host has n30,m18,tau(R)10,tau(H)11,
k=1-(tau(H)-tau(R))=0. The same graph cover values hold combinatorially on the
excluded24 graphs, but those are not arithmetic examples. These finite
individually obstructed witnesses do not refute a correctly scoped global
credit statement or the universal weighted inequality.

## Positive construction and separate direct validation

The inspected/pinned submitted exact rational-kernel code is called with
dimension22 for local construction, then dimension30 for the prescribed
CORE8+tree+center union. It chooses one fixed valid CORE8 middle assignment,
combines it with the successful local assignment, and constructs full integer
coordinates from the exact combined kernel. Explicit graph maps transport
these certificates to all72 labeled rows. Complete coordinates and middles
are retained, not merely feasibility assertions. Negative coordinates may be
translated by1-min(x) to obtain positive integers without changing any APs or
differences. These are new standalone union realizations, not extension into
a larger host with already fixed coordinates.

The separate checker imports no submitted mathematical solver and does not
import the new producer's geometry/orbit helper. It derives all96 candidate
rows directly from the pinned source and literal tree. It checks all72 full
integer-coordinate lists, distinct pairs' sums, every3-subset AP/middle,
equality with the entire prescribed18-edge hypergraph, unique middles and
all1,973,160 four-point subsets. It separately checks the ten local representative
certificates on73,150 four-point subsets. Every22-vertex map is checked
against the complete local edge sets. It also verifies linearity, degree<=3,
F7 absence and heredity on all96 full graphs and computes exact cover minima
using the pinned prior independent hitting-set/matching library. No new third
implementation/team is implied by reusing that library.

## Complete10-point obstruction and explicit embeddings

The forbidden graph has local vertices0..9 and seven AP edges:
036,012,345,678,{1,4,9},{2,7,9},{5,8,9}. This is the claw-plus-center pattern
already excluded in the original follow-up; here its exclusion is independently
rechecked, with every middle assignment and obstruction retained.

A(4,5) set has distinct coordinates and distinct sums of distinct-index pairs.
A disjoint equal-pair-sum relation gives u+z=v+w on the four ordered points
and at most4 different positive distances; a shared index gives point collision.
Different AP edges therefore cannot share a midpoint. The checker enumerates
all282 injective middle assignments of the seven mandatory AP edges.

It uses only the SHA-pinned independent primitive-integer/rational algebra
library from PR21. Its fixed16-coordinate implementation is applied solely
to this10-point graph padded with six explicit isolates, not to a22-point
system or a truncated host. For each assignment it checks rank7, the six
isolate unit directions, and zero isolate coefficients on the first10 points.
Removing those six zero coefficient columns leaves a complete3-dimensional
kernel for the10-point AP equations. All assignments force a coordinate
collision(30) or disjoint-pair-sum collision(252). Complete kernel bases make
these equalities hold for every real solution, excluding any(4,5) realization.
The prior library's equation/free-coordinate checks remain enabled.

For every one of the24 negative source rows, an explicit injective10-to22
vertex map sends all seven forbidden edges into mandatory local-host edges.
All maps are checked directly and retained in `independent.jsonl`; no induced
copy is required. Any(4,5) realization would restrict to a realization of that
forbidden pattern, an impossibility. Extra edges or external components cannot
remove those forced equalities. Each positive source row is also checked to
contain no such embedded pattern. No search-radius or256-trial cutoff is used
for nonexistence.

## Reproduction and evidence

Python3.12.16 standard library, assertions enabled, no packages installed:

```sh
python3 -I -B scripts/replay_rs0004_rank3_path_arithmetic.py
python3 -I -B scripts/independent_rs0004_rank3_path_arithmetic.py
```

Both exit0 with empty stderr. Source/input/library pins are verified before
executing the inspected code. Manifests retain exact argv, Python version,
exit codes, source/input and stdout/stderr raw+LF hashes. Golden outputs retain
all14 bounded searches,96 raw-row records/maps,72 full certificates,282 minimal
obstructions and96 final individual verdicts. CI pins all3 new source files,
runs both replays and compares complete output; source exports need no historical
Git objects. All earlier failure/correction records remain preserved.

| Artifact | SHA256 of LF bytes |
| --- | --- |
| Geometry/orbit helper |6c576f2dfacf57ebb7263e6ab36e00a1b7eb9d11ba756ab3b9fbec252f082943|
| Construction source |d63cccc7aacc11e0cc89bee0a837090c4309194b609a660e4b5a810c68bb3003|
| Construction stdout |4a6e5f6bacf81d1424e06f6599c6e8276dfbe6f271a001e3187fb56bb16408a6|
| Separate checker |757210d76660ad27c22c0e479cfd461e1805d025f7a66b2c05dda94197abe16c|
| Separate stdout |ed4f0c7d56e24e0a9c284d705c97d59fdba83ced462e22442b470fabb6f0563a|

## Next bounded task

The separate rank-three *star* table core-tree-rank3-star.jsonl at817c171f
(LFd87937d78e6992812083f61682c20481868a08f3d4428ed0290d471f90fc6346)
also has219 obstruction rows,96 admissible tree-internal survivors and arithmetic
untested. Its block connectors012,034,056 differ from this path's labels.
Verify that template and classify it separately, reusing only checked embeddings
or actual certificates. Rank-four/internal and general simultaneous recovery
remain open; no automatic transfer or universal numerical-bound claim.
