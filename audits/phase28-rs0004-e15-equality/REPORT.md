# A verified arithmetic equality point for the scoped E15 count

The proposed equality candidate succeeds. One explicit positive-integer(4,5)
set on43 points has34 AP edges and four individually obstructed selected
centers. Its residual has(r,a,e)=(1,2,1), y=z=0, so E15's scoped count bound
equals4 and is attained. Exact cover calculations give tau(R)=14,tau(H)=17,
T-size4 and joint recovery k=1. This is one disconnected arithmetic witness;
the count equality supplies no new general joint-recovery or universal bound.

## Frozen sources and provenance

The audited statement is docs/phase-reports/RS-0004_MIXED_CHARGE_HANDOFF.md at
research817c171f997f62960ea675a69a0991f313bfbebe, LF
c41265d0ebd225e1d0b69242ff0cf4fc0de5b34cdef155740dc883e7a9a7364a.
The bounded audit starts from PR29 1e156c832863b6d6650f651a847932433281f9d7.
Six exact inputs are pinned before use: that statement, the CORE8 constructor,
the prior independent cover library, the recovery CORE8-pair witness, the
internal EXT14-pair witness and the low-rank restricted witness. Original
sources, earlier coverage tables and failed bounded searches are unchanged.

Existing local coordinator computation/audit under standing PhaseXXVIII
authorization performed this work. It is not resumed assigned Medium/High
desktop execution, a third team, human/formal certification, approval or merge.
Prior independent cover code is explicitly reused. Shared new code between
constructor and checker is CLI/evidence I/O only.

## Exact labeled host

Write CORE=(012,234,145,356,067), EXT=CORE+(789,{8,10,11},{9,12,13}),
and TREE=(036,012,345,678). The three disjoint full-host blocks are:

|Block|Local vertices|Mandatory AP edges|Selected centers|Global offset|
|---|---|---|---|---:|
|Tree+center|0..9|TREE+{0,4,9},{1,7,9},{2,8,9}|9|0|
|Two CORE8s+center|0..16|CORE, CORE+8, {0,4,16},{7,15,16},{8,12,16}|16|10|
|EXT14+two centers|0..15|EXT+{0,4,14},{7,10,14},{8,12,14},{6,9,15},{10,12,15},{11,13,15}|14,15|27|

Thus H has43 vertices,34 edges and T={9,26,41,42}. Its three connected
components have sizes10,17,16. Vertex deletion R=H-T has four components:
TREE on0..8, CORE8 on10..17, CORE8 on18..25 and EXT14 on27..40. There are
no isolated residual vertices or other endpoint-supplying component types.

construction.jsonl contains all43 actual integer coordinates, all34 midpoint
labels, all edges/T, raw construction coordinates and the translation making
the minimum coordinate1. Local midpoint assignments come from frozen verified
building blocks. The constructor solves a new exact rational-kernel system on
all43 points simultaneously and validates the resulting integers. It does not
paste independently chosen coordinate lists or assume disjoint numeric unions
avoid new AP/difference coincidences. One fixed midpoint assignment succeeds;
no exhaustive realization search is claimed.

## Separate geometry and host-hypothesis checks

The checker imports neither the constructor nor the submitted arithmetic
solver. It reconstructs literal edges and directly verifies43 distinct positive
integers,903 distinct pair sums, exact AP/midpoint hypergraph equality,34 unique
middles and all123,410 four-point subsets with at least five positive distances.
It also checks linearity, maximum degree3, degree3 at all four selected centers
and at most one selected center per edge. The set T is maximal with respect to
adding another degree-three vertex, although E15 does not require maximality.

Every one of278,256 five-edge subsets is checked for the F7 degree pattern
(3,2,2,2,2,2,2). In a linear3-graph this detects precisely the mandatory F7
configuration used in the source. Heredity is checked by903 deleted-vertex-pair
Hall matchings of all34 edge nodes to distinct remaining vertices. This is
equivalent to m(S)<=|S|-2: a violating induced edge family fails Hall after
deleting two vertices of S, while Hall after every deletion implies the bound
for every vertex subset. The source's full F7/hereditary premises are retained.

## Exact minimum covers and individual obstructions

Complete cardinality-by-cardinality enumeration of each connected component
proves its minimum cover value, independently of the constructor and the reused
forced-cost algorithm. All residual minimum-cover families are retained:

