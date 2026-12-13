# Phase XXVIII — RS-0003 initial research handoff

- Date: 2026-12-04 CST
- Base: `7ff8dae06904443f896085ba1aa87e5ef28cc8cf` (merged PR #12)
- Model and environment: `gpt-6.2-sol-high`, existing Windows Cursor session
  `ba764cce-8515-47e2-a2ee-a78b09fc6f26` on `DESKTOP-G77E434`. The background
  worker `bcf8b49a-4a5d-56b8-b33e-f7d2b1519734` is not this session's executor.
- Branch: `research/RS-0003-mixed-simultaneous-recovery`.
- Assignment: [RS-0003 claim](https://github.com/RocketSloth/erdos-757-research/issues/9#issuecomment-7417519537).
- Report: `E:\erdos-rs-0003\docs\phase-reports\RS-0003_INITIAL_HANDOFF.md`.
- Reproduction bundle: this report and standalone `scripts/verify_rs0003_joint_witness.py`.
- Status: first deliverable; author checks only. Local detailed artifacts,
  awaiting separate mathematical review and release clearance. Not a completed
  phase, a review of RS-0004, or authorization to change the baseline.

## Plain-English result

The choice for each residual component is one cover, shared by every center
claiming recovery. In a concrete arithmetic example, every pair of centers can
share a minimum cover, but there is no such cover for all three. In a second
example neither center can use a minimum residual cover; paying for just one
additional residual vertex nevertheless lets us omit both centers, saving one
vertex overall. The first example is entirely in the positive-deficit-component
class. Neither is a counterexample to the weighted inequality.

## Claim ledger and exact model

**RS-0003-JW1 — ESTABLISHED algebraic identity, pending independent review.**
Take a finite 3-uniform hypergraph \(H\), and a set \(T\) of degree-three
vertices such that each edge meets \(T\) at most once. Put \(t=|T|\), and let
\(R=H-T\) include all remaining vertices, even isolates. Write \(\tau\) for
minimum vertex cover size, and
\(k=t-(\tau(H)-\tau(R))\).
Let \(P_v=\{E\setminus\{v\}:v\in E\}\) for \(v\in T\), and
\(S(C)=\{v\in T:C\text{ hits every pair in }P_v\}\) for a cover \(C\) of \(R\).
Then

\[
k=\max_{C\text{ cover of }R}
    \bigl(|S(C)|-(|C|-\tau(R))\bigr).
\]

In fact, for fixed \(C\), \(C\cup (T\setminus S(C))\) covers \(H\);
every omitted center must be in \(S(C)\), since any edge through it has
no other center. Thus \(t-|S(C)|\) additional vertices is exact, and
minimizing over \(C\) proves the identity. In particular \(0\le k\le t\).
Taking only minimum \(C\) gives a lower bound, not in general equality.

For a candidate omitted set \(U\subseteq T\), take one obligation for each
pair of each \(v\in U\). Route each obligation to one of its two endpoints.
For each residual component \(K\), let \(A_K\) be the union of all routed
endpoints in \(K\). Define \(e_K(A_K)=\tau(K;A_K)-\tau(K)\), where the
first term minimizes among covers of \(K\) containing \(A_K\). Then \(U\) is
jointly recoverable at excess zero if and only if some routing has
\(e_K(A_K)=0\) for every \(K\). More generally,
\[
k=\max_{U\subseteq T}\left(|U|-\min_{\text{routings of }U}
                                      \sum_K e_K(A_K)\right).
\]
Necessity of the routing formulation follows by choosing a hit endpoint
from an actual cover. Sufficiency follows by taking a minimum forced cover
in each component and including all centers outside \(U\). Component minima
add because no edge of \(R\) crosses components. This proof includes the
empty set \(U\), isolated components, and repeated use of the same endpoint.
It does not replace a component's permitted endpoint subsets by independent
capacities. A Hall condition using capacities must represent the actual
endpoint demands, including reuse; it is not established by this identity.

**RS-0003-JW2 — CE / FINITE (all-positive).** The script fully specifies a
connected, linear, subcubic, \(F_7\)-free AP host of a \((4,5)\) integer set.
Its maximal center set is \(\{6,7,8\}\). The residual consists of ten
single-edge components and one CORE8. The only possible hit endpoints for
the three pairs \((0,3),(1,4),(2,5)\) are in the two row triples
\((0,1,2)\) and \((3,4,5)\). These pairs are disjoint, and a residual
minimum cover selects just two row vertices. Hence one such cover cannot
recover all three centers: three distinct demands have only two unit
choices across the two row components. This is a Hall obstruction in this
particular fixture. For any two of the three centers, use the first row
endpoint of one and the second row endpoint of the other. The other spoke
obligations can all be met by choosing their distinct midpoint vertices
in the six private one-edge components (choose the midpoint in all six).
Thus pairwise recovery holds. If a cover has positive excess the saving
is at most \(3-1=2\); a minimum cover yields saving two. Therefore \(k=2\).
The compatibility graph on *centers* that only detects incompatible pairs
would be edgeless. This does **not** refute a graph on concrete assignment
states enforcing a shared component witness, or the possibility of a
separate bound on that graph's degeneracy.

**RS-0003-JW3 — CE / FINITE (nonpositive).** The second fixture removes
center 6 and its spokes, uses the unextended version of the six spoke
midpoints, removes the two now-isolated former spoke midpoints 23 and 28,
and adds \((18,29,30)\) through the row \((17,18,19)\). This connected
arithmetic host is again linear, subcubic, \(F_7\)-free and hereditary,
with maximal selected centers \(7,8\). The joined two-edge component has
\(L=-333\); in each of its minimum covers only vertex 18 is selected.
Both centers require vertex 17 since their other endpoints for those
spokes (25 and 26) are residual isolates. Neither is individually
recoverable at excess zero. At excess one, add vertex 17, use row vertices
1 and 5, use CORE8 cover \(\{11,14,16\}\), and use vertex 20 in its
one-edge component, in addition to the required 18. This hits all six
spokes of centers 7 and 8. Therefore \(k=1>0\), while the maximum saving
using only minimum residual covers is zero. Counting individually
obstructed centers is not an exact substitute for excess-cost recovery.

## Accounting: positive and nonpositive components

**RS-0003-JW4 — ESTABLISHED algebraic identity, pending independent review.**
Use \(p=n-m\), \(W=88n+53m-300\tau\), and \(L=53p-2W\).
Deleting \(T\) deletes exactly \(t\) vertices and \(3t\) edges, so
\(\sum_K p_K=p+2t\). By additivity of \(\tau\) on \(R\),
\(W(H)=\sum_K W_K-53t+300k\). Substituting for \(W_K\) gives
\[
2W(H)=17p-72t+600k+\sum_K (36p_K-L_K).
\]
For the scoped all-positive class, \(36p_K-L_K\) is 0 for a one-edge
component, \(123r\) for a saturated tree of rank \(r\),
87 for CORE8 and 210 for EXT14, by the integrated Phase XXVII parameters.
(An isolated *vertex* instead has \(L_K=-123\) and credit 159.) For
\(L_K\le 0\) the credit is at least \(36p_K\); this is nonnegative under
the hereditary bound or its connected-host alternative for each such
component, including isolates. It is not evidence that nonpositive
components leave compatibility unchanged. Example JW3 tests that failure.
The reduced all-positive credit criterion and the universal weighted
inequality remain open; the formula by itself supplies neither.
Retain \(F_7\)-freeness in the TOL2 total-count corollary; retain the
hereditary or connectedness/global-count premise in its capacity statement.

## Exact verification and completeness

Commands from `E:\erdos-rs-0003` on Windows, Python 3.13.14 AMD64
(`fd17997`, MSC 1944), standard library only, no inputs or seeds, assertions
enabled. Inspect script sources before running.

```powershell
python -I -B scripts/verify_rs0003_joint_witness.py
python -I -B scripts/independent_phase27_incidence.py
```

Both exited `0`, with empty stderr (raw and LF SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`).
First run, about 2 s, ended `RS-0003 JOINT WITNESS PASS`:

- JW2: \((n,m,t,\tau(R),\tau(H),k,W)=(41,24,3,13,14,2,680)\).
  There are 767,637 minimum-cover products. Joint counts in order
  \(\varnothing,6,7,8,67,68,78,678\):
  `767637,103275,103275,131625,13050,16830,16830,0`.
  Exhausted 101,270 four-point subsets.
- JW3: \((28,16,2,7,8,1,912)\). Joint counts in order
  \(\varnothing,7,8,78\): `351,0,0,0`. Exhausted 20,475 four-point
  subsets and 65,535 nonempty edge subfamilies.

The finite domain is those **two** fully specified hosts, not all mixed
hosts or all attachments. The checker enumerates all subsets of each
component in increasing size, keeps every cover at the first successful
size, and takes the full product. For an independent check of cover size
it branches on all vertices in a remaining uncovered edge, removing
all edges hit by the chosen vertex. Every cover contains one of those
vertices, establishing recurrence completeness. The script checks
connectivity, degree capacity and center maximality; all intersecting
edge pairs; every coordinate triple and distinct pair sum; all 4-sets;
and exact \(F_7\) detection by a 3-edge star with two complementary
transversals of its disjoint pairs, checking every vertex and star.
Distinct AP midpoints and exclusion of the two extrema imply the
hereditary bound on all vertex sets of size at least two; JW3 also
checks the equivalent edge-union inequalities directly. Integer
coordinates in the checker are the certificate; the pinned CORE8 solver
in `scripts/audit_rs0002_core8.py` helped generate the two initial
blocks, but is not imported by the verifier.

The historical second run, about 13 s, ended
`INDEPENDENT INCIDENCE AUDIT PASS`. It reproduced the rank 0–4 canonical
counts `1,1,1,2,3`, the missing 27-point tree, nine Haxell–Scott necessary
rows, and the 28-point witness with \((t,k,W)=(1,0,312)\);
\(\tau(R)=9,\tau(H)=10\). The historical fixture is different from JW3.

SHA-256 raw / LF (CRLF replaced by LF):

- New verifier source:
  `a7ff85063cc7915346d86d92c4029cec2d0296fb69b958862b692ce000dd44fb` /
  `22911bd0024898e9ffb8ca0a2b711d93752c4fbb76bbb87c8115fd772bba18e8`.
- New verifier stdout:
  `b4a112ea4569a8966a6751bc4ab1182a788e811b14c7c0d98564d789be21dda8` /
  `c8e92ee919096c3d2383e691e4ace157d768c4db8ab11f55a5e02bbf2d3c8c98`.
- Pinned historical verifier source:
  `b5505d4a71dbbaff4d9a9aff59d204d17b506a155447c27f38e8999ca1460f59` /
  `f6d80010ecdb5d48d49a013fd7919434ba5d1e554e71604733ffec0432293a6d`.
- Historical verifier stdout:
  `7ceca88414f2e594f94476a6d4243df6cc167ac97ad2e3a2e0dc7f580270dbdb` /
  `3e54c84644c5b426d9cb4cf184b9169a4a4e653616ce41932b93a39baf366aab`.

## Failed arguments, open obligations, and numerical ledger

- **FAILED:** replacing the family of globally recoverable sets by cliques
  of pairwise-compatible centers, even for the scoped all-positive class.
- **FAILED:** treating the best minimum-residual-cover witness count as
  equality for \(k\) in arbitrary components.
- **INCOMPLETE:** find a size-independent lower bound on the exact routed
  savings covering \(72t-17p-\sum_K (36p_K-L_K)\) after scaling savings
  by 600, or exhibit a counterexample under the full advertised
  hypotheses. In particular, handling forced endpoints inside CORE8,
  EXT14, and saturated trees in one assignment-state analysis is open.
  The all-positive example includes CORE8, but the higher-order
  obstruction itself comes from its two single-edge rows. Neither
  example refutes the proposed mixed \(74|E|\le291|U|\) or \(\chi\le8\)
  bound on a correctly specified compressed graph.
- Independent exact reproduction and adversarial proof review are due.
  No new Lean certification or human review. Keep base recovery records
  unchanged. RS-0004 must independently supply its EXT14 interface census.
- Numerical ledger unchanged: \(9/17\) reproduced in Phase XXVII;
  \(9001/17000\) reported, not independently reproduced here;
  \(252/475\) under the pinned pure-CORE8 hypotheses only; \(5/9\) remains
  the target. \(W=680,912,312\) are witness slacks, not bounds.
