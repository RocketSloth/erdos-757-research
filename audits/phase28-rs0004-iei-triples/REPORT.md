# Shared EXT14 triple audit — complete declared finite pool

Sixty-four connected 31-point integer (4,5) hosts attain the scoped E15
obstruction count with a positive EXT14–EXT14 term. This establishes actual
simultaneous realizability for this triple list, beyond the earlier pair
certificates. Each host has three individually obstructed selected centers,
but joint recovery credit k=1. This is a finite exact computation and AI audit;
distinct review remains pending. It supplies no universal density bound or
extension into arbitrarily prescribed coordinates.

## Frozen domain and labels

Research source: `817c171f997f62960ea675a69a0991f313bfbebe` (PR15).
Evidence/branch base: `693e1cefc0b2fdc0367b9acc1c11ff071f1c8b70` (PR31).
The input inventory was prepared on the coordination branch before this audit.

Each residual component is the literal EXT14 with edges
012,234,145,356,067,789,{8,10,11},{9,12,13}. The left copy uses vertices0–13;
the right copy uses14–27. Selected centers28,29,30 respectively carry a left
internal obstruction I, right internal obstruction I, and crossing obstruction E.
For every center attach its three source pairs as edges with that center.
No edge contains two selected centers. Thus n=31,m=25,t=3 for every row.

The domain is exactly the Cartesian product of48 admitted direct EXT14 rows
on the left, the same48 rows shifted by14 on the right, and4 admitted
EXT14–EXT14 crossing rows. There are48*48*4=9216 labeled triples, with no
symmetry quotient. Raw source-row indices are stored in every output row;
the independent checker asserts the full48-index list and cross indices
23,24,55,56. Loop index = ((left ordinal)*48+right ordinal)*4+cross ordinal.
This proves completeness within that declared product, not for arbitrary
residuals or additional selected centers. Original individual/pair tables are
preserved and are not relabeled as triple computations.

## Complete census

| Test | Count |
|---|---:|
| Labeled candidates | 9216 |
| Linear | 3600 |
| Degree at most3 | 64 |
| Both linear and degree at most3 | 64 |
| Full F7-free after those filters | 64 |
| Hereditary edge bound after those filters | 64 |
| Graph survivors | 64 |
| Exact full-host integer certificates | 64 |
| Arithmetic undecided among graph survivors | 0 |

All9152 other rows fail degree capacity (5616 also fail linearity).
The complete output retains their labels, pairs and separate Boolean filters.
No arithmetic assertion is made for these rejected graphs. Their graph
failure already excludes them from the advertised host class.

The producer seeds each surviving host with its previously checked left I/E
orientation from PR20. It then inserts the right internal star and tries at
most27 assignments of its three midpoints, rejecting repetitions. This is a
bounded search, not a complete orientation enumeration. It succeeds for all64
survivors in112 tested full-host midpoint assignments. Every failure count and
all64 actual integer coordinate/midpoint certificates are retained. A seed
certificate alone is not accepted as a triple certificate: the complete
31-variable system is solved and actual full-host geometry is checked.

## Separate exact verification

`verify_rs0004_iei.py` imports neither the producer nor the submitted rational
solver. It explicitly reuses the pinned older independent cover/matching
library, rather than claiming a third team or new implementation of that
library. Shared new code is CLI/evidence I/O only.

It independently reconstructs all9216 labeled hosts and their capacity/linearity
verdicts. It enumerates all3473 subsets of EXT14 through size5, finding precisely
73 minimum covers. All48 internal and4 crossing demands are individually
obstructed, checked directly against the relevant minimum-cover products.

For each of the64 full hosts it checks distinct integer coordinates,465 distinct
pair sums, all4495 point triples and exact AP edges/midpoints, and all31465
four-point subsets. Total direct four-point checks:2,013,760. It checks every
five-edge subfamily for the F7 degree signature (53,130 each;3,400,320 total),
using a different recognition rule from the producer's centered stars.
It also checks linearity, degree, connectedness, independence/maximality of T
among eligible degree-three centers, the literal residual and individual
obstructions.

The hereditary test matches all edge nodes to distinct remaining vertices
after each of465 deleted vertex pairs. This is equivalent to
m(S)<=|S|-2 for every vertex set S of size at least2: the hereditary bound
gives Hall for every edge family after any two deletions; conversely, a
violating S and any deleted pair inside S give a Hall violation. Both programs
implement this finite test separately; the checker reuses its explicitly
identified independent matching implementation. F7 recognition by five-edge
degree signature is exact under the already checked linearity hypothesis.

## Exact cover and count conclusion

Every host has tau(R)=10,tau(H)=12 and k=3-(12-10)=1. The separate memoized
uncovered-edge solver agrees with exhaustive endpoint routing using full
(including nonminimum) residual forced-cover costs. With bits0/1/2 denoting
omitted left-I/right-I/E centers, every host has extra-cost profile

`[0,1,1,2,1,1,1,2]`.

Indeed tau(H)=10+min_mask(3-popcount(mask)+extra(mask))=12.
This records every omitted subset, not merely singleton or pair checks.

For every host, (r,a,e,y,z,b)=(0,0,2,0,1,3). Hence
b=r+floor((a-y)/2)+2e-z=3, and y+2z=e=2. These connected integer hosts attain
the scoped E15 obstruction-count expression and its E17 cross-incidence
constraint at this single parameter point. The weighted slack is
88*31+53*25-300*12=453>0. Count equality and k=1 do not close general mixed
recovery, the weighted inequality, or sharp density5/9. No human/formal
certification, novelty, minimality, priority, merge or approval is asserted.

## Reproduction and preserved evidence

Python3.12.16, standard library only, isolated mode with assertions enabled:

```
python3 -I -B scripts/construct_rs0004_iei.py
python3 -I -B scripts/verify_rs0004_iei.py
```

Both default commands compare complete regenerated output bytes against frozen
JSONL and check all source/input hashes. `--record` creates evidence only when
neither target log nor manifest exists; never overwrite prior artifacts.
The manifests retain executable/version/argv, exact base/source identifiers,
exit0, empty stderr, and raw/LF source/input/output hashes. Code was inspected
before isolated execution. No installs, external data or remote scripts.

Construction LF SHA256:
`7702449c81b28024b2c0592f4025d87b0a8e938e02fda62a545da251f31af0f3`.
Separate verification LF SHA256:
`d004839d1d921aa26cdad407420c73dab40d5bea11035a5647f4fea89364a134`.

## Next bounded proof target, not established here

Combine previously verified tree, CORE8-pair, two-center EXT14, bare CORE8 and
IC atoms with one new I-E-I atom and the supplied PR31 affine-gluing proof.
Investigate all nonnegative r,a,e,y,z with a>=y and e>=y+2z, using
r tree atoms, floor((a-y)/2) CORE8-pair atoms, (e-y-2z) EXT14 atoms,
y IC atoms, z I-E-I atoms, and ((a-y) mod2) bare CORE8s. The prospective
E15 equality-family statement needs explicit cover/obstruction/classification
and gluing proofs, literal source pins and new actual mixed examples. It is
not inferred from the64 triples or pairwise compatibility. Positive y/z
families, arbitrary connected-parameter sharpness and global recovery remain
separate obligations. Both assignments stay open; no assigned desktop model
or resumed worker is inferred from this existing coordinator computation.
