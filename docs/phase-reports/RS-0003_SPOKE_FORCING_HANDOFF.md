# Phase XXVIII — RS-0003 spoke-forcing batch

- Date: 2026-12-04 CST. Author submission for distinct review; phase remains open.
- Base: `7ff8dae06904443f896085ba1aa87e5ef28cc8cf`. Accepted batch
  input: `8ee92d66c15a20a61234cad1151a236c8efdd256`.
- Branch: `research/RS-0003-mixed-simultaneous-recovery`.
- Exact report: `E:\erdos-rs-0003\docs\phase-reports\RS-0003_SPOKE_FORCING_HANDOFF.md`.
  Full executable verifier: [`scripts/verify_rs0003_spoke_forcing.py`](../../scripts/verify_rs0003_spoke_forcing.py).

## Result in plain English

The five- and six-vertex blockers can be forced by actual spokes, even
when the entire residual is positive and the host consists of exact
integer points. In each new host, any proper subset of the centers can
be omitted for free, but omitting all centers costs one cover vertex.
For arbitrary routings, keeping the duplicate-block charges and the
Hall tests on one or two connected connectors loses at most one unit per
rank-three or rank-four component. Charging that loss jointly uses at
least five distinct routed endpoints per component, or six for a
four-connector witness. This bounds the incremental weighted cost but
does not close the whole credit inequality.

## SF1 — ESTABLISHED: exact short-Hall truncation error

Use the [FC1–FC3 definitions](RS-0003_FORCED_COVER_HANDOFF.md). In a
saturated tree \(K\), let \(B,Q\) be its blocks and connectors.
For a forced endpoint set \(A\), let \(B_A,Q_A\) be the blocks and
connectors hit by \(A\). Let \(N(S)\) denote the original block
neighborhood of \(S\subseteq Q\setminus Q_A\). The FC2 Hall
deficiency can be written

\[
 d(S)=|S|-|N(S)\setminus B_A|,\qquad
 \delta(A)=\max_{S\subseteq Q\setminus Q_A}d(S),\qquad
 e_K(A)=|A|-|B_A|+\delta(A).
\]

Project \(S\) to a graph on its connectors, joining two if they
share a block. Call \(S\) *short* if each connected component of
this projection has at most two connectors, allowing multiple
such components simultaneously. Define \(\delta_{\rm short}\) by
maximizing \(d(S)\) over short \(S\), and set
\(e^{\rm short}_K(A)=|A|-|B_A|+\delta_{\rm short}(A)\).
For rank \(r=|Q|\le4\),

\[
 0\le e_K(A)-e^{\rm short}_K(A)\le
 \begin{cases}0&r\le2,\\1&r\in\{3,4\}.\end{cases}
\]

Proof. The incidence graph is a tree and each block has at most
three connector neighbors because it has three vertices and a
vertex belongs to at most one connector. The connector projection
on four connected connectors is either a path, a star, or a
triangle with a pendant vertex. Indeed, triangles can only come
from three connectors using a common block: three distinct pair
witness blocks would make an incidence cycle. The fourth connector
can meet at most one vertex of such a triangle (a fourth incidence
at the same block is impossible, and an external block path to
two triangle vertices would make a cycle). A chordless cycle in
the projection would lift to a cycle through distinct witness
blocks in the incidence tree; repeated witness blocks on that
cycle would give a chord. Thus without a triangle the projection
is a tree, giving the other two forms. In each of the three forms,
delete one connector so that all remaining components have at
most two vertices: an inner path vertex, the star center, or the
triangle vertex with the pendant neighbor. A three-connector
component becomes short by deleting any one connector. Since
\(|Q|\le4\), a nonshort \(S\) has at most one such component.
The deletion decreases \(|S|\) by one and cannot increase
\(|N(S)\setminus B_A|\), so the new short set has defect
at least \(d(S)-1\). Apply this to a maximizer. For rank at most
two, every \(S\) is short.

The estimate holds for **all loads**, including duplicate-block
charges and loads that already cost more than zero. When
\(e^{\rm short}_K(A)=0\), it tests exactly the absence of layer-1
blockers of size at most four, by FC2: a repeat within a block
costs one, and any small blocker with all distinct blocks
comes from a connected witness on one or two connectors. If the
short cost is zero and full cost positive, the missing unit is
due to size five or six. A gap at a positive short cost need
not be a first-layer obstruction; the bound includes those
gaps too.

## SF2 — CONDITIONAL: joint weighted charge with other costs exact

