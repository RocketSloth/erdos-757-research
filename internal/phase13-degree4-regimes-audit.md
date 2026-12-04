---
cursor:
  subagentId: "bc-9e87e648-6246-5922-a5b1-e3cf1855b0b4"
---

# Phase XIII Ass5 — Difficult degree ≤4 balanced regimes

**Auditor:** worker `bc-9e87e648-6246-5922-a5b1-e3cf1855b0b4`  
**Task:** OL-65 (Ass5)  
**Date:** 2026-12-02 (America/Chicago)

**Priors (store only; no OPL):**
- Ass1–2: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-edge-deletion-realizability-audit.md` (WLOG edge-critical twin)
- Ass3: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-combined-potential-audit.md` (\(P=p+e(X)-4t+q\))
- Ass4: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-high-degree-pruning-audit.md` (vacuous on saturated \(\Delta\le 4\))
- Phase XI Ass1 conflict density; Phase XII Ass2 \(\Delta\le m-L+4\), saturated \(\Rightarrow\Delta\le 4\); min-CE no-isolate lemma

**Certificate / verifier:**  
`/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase13-ass5-degree4-regimes.json`  
`/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase13_ass5.py`

**Independence:** no OPL / `Erdos-757-Research` checkout. Exact `Fraction` / integer arithmetic only.

**Preserved:** OL-46/47 **`INCOMPLETE`**.

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED` · `HYPOTHESIS`

---

## 0) Layman’s summary

