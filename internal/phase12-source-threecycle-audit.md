---
cursor:
  subagentId: "bc-10403cc0-bb6a-5ac1-895f-64a5b1ca1bb5"
---

# Phase XII Ass6/Ass7 — Source SCC three-cycle reduction audit

**Auditor:** worker `bc-10403cc0-bb6a-5ac1-895f-64a5b1ca1bb5`  
**Task:** OL-59 (Ass7 + Ass6 setup)  
**Date:** 2026-12-02 (America/Chicago)

**Sources (context only; no OPL clone):**
- Digraph \(D\) as in Phase XI Ass2: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-anchor-rank-audit.md`
- Essential-vertex slack drop: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/essential-interior-vertex-audit.md`
- CE slack table \(S_{\mathrm{CE}}\): `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-conflict-density-audit.md`
- Ma–Tang linearity / injective midpoints (arXiv:2602.23282v2 Lem 2.4–2.5)

**Independence:** no Open Problems Lab / `Erdos-757-Research` checkout used (none present on this VM). Exact integer / ceiling arithmetic only.

**Preserved:** OL-46/47 — full deg-1 ban and multi-pair Conjecture B for \(t\ge 2\) remain **`INCOMPLETE`**.

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED` · `HYPOTHESIS`

---

## 0) Layman’s summary

Midpoint bolts point to their two ends, making a directed dependency graph. A tiny “source” knot of three midpoints chasing each other (a strongly connected 3-cycle with nothing pointing in) can be snipped out of a would-be minimal counterexample. What’s left has independence number exactly one less than the whole graph, and the three external attachment points are mandatory in every maximum Sidon set of the leftover. That leftover sits at slack \(S+6\). Budgets \(\le 3\) cannot afford a mandatory vertex (dropping it costs 4 chips). On sizes \(n\equiv 1,6,8\pmod 9\) the leftover budget is \(1,3,2\), so such a source 3-knot is impossible. On \(n\equiv 2,4\pmod 9\) the leftover budget is \(5\) or \(4\) — the same ledger that usually permits essential vertices — so this cut does **not** kill the knot. Lonely-point / multi-pair gaps stay open.

---

## 1) Ass6 setup — digraph \(D\) (facts 1–6)

Let \((H,\mu)\) be a midpoint-oriented 3-uniform linear hypergraph with injective midpoint map \(\mu:E\to V\) (as for \(H(A)\) of a weak Sidon / \((4,5)\)-set). Write \(n=|V|\), \(m=|E|\), anchors \(A_0=V\setminus\mathrm{im}\,\mu\).

### Fact 1 — definition of \(D\) — `ESTABLISHED`

Directed graph \(D=D(H,\mu)\) on vertex set \(V\): for each edge \(\{l,v,r\}\) with \(\mu(e)=v\), put arcs \(v\to l\) and \(v\to r\).

### Fact 2 — out-degrees — `ESTABLISHED`

Every midpoint has out-degree exactly \(2\). Every non-midpoint (anchor) has out-degree \(0\).

### Fact 3 — nontrivial SCCs live in midpoints — `ESTABLISHED`

Any vertex of out-degree \(0\) is a singleton SCC. Hence every SCC of size \(\ge 2\) is contained in \(\mathrm{im}\,\mu\).

### Fact 4 — condensation is a DAG; sources exist — `ESTABLISHED`

Standard: the condensation of any finite digraph is a DAG, and every nonempty DAG has a source (in-degree \(0\)).

### Fact 5 — source SCC ⇒ no external midpoint touches it — `ESTABLISHED`

Let \(C\) be a source SCC. An arc into \(C\) would be \(u\to v\) with \(u\notin C\), \(v\in C\), hence \(u\) a midpoint of an edge having an endpoint in \(C\). Source forbids such arcs. Equivalently: **no edge with midpoint outside \(C\) is incident to \(C\)**.

### Fact 6 — incidence closure for source midpoint-SCCs — `ESTABLISHED`

Combined with injectivity of \(\mu\): each \(v\in C\subseteq\mathrm{im}\,\mu\) is the midpoint of exactly one edge \(e_v\), and Fact 5 says no other edge meets \(C\). So the only edges of \(H\) incident to \(C\) are \(\{e_v:v\in C\}\).

| Ass6 facts 1–6 | **`ESTABLISHED`** |
|---|---|

---

## 2) Ass7 — source 3-cycle configuration

### 2.1 Shape — `ESTABLISHED`

Let \(C=\{X,Y,Z\}\) be a source SCC of size \(3\). Each of \(X,Y,Z\) has out-degree \(2\). Both endpoints of any one midpoint-edge cannot lie in \(\{X,Y,Z\}\) for all three midpoints simultaneously (that would require three distinct midpoints on the single triple \(\{X,Y,Z\}\), contradicting injectivity of \(\mu\)). Hence each of \(X,Y,Z\) sends **exactly one** arc into \(C\) and **exactly one** arc outside \(C\).

The unique (up to labeling) strong digraph on three vertices with one out-arc each inside is a directed 3-cycle. Relabel so
\[
X\to Y\to Z\to X.
\]
Then there are external partners \(A,B,C\notin\{X,Y,Z\}\) with edges
\[
e_X=\{X,Y,A\},\quad e_Y=\{Y,Z,B\},\quad e_Z=\{Z,X,C\}
\]
and midpoint equations
\[
2X=Y+A,\qquad 2Y=Z+B,\qquad 2Z=X+C.
\]

### 2.2 Partners distinct by linearity — `ESTABLISHED`

Edges \(e_X,e_Y\) already share \(Y\). If \(A=B\) they would share two vertices, contradicting linearity. Likewise \(A\neq C\), \(B\neq C\). Also \(A,B,C\notin\{X,Y,Z\}\): e.g. \(A=Z\) makes \(e_X=\{X,Y,Z\}\), and \(e_Y=\{Y,Z,B\}\) then shares \(\{Y,Z\}\) with \(e_X\).

### 2.3 No other incidences — `ESTABLISHED`

Fact 6: the only edges of \(H\) meeting \(\{X,Y,Z\}\) are \(e_X,e_Y,e_Z\).

**Note (scope).** This configuration is *not* the arithmetic-forbidden “loose endpoint 3-cycle” of the realizability draft (that one has midpoints as a DAG layer and forces a repeated 2-sum). Summing the three equations here yields only \(A+B+C=X+Y+Z\) (a 3-sum), which weak Sidon alone does **not** forbid. The ban below is a **minimal-CE slack** ban, not an arithmetic prohibition.

---

## 3) Core reduction lemmas

Assume \(H\) is a size-minimal CE to \(\alpha\ge g(n)=\lceil 5n/9\rceil\), so \(n\bmod 9\in\{1,2,4,6,8\}\), \(\alpha(H)=a:=g(n)-1\), and
\[
S:=9a-5n=S_{\mathrm{CE}}\in\{-5,-1,-2,-3,-4\}
\]
on those residues respectively (Phase XI Ass1; recomputed here).

Write \(K:=H-\{X,Y,Z\}\) (induced on \(V\setminus\{X,Y,Z\}\)).

### Lemma A — \(\alpha(K)=a-1\) — `ESTABLISHED`

**Lower bound.** Size-minimality ⇒ \(\alpha(K)\ge g(n-3)\). Exact ceiling identity (certified \(n\le 2000\)): \(g(n)-g(n-3)=2\) on all jump residues, so \(g(n-3)=a-1\).

**Upper bound.** By Fact 6, in \(H-\{X,Y\}\) the three gadget edges are all gone (\(e_Z\) needs \(X\)), and no other edge meets \(Z\). Thus \(Z\) is an isolated vertex of \(H-\{X,Y\}\), and
\[
\alpha(H-\{X,Y\})=\alpha(K)+1.
\]
Induced subgraphs satisfy \(\alpha(H-\{X,Y\})\le\alpha(H)=a\), so \(\alpha(K)\le a-1\).

**Equality:** \(\alpha(K)=a-1\).

### Lemma B — \(A,B,C\) are essential in \(K\) — `ESTABLISHED`

Suppose a maximum IS \(S\) of \(K\) omits \(A\), so \(|S|=a-1\). Then \(S\cup\{X,Y\}\) is independent in \(H\):
- \(e_X=\{X,Y,A\}\) needs \(A\notin S\);
- \(e_Y=\{Y,Z,B\}\) needs \(Z\notin S\cup\{X,Y\}\);
- \(e_Z=\{Z,X,C\}\) likewise;
- no other edge meets \(X\) or \(Y\) (Fact 6).

Size \(a+1>\alpha(H)\), contradiction. Hence every max IS of \(K\) contains \(A\). Symmetrically \(B\) and \(C\). So \(A,B,C\) are essential in \(K\).

### Lemma C — slack identity \(s(K)=S+6\) — `ESTABLISHED`

\[
s(K)=9\alpha(K)-5(n-3)=9(a-1)-5n+15=(9a-5n)+6=S+6.
\]

Residue table (exact, all jump \(n\)):

| \(n\bmod 9\) | 1 | 2 | 4 | 6 | 8 |
|---|---|---|---|---|---|
| \(S_{\mathrm{CE}}\) | \(-5\) | \(-1\) | \(-2\) | \(-3\) | \(-4\) |
| \(s(K)=S+6\) | \(1\) | \(5\) | \(4\) | \(3\) | \(2\) |

### Lemma D — essential vertex drops slack by 4 — `ESTABLISHED`

Phase VI: if \(x\) is essential in a hypergraph piece of slack \(s\), then \(\alpha\) drops by \(1\) on deletion and \(s'=s-4\). Hereditary \(\alpha\ge g\) forces \(s'\ge 0\), so **no essential vertex when \(s\le 3\)**. Equivalent ceiling form on \(K\): \(\alpha(K-A)=a-2\) and \((a-2)-g(n-4)\in\{-1,0\}\) with \(-1\) precisely on residues \(\{1,6,8\}\).

---

## 4) Ban and probe

### Theorem (source 3-cycle ban on \(\{1,6,8\}\)) — `ESTABLISHED`

In a size-minimal CE, a source SCC of size \(3\) is impossible when \(n\bmod 9\in\{1,6,8\}\).

*Proof.* Lemmas A–C give \(s(K)\in\{1,3,2\}\le 3\) with an essential vertex \(A\) (Lemma B), contradicting Lemma D. ∎

### Probe residues \(\{2,4\}\) — `INCOMPLETE` (no contradiction from this cut)

| Residue | \(s(K)\) | After one essential | Verdict of this argument |
|---|---|---|---|
| \(2\) | \(5\) | \(1\ge 0\) | **no ban** |
| \(4\) | \(4\) | \(0\ge 0\) | **no ban** (classical \(s=4\) exception) |

Same ledger that leaves essential vertices open at slack \(4\) (Phase VI) and deg-1 open at residue \(2\).

**Failed strengthening (recorded, not used as a ban).** Containing \(\{A,B,C\}\) in every max IS of \(K\) does *not* by itself force \(\alpha(K-\{A,B,C\})=\alpha(K)-3\): sequential essentiality need not transfer to the deleted graph. The safe upper bound from a single essential vertex is only \(\alpha(K-\{A,B,C\})\le a-2\); the 3-uniform restoration \(T\cup\{X,Y,Z\}\) improves that to \(\le a-3\), which is **tight** against \(g(n-6)\) on residues \(\{2,4,6\}\) and does not kill \(\{2,4\}\).

---

## 5) What this does *not* do

1. Does not forbid source 3-cycles at \(n\equiv 2,4\pmod 9\).
2. Does not ban larger source SCCs (Ass8).
3. Does not arithmetically forbid the configuration in weak Sidon sets (only in size-min CEs on \(\{1,6,8\}\)).
4. Does not finish deg-1 / OL-46/47 / strict \(5/9\).
5. Does not claim the configuration must occur — only that it cannot, on those residues.

---

## 6) Scoreboard

| # | Claim | Status |
|---|---|---|
| Ass6.1–6.6 | Digraph \(D\), degrees, SCCs, source incidence closure | **`ESTABLISHED`** |
| Ass7.1 | Source size-3 SCC ⇒ directed 3-cycle + distinct external partners \(A,B,C\) | **`ESTABLISHED`** |
| Ass7.2 | \(\alpha(K)=a-1\) | **`ESTABLISHED`** |
| Ass7.3 | \(A,B,C\) essential in \(K\) | **`ESTABLISHED`** |
| Ass7.4 | \(s(K)=S+6\) with table \(1,5,4,3,2\) | **`ESTABLISHED`** |
| Ass7.5 | Ban source 3-cycles when \(n\bmod 9\in\{1,6,8\}\) | **`ESTABLISHED`** |
| Ass7.6 | Same ban for \(n\bmod 9\in\{2,4\}\) via this slack cut | **`INCOMPLETE`** |
| OL-46/47 / full \(\delta\ge 2\) | preserved | **`INCOMPLETE`** |

No refutation of the kickoff claim. Probe of \(\{2,4\}\) finds no contradiction from essential-slack alone.

---

## 7) Exact arithmetic certificate

`/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase12-source-threecycle-arith.json`

Checked all jump \(n\in[6,2000]\): \(S_{\mathrm{CE}}\) table, \(g(n)-g(n-3)=2\), \(s(K)=S+6\), and single-essential gaps \((a-2)-g(n-4)\) — **0 failures**.

---

## 8) OL-46/47 preservation checklist

| Item | Status |
|---|---|
| Full \(\delta\ge 2\) / deg-1 ban at residue 2 | **`INCOMPLETE`** (untouched) |
| Multi-pair Conjecture B, \(t\ge 2\) | **`INCOMPLETE`** (untouched) |
| Strict \(9\alpha>5n\) | **`INCOMPLETE`** (untouched) |
| Ass7 ban on \(\{1,6,8\}\) | **`ESTABLISHED`** (new; does not close OL-46/47) |
