# Phase XXVIII — RS-0003 short-loss and reserve batch

- Date: 2026-12-04 CST. Author submission for distinct review; phase remains open.
- Base: `7ff8dae06904443f896085ba1aa87e5ef28cc8cf`. Accepted input:
  `fdbb1a85d33d4f40651deadeeda298c18d7c5d33`.
- Branch: `research/RS-0003-mixed-simultaneous-recovery`.
- Exact report: `E:\erdos-rs-0003\docs\phase-reports\RS-0003_SHORT_LOSS_HANDOFF.md`.
  Full verifier: [`scripts/verify_rs0003_short_loss.py`](../../scripts/verify_rs0003_short_loss.py).

## Result in plain English

Start with a fixed set of candidate centers and one fixed endpoint
choice for each of their spokes. Retain the candidate centers
independently, and pay for the union of the retained requests.
The short cost is bounded by an individual loss plus a quadratic
exposure term; alternatively it can be evaluated exactly from the
distribution of each component's endpoint union. A rank-three
long-Hall gap can be active only if every leaf block is requested.
The available spokes are too sparse to make this very likely when
each center is retained with probability at most one half. Its own
structural credit covers the entire **expected** long charge and
leaves at least \(173/8\) units. This resolves the active rank-three
shortfall in this accounting, not for each outcome separately.
It does not prove that every host has a candidate routing with
small enough short loss.

## SL1 — ESTABLISHED: short costs and the sponsor exposure bound

Let \(K\) be a residual component. Use the exact forced cost
\(e_K(A)=\tau(K;A)-\tau(K)\) of the endpoint set \(A\). On a
rank-three or rank-four saturated tree only, let
\(c_K=e_K^{\rm short}\) of [SF1](RS-0003_SPOKE_FORCING_HANDOFF.md);
elsewhere let \(c_K=e_K\). A saturated tree has triple blocks
partitioning its vertices and triple connectors, each meeting three
blocks, with a bipartite block–connector incidence tree. A vertex
belongs to at most one connector. For a requested set \(A\), let
\(B_A,Q_A\) denote the hit blocks and connectors.
The short cost is

\[
 c_K(A)=|A|-|B_A|+
 \max_{\substack{S\subseteq Q\setminus Q_A\\S\ \mathrm{short}}}
 \bigl(|S|-|N(S)\setminus B_A|\bigr).
\]

Here \(S\) is short if each connected part of its connector
projection (two connectors adjacent when they share a block)
has at most two members, and \(N(S)\) is its original block
neighborhood. Both the exact and short costs vanish at the
empty set, are nondecreasing, and increase by at most one on
adding a single endpoint. For exact costs this follows by
adding the vertex to an optimal previous cover. For short
costs, add \(v\) in block \(B\). If \(B\) was already hit,
the duplicate term increases by one, and the short defect
can only go down. To see it drops by at most one, remove
the newly hit connector (if present) from an old maximizing
short set. Such deletion preserves shortness, decreases
\(|S|\) by at most one, and cannot increase the unhit block
neighborhood. If \(B\) was not hit, the duplicate term
stays fixed. The defect increases by at most one, since only
one block becomes hit and no new connector subset becomes
eligible. To show it does not decrease, remove the new
connector if it was in an old maximizing set. In that case
\(B\) was an unhit neighbor of that set and is no longer
counted, whether or not it remains a neighbor. This offsets
the deletion of one connector. If no connector must be
removed, the old set simply has no more unhit neighbors.

In a fixed routed candidate pool \(U_0\), let \(P_{a,K}\) be
the set of vertices requested in \(K\) by center \(a\).
Use only nonempty groups for \(K\); call their centers its
*sponsors*. For any normalized monotone unit-marginal cost
\(c_K\), put \(i_a=c_K(P_{a,K})\),
\(d_a=|P_{a,K}|-i_a\), and

\[
 j_{ab}=\max\{0,\min(d_a,d_b)-|P_{a,K}\cap P_{b,K}|\}.
\]

For a selected subset \(D\) of the sponsors,

\[
 c_K\left(\bigcup_{a\in D}P_{a,K}\right)
 \ \le\ \sum_{a\in D} i_a+\sum_{\{a,b\}\subseteq D}j_{ab}.
\]

Proof. The empty set is immediate. Otherwise choose a
sponsor \(a\) maximizing \(d_a\) in \(D\). Start with its
group and charge at most one per new requested vertex.
For each other sponsor \(b\), the possible new requests
are at most \(|P_{b,K}\setminus P_{a,K}|
=i_b+d_b-|P_{a,K}\cap P_{b,K}|\le i_b+j_{ab}\).
Sum, then add the remaining nonnegative \(j_{ab}\)'s.
This is a safe upper bound on a set function, **not** a
sum of actual pairwise costs or a claim that checking pairs
suffices.