After Ass1–2 you may assume every bolt is load-bearing, and after Ass4 the leftover bolts never meet more than four times at one point on a saturated minimal counterexample. In that hard band the only free hinges are the two anchors (\(p=2\)), and the degree counts \(n_i=\#\{\deg=i\}\) must satisfy the exact balance
\[
3p=3n_0+2n_1+n_2-n_4.
\]
With no isolated points that becomes \(n_4=2n_1+n_2-6\): every extra leaf or deg-2 vertex must be paid for by deg-4 vertices. Deleting any matching pack of deg-\(\le 4\) vertices returns **nonpositive** Henning–Yeo credit \(e(X)-4t\), so the combined jar \(P\) cannot rise above the two anchors. That is why Ass3–4 stall here: the “difficult regimes” are precisely the edge-critical \(\Delta\le 4\) profiles with \(P=2\). Balance alone does **not** ban leaves (OL-46/47 stay open), and the finite census of profiles at \(\{20,22,35,37\}\) is large — no size is killed by counting degrees.

---

## 1) Setup

Let \(H\) be a 3-uniform linear MidInj hypergraph on \(n\) vertices with \(m\) edges (in particular: AP-hypergraph of a \((4,5)\)-set). Write \(p:=n-m\) (anchor count). Assume \(\Delta(H)\le 4\), and write
\[
n_i:=\#\{v:\deg(v)=i\}\qquad(i=0,1,2,3,4),
\]
so \(n=\sum_{i=0}^4 n_i\).

**Standing reductions used as hypotheses (already audited):**
1. WLOG \(H\) is edge-critical (Ass1–2 twin / \(\alpha\)-critical core).
2. On a saturated size-minimal CE (\(m=L\)), \(\Delta\le 4\) and \(q_{\max}=0\) (Phase XII Ass2; Ass4 prune empty).
3. MidInj forces \(p\ge 2\) for \(n\ge 2\) (Ma–Tang Lem 2.4).
4. Size-minimal CE has \(n_0=0\) (no isolated vertex).

Combined potential (Ass3): \(P=p+e(X)-4t+q\), and \(\alpha\ge(9n+3P)/17\) when the Ass3 hypotheses hold.

---

## 2) Balance identity — `ESTABLISHED`

### Theorem B (degree-profile balance)

Under MidInj and \(\Delta\le 4\),
\[
\boxed{3p=3n_0+2n_1+n_2-n_4.}
\]
Equivalently
\[
n_4=3n_0+2n_1+n_2-3p,
\]
and the deficiency form
\[
\sum_v\bigl(4-\deg(v)\bigr)=n+3p=4n_0+3n_1+2n_2+n_3.
\]

*Proof.* Handshaking: \(\sum\deg=3m=3(n-p)\). Expand
\[
n_1+2n_2+3n_3+4n_4=3n-3p.
\]
Subtract from \(3n=3\sum n_i\):
\[
3n-(n_1+2n_2+3n_3+4n_4)=3n_0+2n_1+n_2-n_4=3p.
\]
Deficiency: \(4n-3m=4n-3(n-p)=n+3p\). ∎

Certificate: identity holds on \(A_{\mathrm{base}}\) \((n_0,\ldots,n_4)=(0,0,7,6,1)\), seed \(O\) \((0,2,3,5,1)\), Pasch \((0,0,6,0,0)\).

| Claim | Status |
|---|---|
| Balance \(3p=3n_0+2n_1+n_2-n_4\) | **`ESTABLISHED`** |
| Deficiency \(n+3p=4n_0+3n_1+2n_2+n_3\) | **`ESTABLISHED`** |

---

## 3) Forced low-degree mass — `ESTABLISHED`

### Theorem L (no \(\{3,4\}\)-only support)

If \(n_0=n_1=n_2=0\), then \(3p=-n_4\le 0\), so \(p=0\). This contradicts MidInj \(p\ge 1\) (in particular \(p\ge 2\)). Hence every MidInj \(\Delta\le 4\) host has a vertex of degree \(\le 2\).

### Corollary (weight)

For \(p\ge 2\),
\[
3n_0+2n_1+n_2=3p+n_4\ge 6.
\]
In particular there is no cubic MidInj 3-graph and no 4-regular MidInj 3-graph.

| Claim | Status |
|---|---|
| MidInj+\(\Delta\le 4\) ⇒ some \(\deg\le 2\) | **`ESTABLISHED`** |
| Low-degree weight \(\ge 6\) when \(p\ge 2\) | **`ESTABLISHED`** |
| Cubic / 4-regular MidInj | **impossible** (`ESTABLISHED`) |

---

## 4) Saturated min-CE formulas — `ESTABLISHED`

On a saturated size-minimal CE: \(m=L=n-2\) at the Phase XI survivors \(\{20,22,35,37\}\), hence \(p=2\), \(q=0\), \(\Delta\le 4\), and \(n_0=0\). Theorem B specializes to
\[
\boxed{n_4=2n_1+n_2-6,\qquad n+6=3n_1+2n_2+n_3.}
\]
Feasibility forces \(2n_1+n_2\ge 6\) and all counts nonnegative integers summing to \(n\).

### Leaf-free subcase

If \(n_1=0\), then \(n_4=n_2-6\), so \(n_2\ge 6\). The “Pasch spine” \(n_2=6\), \(n_4=0\) gives \(n_3=n-6\) (all remaining vertices degree 3). \(A_{\mathrm{base}}\) realizes the next leaf-free slot \((n_2,n_3,n_4)=(7,6,1)\) at \(n=14\) (not a CE).

### Max leaf count

Taking minimal \(n_2=\max(0,6-2n_1)\) yields
\[
n_1\le\bigl\lfloor(n+6)/3\bigr\rfloor
\]
(sharp in the census: \(8,9,13,14\) at \(n=20,22,35,37\)).

### Census (exact; certificate)

| \(n\) | \# profiles \((n_1,n_2,n_3,n_4)\) | leaf-free | \(n_1\) max | \(n_4\) range |
|---:|---:|---:|---:|---|
| 20 | 58 | 8 | 8 | \(0..11\) |
| 22 | 68 | 9 | 9 | \(0..12\) |
| 35 | 149 | 15 | 13 | \(0..21\) |
| 37 | 164 | 16 | 14 | \(0..22\) |

| Claim | Status |
|---|---|
| Saturated formulas + census | **`ESTABLISHED`** |
| Leaf-free ⇒ \(n_2\ge 6\), \(n_4=n_2-6\) | **`ESTABLISHED`** |
| Balance alone ⇒ \(n_1=0\) | **`REFUTED`** (many leaf-positive profiles) |

**Obstruction reading.** The census is an explicit certificate that degree counting does **not** forbid a saturated CE: dozens of integer profiles remain at each survivor size. Profile nonexistence is **`INCOMPLETE`** / **not claimed**.

---

## 5) Potential stall in the \(\Delta\le 4\) band — `ESTABLISHED`

### Lemma M (matching credit)

If \(T=\{v_1,\dots,v_t\}\) meets no common edge (clean packing) and \(\deg(v_i)\le 4\), then
\[
e(X)-4t=\sum_i\bigl(\deg(v_i)-4\bigr)\le 0,
\]
with equality iff every deleted vertex has degree exactly \(4\).

*Proof.* Each term \(\deg-4\le 0\). ∎

Overlaps only decrease \(e(X)\) relative to \(\sum\deg\), so the inequality persists as an upper bound \(e(X)-4t\le\sum(\deg-4)\le 0\).

### Theorem S (potential collapse on saturated CE)

On a saturated edge-critical min CE (\(p=2\), \(q=0\), \(\Delta\le 4\)), every Ass3-eligible vertex deletion with the packing hypothesis contributes \(e(X)-4t\le 0\). Hence
\[
P=p+e(X)-4t+q\le 2.
\]
In particular the Ass4 high-degree feed is empty, and the only forced credit is the two anchors.

Feeding Ass3: \(\alpha\ge(9n+6)/17\), which is the classical MidInj HY floor — **no new asymptotic density**.

### Relation to \(9001/17000\)

Exact arithmetic (Ass3/Ass4 certificate reused):
\[
\frac{9001}{17000}-\frac9{17}=\frac1{17000},\qquad \frac{17}{3\cdot 17000}=\frac1{3000}.
\]
Uniform improvement past \(9001/17000\) needs \(P/n>1/3000+\varepsilon\). With \(P\le 2\), \(2/n\to 0\). Finite check: \((9n+6)/17\ge 9001n/17000\) iff \(n\le 6000\); at \(n=6001\) the \(P=2\) floor already sits \(1/17000\) below. So the difficult regimes are exactly those that block the Ass3–4 path to a new unconditional constant.

| Claim | Status |
|---|---|
| Matching \(\Delta\le 4\) deletion ⇒ \(e(X)-4t\le 0\) | **`ESTABLISHED`** |
| Saturated CE ⇒ \(P\le 2\) under Ass3 packing | **`ESTABLISHED`** |
| Unconditional \(c_*>9/17\) from deg≤4 balance/potential | **`INCOMPLETE`** |

---

## 6) Structural consequences for min CEs (summary)

| Consequence | Status |
|---|---|
| WLOG edge-critical + saturated ⇒ \(\Delta\le 4\), \(p=2\), \(q=0\) | prior **`ESTABLISHED`** |
| Degree counts obey \(n_4=2n_1+n_2-6\) | **`ESTABLISHED`** |
| Must carry low-degree weight \(\ge 6\) | **`ESTABLISHED`** |
| Leaf-free ⇒ at least six deg-2 vertices | **`ESTABLISHED`** |
| Ass3–4 potential cannot exceed \(P=2\) in this band | **`ESTABLISHED`** |
| Balance forbids deg-1 | **`REFUTED`** |
| Profile census forbids CE at \(20,22,35,37\) | **`INCOMPLETE`** |
| Full \(\delta\ge 2\) / OL-46/47 | **`PRESERVED`** (`INCOMPLETE`) |

**Moral.** Ass5 classifies the leftover battlefield after Ass1–4: an integer linear Diophantine band of degree profiles with a frozen potential \(P=2\). Further progress needs geometry beyond degree counts (witness designs, source packing, reweighted HY) — not more charging inside \(\Delta\le 4\).

---

## 7) What this does *not* do

1. Does not prove \(\alpha\ge g(n)\) or strict \(5/9\).
2. Does not ban deg-1 vertices (OL-46/47 preserved); balance explicitly allows leaves.
3. Does not rule out saturated CEs at \(20,22,35,37\) by profile counting.
4. Does not improve the unconditional constant past \(9/17\).
5. Does not re-prove reweighted HY / \(9001/17000\).
6. Does not depend on OPL formalizations.

---

## 8) Verdict table (Ass5)

| ID | Statement | Status |
|---|---|---|
| D.1 | Balance \(3p=3n_0+2n_1+n_2-n_4\) under MidInj \(\Delta\le 4\) | **`ESTABLISHED`** |
| D.2 | No MidInj support on degrees \(\{3,4\}\) only; weight \(\ge 6\) | **`ESTABLISHED`** |
| D.3 | Saturated CE: \(n_4=2n_1+n_2-6\), \(n+6=3n_1+2n_2+n_3\); census | **`ESTABLISHED`** |
| D.4 | Leaf-free ⇒ \(n_2\ge 6\), \(n_4=n_2-6\) | **`ESTABLISHED`** |
| D.5 | Matching \(\Delta\le 4\) deletion ⇒ \(e(X)-4t\le 0\) ⇒ \(P\le p\) | **`ESTABLISHED`** |
| D.6 | Saturated edge-critical ⇒ Ass3–4 stall at \(P=2\) | **`ESTABLISHED`** |
| D.7 | Balance alone forces \(n_1=0\) | **`REFUTED`** |
| D.8 | Unconditional constant \(>9/17\) from deg≤4 regimes | **`INCOMPLETE`** |
| D.9 | Degree profiles forbid saturated CEs | **`INCOMPLETE`** |
| X.1 | OL-46/47 / full \(\delta\ge 2\) / strict \(5/9\) | **`PRESERVED`** (`INCOMPLETE`) |
| X.2 | Independence from OPL | **`ESTABLISHED`** |

---

## 9) Paths

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-degree4-regimes-audit.md` | this audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase13-ass5-degree4-regimes.json` | certificate |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase13_ass5.py` | verifier |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase13-session-report.md` | user-facing append |
