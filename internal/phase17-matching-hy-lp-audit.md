---
cursor:
  subagentId: "bc-47f50672-83c3-544d-875a-17d6ebbd3f50"
---

# Phase XVII Ass6–8 — Matching base, HY slack, rational LP

**Auditor:** worker `bc-47f50672-83c3-544d-875a-17d6ebbd3f50`  
**Date:** 2026-12-02 (America/Chicago)

**Cert / constraints:**  
`data/certificates/phase17-weighted-53.json`  
`data/weighted_coefficient_constraints.json`  
**Verifier:** `scripts/verify_phase17_weighted_53.py`

---

## Ass6 — Maxdeg-2 matching base

### Layman

When no point meets more than two bolts, the bolts form paths and loops. The hitting-set size is “number of bolts minus a matching in the bolt-overlap graph.” That exact count sits comfortably inside the 53% budget for every path and loop checked.

### Identity

For linear 3-uniform \(H\) with \(\Delta\le 2\), the line graph \(L(H)\) is a disjoint union of paths and cycles, and
\[
\tau(H)=m-\nu(L(H)).
\]
Loose path on \(k\) edges: \(n=2k+1\), \(\tau=\lceil k/2\rceil\).  
Loose cycle on \(k\) edges: \(n=2k\), \(\tau=\lceil k/2\rceil\).

### Weighted check

At \((a,b)=(22/75,53/300)\), all paths and cycles with \(k\le 20\) satisfy \(\tau\le an+bm\) (certificate). Induction base for components: isolates/empty + these formulas.

### Haxell–Scott (arxiv:1406.7227)

Describes the polyhedron of coefficient triples \((\alpha,\beta,\gamma)\) for which \(\nu\ge\alpha n_3+\beta n_2+\gamma n_1-K\) on subcubic graphs. Relevant when lifting to \(\Delta(H)\le 3\) via \(L(H)\). For the \(\Delta(H)\le 2\) base, \(\nu(L(H))\) is exact without HS.

| \(\tau=m-\nu(L)\) for linear \(\Delta\le 2\) | **ESTABLISHED** |
|---|---|
| 53% coeffs on paths/cycles \(k\le 20\) | **ESTABLISHED** |
| Full subcubic lift via HS | **INCOMPLETE** |

---

## Ass7 — HY slack

Identities:
\[
J=5n+3m-17\tau\ge 0,\qquad 17\alpha=9n+3p+J.
\]
\[
\text{53\%}\iff 3p+J\ge n/100,\qquad
3p+J\ge n/1000\Rightarrow\alpha\ge\tfrac{9001}{17000}n.
\]
Weighted 53% is strictly stronger than HY near saturation (gap \((3n+2)/17\)). Forced anchors alone cannot supply linear slack.

| Identities + thresholds | **ESTABLISHED** |
|---|---|
| Universal linear slack | **INCOMPLETE** |

---

## Ass8 — Exact rational LP

Minimize \(a+b\) subject to \(a,b\ge 0\), \(a+4b\ge 1\), and verified construction constraints.

**Optimum under listed constraints:** \(a=3/11\), \(b=2/11\), \(a+b=5/11\), optimistic leading \(6/11\), achieved at \(a+4b=1\cap A_{\mathrm{base}}\).

**Blocking constraint** for smaller \(a+b\): \(14a+12b\ge 6\) with \(a+4b\ge 1\).

**53% target** (\(a+b\le 47/100\)): **feasible** on the constraint set. Same for \(9002/17000\), \(9003/17000\), \(9005/17000\).

**Do not certify** a universal bound: Ass5 irreducibles remain open.

| LP optimum / feasibility | **ESTABLISHED** (relative to listed constraints) |
|---|---|
| Universal coefficient inequality | **INCOMPLETE** |