Retain each candidate center independently with probability \(p\),
obtaining \(D\) and its unchanged restricted routes. For component
\(K\), let \(A_K(D)\) be the routed union and put
\(I_K=\sum_a i_a\), \(J_K=\sum_{\{a,b\}}j_{ab}\). Taking
expectations gives the short-loss bound
\(\mathbb E[c_K(A_K(D))]\le p I_K+p^2 J_K\).
If probabilities \(p_a\) differ, the two terms use weights
\(p_a\) and \(p_ap_b\), respectively.

Alternatively, compute \(\mathbb E[c_K(A_K(D))]\) exactly.
Start with mass \(1\) at the empty union. For each sponsor \(a\)
move a state's mass \(w\) to its unchanged union with weight
\((1-p_a)w\) and to its union with \(P_{a,K}\) with weight
\(p_aw\), adding equal-state masses. Induction on sponsors
proves this is the exact distribution. Evaluate each state with
its cost table or layered blockers. In particular evaluate
**all nonpositive components exactly** in the mixed use below.
No independence between components is required for summing
expectations; the same center can sponsor several components.
With a subcubic host there are at most \(3(n_K-m_K)\) spoke
incidences at \(K\), which bounds its number of sponsors. The
exact state method is finite and may be exponential; the
quadratic bound avoids that state enumeration.

## SL2 — ESTABLISHED: the active rank-three reserve

Suppose \(K\) is a rank-three saturated tree in a linear
subcubic 3-uniform host. The center set \(T\) comprises
degree-three vertices and meets every edge at most once;
one endpoint is requested per routed spoke. Let
\(\Delta_K=e_K-c_K\), so \(\Delta_K\in\{0,1\}\) by SF1.
For a fixed routed pool independently retained at probabilities
\(p_a\le1/2\),

\[
 \Pr(\Delta_K(A_K(D))=1)\le57/64.
\]

Proof. A gap requires that none of the three connectors was
hit: otherwise every eligible set is short. Moreover the
full set \(Q\) of three connectors is the only possibly
nonshort competitor. If a leaf block \(B\) of the incidence
tree is unhit, drop its unique connector from \(Q\). This
removes at least \(B\) from the unhit neighbor set and drops
\(|Q|\) by one. The resulting two-connector set is short and
has defect at least the full one, ruling out a gap. Thus
**every** leaf block must be hit. The seven blocks have total
incidence degree nine, so at most two are nonleaves. There
are at least five leaf blocks, each with two private
vertices. Those are their only permitted requested vertices
when no connector is hit. Each private vertex has residual
degree one, hence at most two host spoke incidences.