|Residual component|tau|All minimum covers|
|---|---:|---:|
|TREE|3|19|
|First CORE8|3|13|
|Second CORE8|3|13|
|EXT14|5|73|

The three full-host components have tau4,7,6 and33,361,6 minimum covers,
respectively. Cover numbers add across the verified component partition, giving
tauR14,tauH17. One explicitly verified minimum host cover is
{0,1,3,8,10,11,13,17,18,19,21,27,31,33,34,38,39}.

For each selected center the checker lists its three disjoint free pairs,
its touched residual components and every possible local minimum-cover hit
mask. It tests19 tree minima for center9, all169 pairs of CORE8 minima for
center26, and73 EXT14 minima for each of41,42. No hit mask equals111. Untouched
components cannot supply an endpoint, and global residual minima are exactly
products of component minima. Therefore all four centers are individually
obstructed in R, as required by the actual source definition.

The classes are tree-only1, CORE8-pair1, EXT14-internal2. Hence r1,a2,e1,
y0,z0,b4. Both the refined and coarse E15 expressions equal
1+floor(2/2)+2=4. The tree, CORE8-slot and EXT14-slot capacities are all
saturated at this parameter point. No claim of tightness for positive y/z,
connected hosts or all parameter values is supplied here.

## Joint cover profile remains separate

A second exact calculation uses the pinned independent all-cover forced-cost
tables and all6,561 endpoint routes across the16 omitted-center subsets.
For U subset T, the additional residual cost is exactly

    c(U)=1[9 in U]+1[26 in U]+1[U intersects {41,42}].

All16 cases/routes are retained. Thus
tauH=tauR+min_U(4-|U|+c(U))=14+3=17, agreeing with direct complete cover
enumeration. Consequently k=4-(17-14)=1 while the individual-obstruction count
is b4. Weighted slack88n+53m-300tauH is486>0. This is not a weighted
counterexample, a new numerical bound or a general count-to-recovery theorem.

## Reproduction and evidence

Python3.12.16 standard library, assertions enabled, no packages installed:

```sh
python3 -I -B scripts/construct_rs0004_e15_equality.py
python3 -I -B scripts/verify_rs0004_e15_equality.py
```

Both default replays exit0 with empty stderr, comparing complete saved output.
Manifests retain actual interpreter/version/argv/exits and all source/input/
stdout/stderr raw+LF hashes. Construction saves the full integer host and
provenance. The separate log saves complete residual minimum-cover families,
full-component cover counts/witnesses, every individual hit-mask census and
all16 joint-cost profiles. CI pins all three new executable sources before
running both stages. The earlier13 verifier jobs remain separate evidence.

|Artifact|SHA256 of LF bytes|
|---|---|
|Input pins|34c181f699356038a25f091e607bcb25d8f47360c24a3c73045e449dca9384df|
|Constructor|8d9379958575d87e4724955148b91ba7ca64aa9fe6e4047346c9e7bac2ee0229|
|Construction stdout|f0572863aeb6c414143a563e44356a0868bbb604acc93cc031acdf99267aad5e|
|Separate checker|739e0faa52e30066066db80013851f3a02e208f32e883eb6adc12069e82cec04|
|Separate stdout|0290baf0c148cf2f8702efa7d249882e82c5dd36bb06ac4e10a2524ed5ef1d48|

## Next bounded proof audit

Investigate an explicit arithmetic disjoint-union lemma. Candidate: for finite
integer(4,5) sets A_j contained in[1,M], B=4M+6 and
A'_j={B^(2j)(B+x):x in A_j}, the union is(4,5) and its AP hypergraph is the
disjoint union of the original AP hypergraphs. This candidate is unproved
here. Prove or falsify every signed-distance/coordinate separation condition,
including the3+1 four-point split, and preserve adversarial tests/counterexamples.
If valid, audit its precise implications for E15 equality families built from
the verified blocks; do not extrapolate from this single43-point realization
or infer a new joint/global recovery or universal density bound.

Both assignments and global/universal research obligations remain open. The
specific worker-status access/dispatch hold is unchanged, with no retry/bypass,
repeated alert, additional model/paid worker/spending, own approval, automatic
merge, outside contact or an unauthorized later phase.
