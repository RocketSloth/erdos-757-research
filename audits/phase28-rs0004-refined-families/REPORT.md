# Refined E15 equality-family proof and exact checks

A supplied proof constructs integer (4,5) hosts attaining the scoped E15
obstruction-count expression for every nonnegative r,a,e,y,z with a>=y,
e>=y+2z and r+a+e>0. It includes positive y and z simultaneously and computes
the actual family credit k=e-z. The hosts are generally disconnected and
have positive weighted slack. This is a constructed-family theorem supplied
for distinct review, with AI proof audit and reproducible finite premises;
it gives no bound on recovery for arbitrary hosts and no universal density
improvement. All original reports and prior finite/conditional scopes remain.

Full statement and self-contained proof: [PROOF.md](PROOF.md). The proof
contains the uniform gluing argument, literal six-atom table, host/cover/
individual-obstruction preservation and all count identities. The finite
tests below support its application; they are not a proof by extrapolation.

## Construction

Research source:817c171f997f62960ea675a69a0991f313bfbebe.
Evidence/branch base:6b7acf875b40c7f0e77ac70c0e2f41da6ecc94e8 (PR32).
The frozen input inventory is the PR32 next-refined-family-inputs.json;
every one of its seven source/proof/data hashes is checked before execution.

The four original atoms are copied literally from PR31. New atoms use PR20
IC record0 and PR32 I-E-I record3531 (raw rows[28,28,56]); their integer
coordinates are translated to start at1. No independent pair witnesses are
assumed to combine on shared components: the I-E-I source already has an
actual full31-point certificate. The new construction only glues whole
verified atoms, using B=4M+6 and x -> B^(2j)(B+x).

With p=floor((a-y)/2),epsilon=(a-y) mod2,q=e-y-2z, use multiplicities
r tree, p CORE8-pair, q two-center EXT14, y IC, z I-E-I, epsilon bare CORE8.
The proof obtains b=t=r+p+2e-z, tauR=3r+6p+5q+8y+10z+3epsilon,
tauH=4r+7p+6q+9y+12z+3epsilon and k=e-z. Each selected center stays
individually obstructed. These identities compute actual minima by disjoint
union of checked atoms; the result does not assert universal attainability
inside a prescribed host or given coordinates.

## Checks and their independence

The separate checker imports neither producer, submitted solver nor old
gluing verifier. It explicitly reuses the older pinned independent hereditary
matching library. Shared new code is CLI/hash/evidence I/O only. It directly
checks all six literal atoms, all46,571 atomic four-point subsets, exact
integer/AP/pair-sum data, connectedness, F7 via all five-edge subsets,
linearity, degree, center hypotheses/maximality, hereditary matching, residual
component types and complete products of component minimum-cover families.
A separate complete uncovered-edge recursion returns explicit host minimum
covers and proves the six tauH values without trusting prior summary fields.

Fifteen actual examples include y-only, z-only, simultaneous positive y/z,
incidence-boundary/interior cases, both parities, multiple IC/I-E-I copies,
tree copies and the four old atoms alone. Sizes range8–89. Direct geometry
tests all9,754,613 four-point subsets, every distinct point-pair sum and the
complete AP/midpoint set. Every exact global AP component is the expected
whole atomic copy. Full-host hypothesis/cover/obstruction conclusions then
use this checked disjoint decomposition and the uniform union proof; the
checker does not claim exhaustive five-edge/matching tests on each large
union. Explicit residual and host minimum covers are recorded for every
example, with their lower bounds supplied by exact atomic minima/additivity.

All2,149 feasible tuples with0<=r<=4,0<=a,e,y<=7,0<=z<=4 pass independent
atom-sum/count/credit algebra. Five invalid-domain controls are rejected.
These are finite algebra controls, not the uniform parameter proof. Prior
PR31 signed-form/mixed-four adversarial checks and negative controls are
preserved unchanged and are run by the inherited CI workflow. The new proof
was re-audited directly: coefficient bound/integer leading coefficient,
all comparison types including shared endpoints, every mixed-four split,
exact AP decomposition, atomic hypotheses, cover products and parity/budget
boundary cases were checked before publication.

## Reproduction and immutable evidence

Python3.12.16, standard library, assertions enabled:

```
python3 -I -B scripts/construct_rs0004_refined.py
python3 -I -B scripts/verify_rs0004_refined.py
```

Code was inspected before isolated execution. Both default replays compare
complete regenerated output bytes with frozen logs. `--record` refuses to
overwrite an existing log/manifest. Evidence retains full coordinates,
minimum covers, exact source/proof/input pins, executable/version/argv,
exit0, empty stderr and raw/LF hashes. No installs, external data, random
draws or remote scripts are used. New CI pins the supplied proof and all
three new executable files before running both default commands.

| Artifact | LF SHA256 |
|---|---|
| Supplied proof | aa6e9425251d89ff01750d0d2ace1ac4ce51d0ec0eb5a3ae24d56574e9af6e4d |
| Construction output | 7c5c8a2e81c7d96f0d7e4d38a23d38dcc630def4668d484153ed4880eef987de |
| Separate checker output | f39eafdad81daedb3b61fc80d9bf6567db523578f29d59b1eb78e6185d7df3fa |

## Limits and next useful frontier

Weighted slack is51r+85p+350q+419y+453z+69epsilon>0. Moreover the
pre-recovery part of the existing SL3 ledger is already positive:

    sum(gamma_K)-106t = 102r+170p+100q+238y+306z+138epsilon > 0.

This follows from gamma_K=2W(K) for the literal residual atoms. Consequently
these equality families do not stress the low-slack routed-pool problem;
count sharpness cannot close that gap. The numerical ledger, mixed/global
recovery and universal weighted inequality remain open. Independent
human/formal validation, arbitrary connected-parameter sharpness and
prescribed-coordinate extension remain separate.

Next bounded coordinator proof/audit should return to RS0003's singleton-rich
short-loss frontier at source1d760097, rather than generate more count-equality
examples. A precise local candidate is the exact expected excess cost of
singleton-triple requests: enumerate multisets of the seven nonempty endpoint
groups on three vertices, each vertex used by at most two sponsors, with at
most six total request incidences. Prove or falsify a closed expected-cost
formula, compare it with SL1's I/J envelope and preserve higher-order terms.
These local capacity patterns are not automatically realizable full hosts;
do not infer a host-wide certifying pool, arithmetic realization, mixed
chi<=8/291 or universal bound. The saved resumption handoff supplies exact
source pins and acceptance criteria. Assigned High/Medium execution remains
unattested under the unchanged access/extra-dispatch hold; this is existing
coordinator proof/audit work only.