For each leaf let \(F_B\) be the candidate sponsors of its
two private vertices. Each \(F_B\) has at most four members.
The gap implies all the leaf sponsor sets are hit by the
retained pool. These hit events are increasing, so their
probability under the prescribed independent \(p_a\le1/2\)
is at most that under uniform probability \(1/2\), by coupling
individual choices. This does not assume the gap event
itself is increasing. If some set has at most three members,
the probability of hitting it is at most \(7/8\). Otherwise
take any five leaf sets of size four. Each sponsor occurs
in at most three of them since it has three routed requests.
If \(d(a)\le3\) counts its memberships, then
\(\sum_a \binom{d(a)}2\le\sum_a d(a)=20\).
Thus some pair among the ten pairs of leaf sets intersects
in at most two sponsors. They have union size at least six.
At half retention the probability of hitting both is
\(1-2(1/2)^4+(1/2)^{|F_B\cup F_{B'}|}\le57/64\).
Taking the larger bound of the two cases proves the claim.

In the SF2 weighted ledger \(\gamma_K=53p_K-L_K=2W(K)\),
where \(p_K=n_K-m_K\), \(L_K=600\tau(K)-123n_K-159m_K\).
For rank three \(\gamma_K=556\). Subtracting the expected
long charge **once** gives

\[
 \gamma_K-600\mathbb E\Delta_K\ge
 556-600(57/64)=173/8>0.
\]

The previous pointwise deficit of \(44\) is real for a
fully retained active route; this is its expected-credit
replacement, not a pointwise cancellation and not another
source of credit. For rank four the corresponding balance
is at least \(730-600=130\) even without a probability bound.
Without truncation the balance is simply \(\gamma_K\).
The cap \(57/64\) is a proved upper bound; it is not claimed
to be an achievable gap probability under full host hypotheses.

## SL3 — CONDITIONAL: weighted certificate with no double counting

Use the fixed routed pool above in an all-positive residual
host, with the original \(t=|T|\) kept in the ledger even
when the pool is smaller. Set
\(\pi_K=\mathbb E[e_K(A_K(D))-c_K(A_K(D))]\).
The exact layered FC3 objective bounds the saving of every
sampled route and hence its expectation. Using
\(2W(H)=\sum_K\gamma_K-106t+600k\), for uniform \(p\) obtain

\[
 2W(H)\ge
 \sum_K(\gamma_K-600\pi_K)-106t+
 600\left(p|U_0|-\sum_K\mathbb E c_K(A_K(D))\right).
\]

This accounts for each component's credit once, deducts
each long cost once, and deducts the short cost separately.
It also functions on mixed residuals if keeping the actual
\(\gamma_K\) and the exact nonpositive cost expectations.
Only the designated positive rank-three/four trees are
truncated; all other layered costs remain exact functions
of the same endpoint unions. Using an envelope is an
inequality for their expectation, not a new local rule.

An explicit all-positive sufficient criterion is to put
\(I=\sum_K I_K,\ J=\sum_K J_K\). Replace the rank-three
structural terms by \(173/8\), rank-four terms by \(130\),
and leave the others unchanged, calling their sum
\(\Gamma_{\rm reserved}\). For \(0\le p\le1/2\),

\[
 2W(H)\ge\Gamma_{\rm reserved}-106t+
 600\bigl[p(|U_0|-I)-p^2J\bigr].
\]

At \(p=1/2\) the last term is
\(300(|U_0|-I)-150J\). For \(J>0\) the best choice for this
particular bound is \((|U_0|-I)/(2J)\) clipped to \([0,1/2]\);
for \(J=0\) choose an endpoint according to the slope.
Alternatively use the exact expected short cost and actual
gap probability per component. The right side being
nonnegative certifies \(W(H)\ge0\) for such a pool; no existence
of a certifying pool for every host is asserted.

## SL4 — FINITE: marginal census and exact routed tests

The short tree marginal depends only on the masks
\((B_A,Q_A)\), the new vertex's block, and its possible
connector. For each tree and added vertex, the verifier
enumerates subsets in each block **excluding** that vertex,
combines their hit masks by union, and checks every reachable
transition. The blocks partition the vertices, so these
compressed transitions cover every possible one-vertex
addition. It also checks that all active rank-three mask
states leave every connector unhit and hit every leaf block.

| Tree rank / row | States | Marginal 0 | Marginal 1 | Long-gap states |
|---|---:|---:|---:|---:|
| 0 | 2 | 3 | 3 | 0 |
| 1 | 15 | 60 | 72 | 0 |
| 2 | 113 | 738 | 897 | 0 |
| 3 / 1 | 791 | 7,254 | 8,727 | 1 |
| 3 / 2 | 851 | 7,718 | 9,420 | 4 |
| 4 / 1 | 5,957 | 69,748 | 84,438 | 49 |
| 4 / 2 | 6,409 | 74,382 | 91,023 | 64 |
| 4 / 3 | 6,407 | 74,406 | 90,951 | 92 |

The new verifier checks the LF source pin and loads the
inspected SF verifier functions without executing its main.
It validates the two accepted spoke hosts and the analogous
rank-one chain with three copies of the same gadget (144 points,
9 centers). Each row-spoke endpoint is fixed; a collision variant
deliberately selects two distinct vertices in the same row of
each copy. These are actual routed choices, not arbitrary extra
ports. Host arithmetic and structural checks are rerun.
For \(p=0,1/8,1/3,1/2,1\) it compares the union dynamic program
with literal local sponsor subsets. For the chain it checks the
full Hall cost against the pinned exact cover backend and computes
the short cost from the restricted Hall rows.
The probabilities below are at \(p=1/2\); the verifier prints
all five. This is four routes on three hosts, not an exhaustive
host or routing census.

| Rank and routing | \(I\) | \(J\) | Expected short loss | Expected long loss | Quadratic short bound |
|---|---:|---:|---:|---:|---:|
| 1, distinct row choices | 0 | 3 | \(1/8\) | 0 | \(3/4\) |
| 3, distinct row choices | 0 | 10 | 0 | \(1/32\) | \(5/2\) |
| 3, row collisions | 0 | 15 | \(5/4\) | \(1/32\) | \(15/4\) |
| 4, row collisions | 0 | 21 | \(3/2\) | \(1/64\) | \(21/4\) |

The nonpositive control consists of the two intersecting triples
\(012,034\) and requests for leaves 1 and 3. Either alone costs
one and the pair together still costs one. At half retention the
exact expected cost is \(3/4\), not the coarse bound \(1\).
The historical nonpositive mixed-host and 28-point regressions
are also replayed, unchanged.

## Failed arguments, open step, and ledger

- **FAILED / CE:** charging only actual costs of individual or
  paired sponsors underestimates short cost. The rank-one
  arithmetic fixture contains three fixed chain requests (one
  per distinct center); every pair costs zero, but all three
  together cost one. Its expected short cost is \(p^3\).
  The quadratic exposure bound avoids this error by using a
  conservative unit-marginal bound, not actual pair costs.
- **FAILED:** charging the rank-three component's full credit
  to the long debit and then keeping that same full credit in
  the short-loss ledger. The accepted full five-port witness has
  an active debit \(600>556\). SL2 concerns the expectation and
  SL3 keeps only the unused amount.
- **INCOMPLETE / next:** choose a routed pool with sufficiently
  large \(|U_0|-I\) and sufficiently small \(J\), or exploit
  the exact higher-order tail information to lower its expected
  short loss, in the low-slack all-positive regime. Begin with
  singleton-rich pools carrying a small number of CORE8/EXT14 and
  saturated-tree requests; bound their incremental short loss
  *without* assuming the unproved mixed \(\chi\le8\)/291 estimate.
  The displayed routed tests show the coarse exposure can
  substantially overestimate the exact cost. No new universal
  bound or conditional density constant is asserted.

Numerical ledger unchanged: \(9/17\) reproduced project baseline;
\(9001/17000\) reported but not independently reproduced here;
\(252/475\) under pinned pure-CORE8 hypotheses only; \(5/9\)
remains the target. No formal certification or human review.

## Exact reproduction

From `E:\erdos-rs-0003`, Python 3.12.14 (MSC v.1944 AMD64), standard
library only, no seeds or random draws, no packages, network, or
writes. Expectations are exact fractions. Source was inspected and
its LF hash checked before execution. Assertions were enabled; all
five exited 0 with empty stderr. The distinct historical 28-point
host remains \((t,k,W)=(1,0,312)\), with
\((\tau(R),\tau(H))=(9,10)\).

```powershell
$py = Join-Path $HOME '.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe'
& $py -I -B scripts/verify_rs0003_short_loss.py
& $py -I -B scripts/verify_rs0003_spoke_forcing.py
& $py -I -B scripts/verify_rs0003_forced_cover.py
& $py -I -B scripts/verify_rs0003_joint_witness.py
& $py -I -B scripts/independent_phase27_incidence.py
```

SHA-256 (LF normalizes CRLF to LF); stderr was empty in all runs
with raw/LF `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

| Verifier | LF source SHA-256 | LF stdout SHA-256 |
|---|---|---|
| Short loss | `c28468edc86e387cd7e4540114313b4d63c849134bb97d4f83525edf73d7e268` | `6e22e1e10698af504a63929214d9354012532558dd3491865739ff71f0fe527f` |
| Spoke forcing | `e3cca112e19e8c570b9137063112b2d2284e41d69adb505b6da33116c0e4b9ae` | `de4259384791d50769b32ab813dc0d18f963caa85d9cab16d208df5087be11c7` |
| Forced cover | `986b2de6f19d010b144a000d7e7458f1b85f01f0a837b70908d2e89bf8b9954a` | `e0c55c8e5630366ecb8c27d8adf0481e320a3641a3200f6ecd6d3972dcace5ea` |
| Joint witness | `22911bd0024898e9ffb8ca0a2b711d93752c4fbb76bbb87c8115fd772bba18e8` | `c8e92ee919096c3d2383e691e4ace157d768c4db8ab11f55a5e02bbf2d3c8c98` |
| Historical incidence | `f6d80010ecdb5d48d49a013fd7919434ba5d1e554e71604733ffec0432293a6d` | `3e54c84644c5b426d9cb4cf184b9169a4a4e653616ce41932b93a39baf366aab` |

New verifier raw source
`601b3b8185319e7b0f5ea96edfbdb62e5b5e75706e8ea97aacd68b91b5714e07`;
raw stdout
`0172b28da8f4e18a24c473c4dc4a48e5659a1bf27e87308549a5266ec57dad76`.
The other raw digests match the accepted [SF handoff](RS-0003_SPOKE_FORCING_HANDOFF.md).