Take a finite linear subcubic 3-uniform host and a set \(T\) of
degree-three centers with at most one center per edge. Include
isolates in \(R=H-T\). This estimate needs no arithmetic,
\(F_7\)-freeness, or hereditary assumptions beyond the specified
tree incidence structure for components where truncation is used.
On the rank-three/four saturated trees use \(e^{\rm short}\);
elsewhere keep the full FC3 layered costs, in particular on
CORE8, EXT14 and all nonpositive components. Write \(t=|T|\).
For a candidate omitted set \(U\subseteq T\), route each of its
three spokes to one endpoint and collectively request its
per-component union \(A_K\). A route may reuse an endpoint.

Call a component *affected* if its full cost exceeds its short
cost for this route (all other components have gap zero). In
each affected component a maximum-defect \(S\) has a connected
part \(S'\) of size \(s=3\) or \(4\) with \(d(S')>0\). Otherwise
dropping its nonshort part (if any) gives an equally good or
better short set; defects are additive over the disjoint
block neighborhoods of the projected components. Since
\(|N(S')|=2s+1\), the strict defect requires at least \(s+2\)
occupied blocks and hence \(s+2\) distinct requests in that
component. Let \(h_5,h_6\) count affected components classified
by the chosen \(s=3,4\) witness, and \(h=h_5+h_6\). Then

\[
 5h_5+6h_6\le3|U|,\qquad
 \sum_K(e_K(A_K)-e^{\rm short}_K(A_K))=h,\qquad
 600h\le 600\min(a_3+a_4,\lfloor3|U|/5\rfloor).
\]

Here \(a_3,a_4\) count the eligible rank-three/four trees in
the residual. The endpoint inequality uses the union within
each component and the disjointness of components. It is not
a bound for arbitrary extraneous selected ports: every request
in a route comes from a spoke of \(U\).

If \(k^{\rm short}_\rho=|U|-\sum_K e^{\rm short}_K(A_K)\) is
the score of route \(\rho\), then \(k\ge k^{\rm short}_\rho-h\)
by the exact FC3 objective. Maximizing over routes gives
\(0\le k^{\rm short}-k\le h(\rho_*)\) for any optimal short
route \(\rho_*\). For the weighted ledger write
\(p_K=n_K-m_K\), \(L_K=600\tau(K)-123n_K-159m_K\),
and \(\gamma_K=53p_K-L_K=2W(K)\). The preserved JW4 identity
(\(p=\sum_K p_K-2t\)) gives the joint bound

\[
 2W(H)\ \ge\ \sum_K\gamma_K-106t+600k^{\rm short}_\rho-600h.
\]

Equivalently, if allocating the affected components' own
\(\gamma_K\) **once** against this incremental charge, an
affected rank-three tree leaves \(600-556=44\) uncovered,
and a rank-four tree has \(730-600=130\) left over.
Indeed \(p_K=3r+2\), \(L_K=72-15r\), so
\(\gamma_K=174r+34\). These are not net credits after paying
small/exact costs or the \(-106t\) term. Higher-order
compatibility outside this specific rank-three/four
truncation stays exact; no replacement by pairwise center
compatibility is made.

## SF3 — CE / FINITE: actual spokes force five and six ports

For \(r=3,4\) let \(K_r\) be the FC2 saturated chain with
connector \(i\) using blocks \(2i,2i+1,2i+2\), for \(0\le i<r\).
In every leaf block choose its third vertex, a private
non-connector vertex. The \(q=r+2\) chosen ports form a minimal
blocker of cost one by FC2. Attach one copy of the following
gadget at each port. Its only intersection with \(K_r\) is
its root \(9\), identified with that port. Gadget copies
otherwise use disjoint vertices.

The gadget seed has residual rows \((0,1,8)\), \((2,3,4)\)
and row spokes \((2,5,9)\), \((0,3,6)\), \((1,4,7)\).
Its center set is \(\{5,6,7\}\). The integer coordinate list,
in label order, is

```text
-193, -629, -711, -83, -1339, 9, 27, 81, 243, 729
```

Give each center two extra spokes, each through two fresh
vertices. Each of those fresh vertices gets its own private
residual triple by adding two more fresh vertices. The
finished gadget has 46 vertices including the root and 23
edges; its internal residual consists of 14 singleton triples.
Private spokes pose no difficulty at zero excess: choose one
of their endpoints in its own singleton triple.

With all three gadget centers omitted and all of its residual
covers minimum, the first row spoke must route to root \(9\).
If it instead routes to vertex \(2\), the three row obligations
require three distinct hits in two rows, impossible with one
hit per row. With the root chosen, choose \(0\) for the second
row spoke and \(4\) for the third. For any one or two of the
three row spokes, they can be hit without the root by placing
their distinct demands in opposite rows when two are present
(use row \((2,3,4)\) for the first if present). Thus all
centers omitted simultaneously force the full blocker in
\(K_r\) at zero excess. Every proper subset of the full
center set leaves one gadget incomplete, allowing its
root to be left unrequested; the remaining root demands
extend to a minimum cover by FC2. Paying one in \(K_r\)
allows every gadget center to be omitted, so the exact
excess for omitting all of \(T\) is one. The short objective
sees no Hall loss on the full root set because its only
positive contributing connected witness is the entire
connector chain. Consequently \(k=t-1\) and
\(k^{\rm short}=t\); the error bound per affected component
is attained in actual full hosts.

### Arithmetic and host checks

The supplied verifier is an exact deterministic coordinate
certificate, not a claim that arbitrary prescribed attachments
can be realized. To generate a fresh AP leaf through an old
coordinate \(a\), append \(u,2u-a\) with
\(u=10(\max|x|+1)\) over the existing coordinates. For the main
chain, start with block 0 at \(0,1,2\). Visit the first unused
edge meeting the constructed set in one point, in the order
remaining blocks then connectors. Place the new coordinates
in increasing label order as \(u,2u-a\). For each already
constructed chain port \(a\), translate and dilate the complete
gadget by \(x\mapsto a+M(x-x_9)\) with
\(M=8\max_{\rm old}|x-a|+1\). Iterate in increasing port order.
The verifier tests the result directly over *every* unordered
pair of labels: all coordinates and distinct-pair sums are
injective; all doubled midpoints match precisely the specified
AP edges and distinct edges have distinct midpoints. It
independently tests linearity over all pairs of edges.

These checks suffice for \((4,5)\) on *every* four-set. Two
equal distances on disjoint pairs would give equal distinct
pair sums. Equal distances on overlapping pairs form a
3-term AP. Linearity allows at most one AP in a four-set,
so among the six distances at most one repeats, exactly
twice if it does. Midpoint injection gives
\(m(S)\le |S|-2\) for every subset of at least two points
since its two extrema cannot be an internal midpoint.
The verifier checks connectedness, degree three exactly at
the selected centers, each edge meeting \(T\) at most once,
and full-host \(F_7\)-freeness via the five-edge star and
complementary-transversal characterization in a linear
3-graph. Thus the center set is maximal and every residual
component has degree at most two. The chain is positive
(\(L=27\) or \(12\)), and every other component is a
single triple (\(L=72\)): these are genuinely all-positive
arithmetic hosts.

### Independent computational check of cover sizes

The chain and each gadget intersect in exactly one of the
\(q\) root vertices, so conditioning on all root membership
bits makes the optimum a sum of the chain and the local
optima, counting included roots only at the chain. For each
root pattern the checker branches on a vertex in an uncovered
edge and splits disjoint edge families additively. Any cover
must choose such a vertex, which proves completeness. For an
omitted-set query, it bans selected centers from the residual
cover and retains only spokes of omitted centers. It checks
one direct unrestricted host optimum, the exact excess of
omitting all centers, and each set omitting all but one center;
monotonicity then covers every proper subset.

| Forced ports | \((n,m,t,\tau(R),\tau(H),k,W)\) | \(k^{\rm short}\) | Exact coordinate pairs | Root patterns |
|---:|---|---:|---:|---:|
| 5 | \((246,125,15,77,78,14,4873)\) | 15 | 30,135 | 32 |
| 6 | \((297,151,18,93,94,17,5939)\) | 18 | 43,956 | 64 |

These are counterexamples to excluding actual long forcing, or
to making the short truncation exact under the host hypotheses.
They are **not** weighted counterexamples.

## SF4 — FINITE: complete Hall-state census

The exact gap depends only on the two masks \((B_A,Q_A)\),
since the duplicate-block term cancels. For each of the
eight pinned rank 0–4 incidence representatives, the verifier
takes every subset of the three vertices in each block, combines
their two hit masks by union, and deduplicates. Since the
blocks partition the vertices, this yields exactly all
reachable mask states. For each, the checker enumerates all
connector subsets and compares the full Hall value with an
independent branching cover of the unhit edge family. It
compares full and short values for every state, not just
short-free requests. `Strict from zero` means
\(\delta_{\rm short}=0<\delta=1\), before possible duplicates.

| Rank / row (verifier order) | States | Gap 1 | Strict from zero |
|---|---:|---:|---:|
| 0 | 2 | 0 | 0 |
| 1 | 15 | 0 | 0 |
| 2 | 113 | 0 | 0 |
| 3 / 1 | 791 | 1 | 0 |
| 3 / 2 | 851 | 4 | 1 |
| 4 / 1 | 5,957 | 49 | 12 |
| 4 / 2 | 6,409 | 64 | 15 |
| 4 / 3 | 6,407 | 92 | 22 |

## Failed arguments, open step, and ledger

- **FAILED:** simply rewire the original JW2 coordinates, keeping
  the eight non-root, non-spare coordinates fixed and choosing
  new AP completions for the unused row point and root. After
  excluding the old common completion (which would add another
  AP or repeat a point), the four combinations all have the
  desired AP edge set but each contains a four-set with fewer
  than five distances. The verifier retains all four failures.
  The new seed was found by trying the three midpoint orientations
  per seed edge with rational elimination, then evaluated to
  the displayed integers. The certificate check does not need
  that search.
- **FAILED / CE:** restricting to minimum covers and treating all
  short-consistent routings as genuinely feasible. Both full
  hosts give a strict counterexample. Ignoring the long increment
  can overstate \(k\); it is only a calibrated relaxation.
- **INCOMPLETE:** prove a host-wide lower bound on
  \(600k^{\rm short}_\rho-600h\) that meets the exact credit
  target on a chosen route. The next step is to bound short-route
  losses in the all-positive class, targeting the rank-three
  \(44\) uncovered charge when it is actually active, without
  counting the same credit again against short costs. The
  all-positive witnesses here have ample slack; they do not
  settle the problem in regimes with little slack. Preserve exact
  nonpositive cost layers and the corresponding structural terms
  when passing to arbitrary residuals.

No universal bound, formal certification, or independent
human review is claimed. Numerical ledger unchanged:
\(9/17\) reproduced project baseline; \(9001/17000\) reported
but not independently reproduced here; \(252/475\) under
the pinned pure-CORE8 hypotheses only; \(5/9\) remains the target.

## Exact reproduction

Run from `E:\erdos-rs-0003`. Python 3.12.14 (MSC v.1944 AMD64),
standard library only, no seeds, network, or writes. Source was
inspected and LF hashes checked before execution; all four exits
were 0. Assertions were enabled. The last three stdout LF hashes
match the accepted handoff. The final script independently retains
the original 28-point witness \(t=1,k=0,W=312\);
\((\tau(R),\tau(H))=(9,10)\).

```powershell
$py = Join-Path $HOME '.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe'
& $py -I -B scripts/verify_rs0003_spoke_forcing.py
& $py -I -B scripts/verify_rs0003_forced_cover.py
& $py -I -B scripts/verify_rs0003_joint_witness.py
& $py -I -B scripts/independent_phase27_incidence.py
```

SHA-256 hashes (LF normalizes CRLF to LF); stderr empty in all four
runs, raw/LF `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

| Source or output | Raw SHA-256 | LF SHA-256 |
|---|---|---|
| Spoke forcing source | `4dd41f54c8d846563afffa7e05c51cf7b6f185b86503a2b15f837ba9cff81572` | `e3cca112e19e8c570b9137063112b2d2284e41d69adb505b6da33116c0e4b9ae` |
| Spoke forcing stdout | `21fe2b9c8b425119fb5804bb9d19546bb6c2fbe19634970ac79c81d27e4a8ef4` | `de4259384791d50769b32ab813dc0d18f963caa85d9cab16d208df5087be11c7` |
| Forced cover source | `a84458082d121729a3248a3f7239c2613a78da3be4d91e130230f509c91a6bec` | `986b2de6f19d010b144a000d7e7458f1b85f01f0a837b70908d2e89bf8b9954a` |
| Forced cover stdout | `2de69a8a5f3ba33dd6a7a448bceb709259cae1de2836f48d9b696a5698a473e5` | `e0c55c8e5630366ecb8c27d8adf0481e320a3641a3200f6ecd6d3972dcace5ea` |
| Joint witness source | `a7ff85063cc7915346d86d92c4029cec2d0296fb69b958862b692ce000dd44fb` | `22911bd0024898e9ffb8ca0a2b711d93752c4fbb76bbb87c8115fd772bba18e8` |
| Joint witness stdout | `b4a112ea4569a8966a6751bc4ab1182a788e811b14c7c0d98564d789be21dda8` | `c8e92ee919096c3d2383e691e4ace157d768c4db8ab11f55a5e02bbf2d3c8c98` |
| Historical incidence source | `b5505d4a71dbbaff4d9a9aff59d204d17b506a155447c27f38e8999ca1460f59` | `f6d80010ecdb5d48d49a013fd7919434ba5d1e554e71604733ffec0432293a6d` |
| Historical incidence stdout | `7ceca88414f2e594f94476a6d4243df6cc167ac97ad2e3a2e0dc7f580270dbdb` | `3e54c84644c5b426d9cb4cf184b9169a4a4e653616ce41932b93a39baf366aab` |
