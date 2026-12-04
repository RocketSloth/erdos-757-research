# Phase XXVIII — RS-0003 forced-cover batch

- Date: 2026-12-04 CST. Author batch, pending distinct review; phase remains open.
- Base: `7ff8dae06904443f896085ba1aa87e5ef28cc8cf`. Prior submission:
  `9c430fb8e453303418c9a45d2294789ccd663c15`, independently checked in
  [PR #14](https://github.com/RocketSloth/erdos-757-research/pull/14) at
  `24be0d651b69deefcaa87bce1ef62f49ec1cd2bf`. This follow-up has not been
  independently reviewed.
- Branch: `research/RS-0003-mixed-simultaneous-recovery`.
- Assignment: [bounded continuation of RS-0003](https://github.com/RocketSloth/erdos-757-research/issues/9#issuecomment-7423252112).
- Exact report: `E:\erdos-rs-0003\docs\phase-reports\RS-0003_FORCED_COVER_HANDOFF.md`.
  Complete runnable verifier: [`scripts/verify_rs0003_forced_cover.py`](../../scripts/verify_rs0003_forced_cover.py).

## Result in plain English

When several centers all ask a component for vertices, charge for the
**union** of requested vertices. The exact cost of that union can be
computed by removing the hyperedges already hit and finding a matching.
For a saturated tree the cost is the number of duplicate requests within
blocks (after deduplicating vertices), plus a Hall deficiency on the
unhit portion of the tree. A positive rank-four tree has a six-vertex
request that costs one extra cover point, although every proper subset
costs nothing. A separate nonpositive host shows why it can be better to
pay for an extra point than to require a minimum residual cover.

## FC1 — ESTABLISHED: exact component cost

Let \(K\) be a finite linear hypergraph of maximum degree at most two,
including the edgeless isolate, and let \(A\subseteq V(K)\) be the set
of requested vertices. Write \(\tau(K;A)\) for the smallest cover
containing \(A\), \(\tau(K)=\tau(K;\varnothing)\), and \(e_K(A)=
\tau(K;A)-\tau(K)\). The edge dual \(G\) has a node for each hyperedge
and an adjacency for each intersecting pair. Let \(D(A)\) be the
hyperedges hit by \(A\) and \(\nu\) the matching number. Then

\[
 e_K(A)=|A|-|D(A)|+\nu(G)-\nu(G-D(A)).
\]

Proof. The remaining edges are those that do not meet \(A\); covering
them costs exactly \(\tau\) of that remaining family in addition to
\(|A|\). Its edge dual is the indicated induced subgraph. For any
edge family of maximum vertex degree two, a matching in its edge dual
allows one cover vertex per matched pair and one per unmatched edge.
Conversely, assign each hyperedge to one cover vertex it contains.
Vertices assigned two edges produce disjoint dual pairs, at most
\(\nu\) such pairs, and no vertex is assigned more than two edges.
The minimum cover size is therefore the number of edges minus \(\nu\).
Subtracting the unforced minimum proves the formula. Nonpositivity of
\(L_K\) has no effect on the proof. For larger residual degree the
deletion identity \(\tau(K;A)=|A|+\tau(K-D(A))\) still holds, with
\(K-D(A)\) here meaning deletion of the hit hyperedges, but the
matching shortcut is not asserted.

For any \(K\), \(e_K\) is nondecreasing. Adjoining one forced vertex
increases it by at most one: adjoin that vertex to an optimal previous
cover. Thus an inclusion-minimal set \(B\) with \(e_K(B)\ge j>0\)
satisfies \(e_K(B)=j\) and \(e_K(B\setminus\{b\})=j-1\) for each
\(b\in B\). Call these sets the **layer-\(j\) blockers**. They encode
cost exactly: \(e_K(A)\ge j\) iff \(A\) contains a layer-\(j\) blocker,
by monotonicity and finiteness.

## FC2 — ESTABLISHED: exact Hall cost and sharp tree blocker size

A saturated tree in the integrated incidence class consists of
disjoint triple blocks \(B\) partitioning its vertices and triple
connectors \(Q\). Every connector uses one vertex in each of three
distinct blocks; no vertex belongs to two connectors. The incidence
graph on \(B,Q\) is a tree, with dual edges exactly its incidences.
For \(A\), let \(B_A,Q_A\) be the blocks and connectors hit by \(A\).
For \(S\subseteq Q\setminus Q_A\), let \(N(S)\) be its original block
neighborhood, and \(c(S)\) the number of components on \(S\cup N(S)\)
in the original incidence graph, with \(c(\varnothing)=0\). Then

\[
\begin{aligned}
 e_K(A)&=|A|-|B_A|+\delta(A),\\
 \delta(A)&=\max_{S\subseteq Q\setminus Q_A}
   \left(|N(S)\cap B_A|-|S|-c(S)\right).
\end{aligned}
\]

Proof. The disjoint blocks give the lower bound \(\tau(K)\ge |B|\).
The original incidence forest gives \(|N(S)|=2|S|+c(S)\) by counting
its \(3|S|\) edges. Hall's marriage theorem gives an original matching
saturating all connectors, so the dual formula gives \(\tau(K)=|B|\).
After deleting \(B_A,Q_A\), the maximum matching leaves \(\delta\)
connectors unmatched, where \(\delta\) is the maximum of
\(|S|-|N(S)\setminus B_A|\). Indeed, each \(S\) gives that lower bound
on the number unmatched; adding \(\delta\) dummy blocks each adjacent
to every surviving connector gives Hall's condition and the upper
bound. Substitute \(2|S|+c(S)\) and use FC1 to obtain the displayed
formula. The term \(|A|-|B_A|\) charges distinct forced vertices in
the same block. Repeated demands for the very same vertex do not
increase \(|A|\).

In rank \(r=|Q|\), every layer-1 blocker has size at most \(r+2\),
including rank zero. In fact the complete candidate family is:

1. pairs of distinct vertices in one block; and
2. for each nonempty \(S\subseteq Q\) whose original stars are connected,
   one vertex in each of exactly \(|S|+2\) distinct blocks of \(N(S)\),
   with all those vertices outside the connectors of \(S\).

Take the inclusion-minimal candidates. Every pair in (1) costs at
least one by the duplicate-block term. Every set in (2) leaves \(S\)
unhit and hits \(|S|+2\) of its blocks, giving deficiency at least one.
Conversely a blocker with a repeated block contains a candidate of
type (1). Otherwise the deficiency is positive. Its expression is
additive over the components of the original stars of \(S\) because
their block neighborhoods are disjoint. A positive connected term
therefore supplies at least \(|S'|+2\) hit blocks for some connected
\(S'\); select that many witnesses from the original \(A\), giving
a type-(2) candidate inside \(A\). Minimality proves the assertion.

**Sharpness proof.** For \(r\ge1\) take connectors in a chain: connector
\(i\), indexed from zero, uses blocks \(2i,2i+1,2i+2\). Choose one
non-connector vertex from every leaf block. These \(r+2\) vertices
hit distinct blocks and no connector. The full connector chain
has deficiency one. A proper connected connector interval of size
\(s\) contains at most one global end of the chain, so at most
\(s+1\) of its neighboring blocks are leaf blocks of the whole
chain. It contributes no positive deficiency. The singleton
rank-one chain has no nonempty proper connected interval.
Deleting any one forced vertex leaves at most \(r+1\) hit leaf
blocks for the full chain; all proper intervals still give no
positive deficiency, so the cost is zero. This proves sharpness
in every rank. In rank zero, any two vertices of the only block
are a sharp blocker. For the chain \((n,m,\tau)=(6r+3,3r+1,2r+1)\)
and \(L=72-15r\). Thus rank four gives a **positive** component
with a six-vertex blocker, and rank five gives a **nonpositive**
component with a seven-vertex blocker. The rank-four checker
certificate uses load \(\{1,4,10,16,22,25\}\) under its printed
labeling and realizes the component itself as an exact integer
\((4,5)\) AP set. These are endpoint set constraints; no extension
that forces these particular loads inside a prescribed full host is
asserted.

## FC3 — ESTABLISHED: exact mixed routing with layered blockers

Let \(H\) be finite and 3-uniform, and \(T\) selected degree-three
centers with each edge meeting \(T\) at most once. Put \(R=H-T\)
including isolates, \(k=|T|-(\tau(H)-\tau(R))\), and let \(P_K\)
be the endpoints in component \(K\) of the pairs through \(T\).
Use a binary variable \(x_v\) for deliberately requesting \(v\in P_K\),
a binary \(z_a\) for omitting center \(a\), and a binary \(y_{K,j}\)
for paying the \(j\)-th unit of that component's excess. The exact
optimization is

\[
\max\left(\sum_{a\in T}z_a-\sum_{K,j}y_{K,j}\right),
\qquad
z_a\le x_u+x_v\ \text{for each edge }\{a,u,v\},\qquad
y_{K,j}\ge 1-|B|+\sum_{v\in B}x_v\ \text{for each layer-}j
\text{ blocker } B\subseteq P_K.
\]

Use \(1\le j\le e_K(P_K)\); an empty port set yields no cost
variables. For fixed requests \(A_K=\{v:x_v=1\}\), optimal
payments are exactly \(e_K(A_K)\) by FC1. A feasible solution
gives covers containing those \(A_K\) and all non-omitted centers.
Conversely a cover of \(H\) supplies a feasible assignment by
requesting all its covered ports and omitting its omitted centers.
The cheapest covers containing those ports cost at most its
residual part. Taking optima in both directions proves equality
with \(k\). This is an exact representation, not a size-independent
lower bound and not necessarily a small formulation. It preserves
high-arity constraints even if there is no incompatible pair of
ports, and it retains all nonpositive and isolated components.
FC1 is a matching backend whenever \(\Delta(R)\le2\); the
representation itself does not require that degree bound.

## FC4 — FINITE: component census and three exact host replays

Tree representatives are the eight rank 0–4 rows from the pinned
independently checked RS-0001 tree census, not a new isomorphism search.
For every load of size at most three, the checker compares FC1, FC2,
and a separate exact hyperedge-branching cover computation. It also
generates all FC2 blocker candidates, checks each candidate's cost
with all three methods, and tests every one-point deletion with the
hyperedge-branching implementation. Candidate completeness is the
FC2 proof; the verifier does not brute-force all \(2^{27}\) loads
of the three largest trees. Counts are for labeled endpoint subsets
within each representative. Trees within a rank are in the order
of `TREES` in the verifier.

| Tree rank / row | Loads of size at most 3 | Candidates | Layer-1 blockers by sizes 2,3,… |
|---|---:|---:|---|
| 0 | 8 | 3 | 3 |
| 1 | 130 | 17 | 9, 8 |
| 2 | 576 | 79 | 15, 16, 16 |
| 3 / 1 | 1,562 | 381 | 21, 24, 48 |
| 3 / 2 | 1,562 | 413 | 21, 24, 32, 32 |
| 4 / 1 | 3,304 | 2,107 | 27, 32, 64, 64 |
| 4 / 2 | 3,304 | 2,263 | 27, 32, 48, 64, 64 |
| 4 / 3 | 3,304 | 2,527 | 27, 32, 48, 96, 64 |

For CORE8 and EXT14 the checker independently computes the minimum
cardinality cover containing each load by enumerating every vertex
subset and minimizing over supersets via a Boolean-lattice transform.
It compares **every** load against FC1 and prints all layer/size
blocker counts. For a transform step at a vertex \(v\), the two
choices for a set not already containing \(v\) are to include \(v\)
or leave it out; one step per vertex exhausts all supersets. This
uses no matching algorithm. The CORE8 and EXT14 edges are the pinned
definitions (also present in RS-0004 [PR #15](https://github.com/RocketSloth/erdos-757-research/pull/15)
at `ed96f0db930447a3f9e061bcd5cd206cc5a77d78`). This batch does
not import or rely on any RS-0004 obstruction, feasibility,
capacity or arithmetic-extension row.

| Component | Loads | Counts at excess 0,1,… | Layer-1 blockers by size |
|---|---:|---|---|
| CORE8 | 256 | 45, 93, 76, 33, 8, 1 | size 2: 5; size 3: 16 |
| EXT14 | 16,384 | 596, 2,400, 4,210, 4,332, 2,925, 1,363, 444, 99, 14, 1 | size 2: 11; size 3: 28; size 4: 8 |
| Single edge | 8 | 4, 3, 1 | size 2: 3 |
| Two intersecting edges | 32 | 2, 12, 12, 5, 1 | size 1: 4 |
| Isolate | 2 | 1, 1 | size 1: 1 |

The local domain is every subset of component vertices, not a claim
that surrounding hosts realize every set of requests. The following
full-host replays exhaust all omitted subsets and all binary endpoint
routes within each subset, check all coordinate triples and four-sets
against the pinned exact integer inputs, and independently compare
the resulting savings with a direct hyperedge-branching computation
of \(\tau(H)\).

| Host | \((t,\tau(R),\tau(H),k,W)\) | Minimum excess by omitted set, size then lexicographic |
|---|---|---|
| JW2, all-positive mixed | \((3,13,14,2,680)\) | \(0,0,0,0,0,0,0,1\) |
| JW3, nonpositive shared endpoint | \((2,7,8,1,912)\) | \(0,1,1,1\) |
| Historical 28-point witness | \((1,9,10,0,312)\) | \(0,1\) |

JW2's excess-one full request and JW3's excess-one joint request
agree with the independently audited initial batch. In JW3 the
joined two-edge component has \(L_K=-333\): asking for vertex
17 costs one whether requested by one or both centers. The
best zero-excess recovery omits no center, but paying the shared
cost omits two and saves one overall.

## Failed arguments and exact remaining obligation

- **CE / FAILED, pair checks:** the rank-four six-vertex tree
  blocker has every proper subset free, so its local zero-cost
  relation is not determined by checking pairs (or five-subsets).
  Independently, JW2 refutes pairwise-center sufficiency in a
  full all-positive arithmetic host. Neither refutes a graph on
  full assignment states with explicit compatibility constraints.
- **CE / FAILED, one-sided marginal rule:** on a single triple
  two distinct requests have individual costs 0 and joint cost 1,
  violating submodularity. On two triples \(012,034\), forcing leaf
  1 or 3 costs 1 individually and forcing both costs 1 jointly,
  violating supermodularity. Neither direction can justify replacing
  shared cost by the sum of independent per-center costs.
- **INCOMPLETE, weighted credit:** putting \(p=n-m\),
  \(L_K=600\tau(K)-123n_K-159m_K\) and
  \(c_K=36(n_K-m_K)-L_K\), the preserved JW4 identity is
  \(2W(H)=17p-72t+600k+\sum_K c_K\). A sufficient and necessary
  certificate for nonnegative slack on a given host is an
  FC3 assignment with score at least
  \(\max(0,\lceil(72t-17p-\sum_K c_K)/600\rceil)\).
  This is a target, not a proof of existence. The next step is to
  bound the contribution of the large FC2 blockers that can actually
  be forced through the spokes in an all-positive linear subcubic
  \(F_7\)-free arithmetic host with hereditary \(m(S)\le |S|-2\)
  for \(|S|\ge 2\). Start with saturable sizes five and six on the
  rank-four trees, distinguishing internal requests from routed
  cross-component alternatives. Any charging rule must bound joint
  costs on actual unions; carry nonpositive \(c_K\) and \(e_K\) as
  separate terms when extending beyond the all-positive class.
  Do not invoke total TOL2 without its corrected \(F_7\)-free and
  capacity hypotheses.

Numerical ledger unchanged: \(9/17\) reproduced project baseline;
\(9001/17000\) reported but not independently reproduced here;
\(252/475\) under the pinned pure-CORE8 hypotheses only; \(5/9\)
remains the target. No universal improvement, new density bound,
formal certification or independent human review.

## Reproducibility

From `E:\erdos-rs-0003`, Python 3.12.14 (MSC v.1944 AMD64), standard
library only, no seeds, packages, network or file writes during
verification. Source was inspected before executing, pinned by SHA-256,
and historical stdout pins were checked after running. The bundled
interpreter was used on the owner desktop, not the Windows Store alias.
All three runs exited 0 with assertions enabled; stdout is deterministic
JSON and a final `PASS` line. The final row is the full independent
historical incidence replay, not only the host recheck above.

```powershell
$py = Join-Path $HOME '.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe'
& $py -I -B scripts/verify_rs0003_forced_cover.py
& $py -I -B scripts/verify_rs0003_joint_witness.py
& $py -I -B scripts/independent_phase27_incidence.py
```

SHA-256 below; LF means replacing CRLF with LF before hashing.
Stderr was empty in all runs (raw and LF SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`).

| Input/output | Raw SHA-256 | LF SHA-256 |
|---|---|---|
| Forced-cover source | `a84458082d121729a3248a3f7239c2613a78da3be4d91e130230f509c91a6bec` | `986b2de6f19d010b144a000d7e7458f1b85f01f0a837b70908d2e89bf8b9954a` |
| Forced-cover stdout | `2de69a8a5f3ba33dd6a7a448bceb709259cae1de2836f48d9b696a5698a473e5` | `e0c55c8e5630366ecb8c27d8adf0481e320a3641a3200f6ecd6d3972dcace5ea` |
| Prior joint-witness source | `a7ff85063cc7915346d86d92c4029cec2d0296fb69b958862b692ce000dd44fb` | `22911bd0024898e9ffb8ca0a2b711d93752c4fbb76bbb87c8115fd772bba18e8` |
| Prior joint-witness stdout | `b4a112ea4569a8966a6751bc4ab1182a788e811b14c7c0d98564d789be21dda8` | `c8e92ee919096c3d2383e691e4ace157d768c4db8ab11f55a5e02bbf2d3c8c98` |
| Historical incidence source | `b5505d4a71dbbaff4d9a9aff59d204d17b506a155447c27f38e8999ca1460f59` | `f6d80010ecdb5d48d49a013fd7919434ba5d1e554e71604733ffec0432293a6d` |
| Historical incidence stdout | `7ceca88414f2e594f94476a6d4243df6cc167ac97ad2e3a2e0dc7f580270dbdb` | `3e54c84644c5b426d9cb4cf184b9169a4a4e653616ce41932b93a39baf366aab` |
