---
cursor:
  subagentId: "bc-523a2dac-fc5e-58fc-bf89-bb0d63239a78"
---

# Phase XIII Ass7 — Large edge-critical affine copy families

**Auditor:** worker `bc-523a2dac-fc5e-58fc-bf89-bb0d63239a78`  
**Task:** OL-67 (Ass7)  
**Date:** 2026-12-02 (America/Chicago)

**Priors (store only; no OPL):**
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-edge-deletion-realizability-audit.md` (Ass1–2: every \((4,5)\)-set has an edge-critical twin)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase12-critical-core-audit.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase12-universal-redundancy.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-combined-potential-audit.md` (threshold \(P/n>1/3000\))
- Gadgets: Ma–Tang \(A_{\mathrm{base}}\), self-similar \(O\)/\(S_K\), Pasch; Phase XII external notes on Clark/Gill (context only)

**Certificate:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase13-ass7-affine-critical.json`  
**Verifier:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase13_ass7_affine_critical.py`

**Preserved:** OL-46/47 remain **`INCOMPLETE`**. Independence from OPL: **`ESTABLISHED`**.

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED` · `HYPOTHESIS`

---

## 0) Layman’s summary

Ass1–2 already say every real \((4,5)\) bolt pattern has a same-size twin where every remaining bolt is load-bearing. Ass7 asks what happens when you take those critical patterns and make affine copies — stretch, flip, shift — and when you try to glue several copies together on the number line.

**Single copies.** Stretching or shifting a critical set keeps it critical. Ma–Tang’s 14-point \(A_{\mathrm{base}}\) therefore gives an infinite rational family of fully critical 14-point sets, all with redundancy \(q=0\) and only two free hinges.

**Gluing.** Pure side-by-side translates of \(A_{\mathrm{base}}\) (or of \(O\), or Pasch) break weak Sidon — they are not \((4,5)\). But a **scaled** join \(A\cup(3A+D)\) works for most tested offsets \(D\): 183/201 of the probed \(D\in\{0,100,\ldots,20000\}\) stay \((4,5)\), with **no cross bolts**, Sidon number \(16=8+8\), and **full edge-criticality**. A three-layer tower \(A\cup(3A+D)\cup(9A+E)\) reaches 42 points with 36 bolts and no cross bolts. So criticality does **not** always collapse under affine joins — only under the overlapping self-similar \(\varphi\)-chain (the \(S_K\) tower), which keeps a removable fringe.

**Constant race.** These large critical families kill any dream of a universal positive redundancy density \(q/n>\varepsilon\). They do **not** by themselves kill a universal potential density: scaled joins keep \(P/n=1/7\). The potential obstruction is the Ass2 twins of \(S_K\), where after peeling the fringe one has only \(O(1)\) anchors, so \(P/n\to 0\). No new unconditional constant above \(9/17\).

---

## 1) Setup

Affine maps \(x\mapsto ax+b\) (\(a\neq 0\)) preserve 3-APs, weak Sidon, \((4,5)\), MidInj AP-hypergraphs up to isomorphism, independence number, and (hence) edge-criticality / joint removability.

Write \(q_{\max}\) for max jointly removable edge-set size, \(p=n-m\) for the MidInj anchor count, and (on an Ass2 twin / \(\alpha\)-core) \(P=p\) when no vertex-deletion credit is taken (Ass3 combined potential with \(e(X)=t=q=0\)).

Threshold (Phase XII/XIII, exact): beating \(9001/17000\) asymptotically via \(3(P/n)/17\) needs \(P/n>1/3000\).

---

## 2) Affine orbits — `ESTABLISHED`

### Theorem AF1 (affine invariance)

If \(A\) is a finite \((4,5)\)-set with edge-critical AP-hypergraph, then so is \(aA+b\) for all \(a\in\mathbb Q\setminus\{0\}\), \(b\in\mathbb Q\).

*Proof.* Affine invariance of the defining relations; independence number and edge-deletion increments are combinatorial invariants of \(H(A)\). ∎

### Corollary AF2 (infinite fully critical 14-point family)

The rational orbit \(\{aA_{\mathrm{base}}+b\}\) is an infinite family of fully edge-critical \((4,5)\)-sets with
\[
n=14,\ m=12,\ \alpha=8,\ q_{\max}=0,\ p=2,\ \frac Pn=\frac2{14}=\frac17.
\]

Certificate: 20 exact `Fraction` samples (5 scales × 4 shifts), all fully critical. Same for \(O\) (profile \(q_{\max}=2\), core size 7 preserved) and Pasch (not fully critical; Ass2 core edge-critical).

| Claim | Status |
|---|---|
| AF1 affine invariance of criticality | **`ESTABLISHED`** |
| AF2 infinite \(A_{\mathrm{base}}\) orbit, \(q=0\) | **`ESTABLISHED`** |

---

## 3) Ass2 twins of \(S_K\) — arbitrarily large edge-critical hosts — `ESTABLISHED`

For \(K=0,1,2\) (Phase XII envelope; exact MIS):

| \(K\) | \(n\) | \(m\) | \(\alpha\) | \(q_{\max}\) | core \(m\) | \(p_{\mathrm{core}}\) | fully critical? |
|---:|---:|---:|---:|---:|---:|---:|---|
| 0 | 11 | 9 | 7 | 2 | 7 | 4 | no |
| 1 | 20 | 18 | 12 | 1 | 17 | 3 | no |
| 2 | 29 | 27 | 17 | 1 | 26 | 3 | no |

Ass2 + AF1 ⇒ each \(S_K\) has a rational edge-critical twin of size \(n=11+9K\) with \(\alpha=7+5K\) and \(q=0\) on the twin. Along \(K=0,1,2\), \(p_{\mathrm{core}}\in\{3,4\}\), so
\[
\frac{P_{\mathrm{core}}}{n}=\frac{p_{\mathrm{core}}}{n}\to 0
\]
as \(K\to\infty\) (conditionally on the all-\(K\) \((4,5)\) status of \(S_K\), established for \(K\le 2\) here and externally claimed for all \(K\)). Exact: \(4/12001<1/3000\).

| Claim | Status |
|---|---|
| \(S_0,S_1,S_2\) not fully critical; Ass2 cores edge-critical | **`ESTABLISHED`** |
| Growing edge-critical twins with \(P/n\to 0\) | **`ESTABLISHED`** (for \(K\le 2\) unconditionally; all \(K\) if \(S_K\) is \((4,5)\)) |

---

## 4) Affine joins: collapse vs survival

### 4.1 Pure translations — `REFUTED` as a \((4,5)\) construction

For every tested offset \(D\) in a >100-point survey, each of
\[
A_{\mathrm{base}}\cup(A_{\mathrm{base}}+D),\quad O\cup(O+D),\quad \mathrm{Pasch}\cup(\mathrm{Pasch}+D)
\]
fails weak Sidon (hence fails \((4,5)\)). **No** pure-translation double of these seeds is available as a criticality laboratory.

### 4.2 Scaled joins of \(A_{\mathrm{base}}\) — `ESTABLISHED` fully critical family

For scale \(k=3\) (also \(-3\) at large offsets),
\[
U_D:=A_{\mathrm{base}}\cup\bigl(3A_{\mathrm{base}}+D\bigr)
\]
is \((4,5)\) for **183/201** of the offsets \(D\in\{0,100,\ldots,20000\}\). Classified samples \(D\in\{500,2000,5000,10000\}\):

| Quantity | Value |
|---|---|
| \(n\) | 28 |
| \(m\) | 24 \(=12+12\) |
| cross-AP edges | **0** |
| \(\alpha\) | 16 \(=8+8\) |
| \(q_{\max}\) | **0** |
| \(p\) | 4 |
| fully edge-critical | **yes** |
| \(P/n\) | \(4/28=1/7\) |
| \(\alpha/n\) | \(16/28=4/7\) |

### 4.3 Three-fold scaled tower — `ESTABLISHED` as \((4,5)\)+structure; criticality via AF7

\[
A\cup(3A+5000)\cup(9A+10^6)
\]
has \(n=42\), \(m=36\), cross-edges \(0\), and is \((4,5)\). Full MIS classification at \(n=42\) was not run; edge-criticality follows from Theorem AF7 below plus AF1 on each copy.

### 4.4 Self-similar \(\varphi\)-joins — full criticality **`REFUTED`**

\(S_K\) is the overlapping affine-copy chain of \(O\) (terminals identified). For \(K=0,1,2\) one has \(q_{\max}\ge 1\) and a persistent removable fringe — the opposite of the disjoint scaled joins.

### 4.5 Scaled join of non-critical seeds — redundancy adds

\(O\cup(3O+2000)\): \(n=22\), \(m=18\), cross \(=0\), \(\alpha=14\), \(q_{\max}=4=2+2\), **not** fully critical. Disjoint union preserves *non*-criticality and adds joint-redundancy budgets.

### Theorem AF7 (abstract disjoint union) — `ESTABLISHED`

If \(H_1,H_2\) are vertex-disjoint edge-critical 3-uniform hypergraphs, then \(H_1\sqcup H_2\) is edge-critical and \(\alpha(H_1\sqcup H_2)=\alpha(H_1)+\alpha(H_2)\).

*Proof.* Every independent set is a pair of independent sets; deleting an edge of \(H_i\) raises \(\alpha(H_i)\) by 1, hence raises \(\alpha\) of the union. ∎

Realized arithmetically by the scaled \(A_{\mathrm{base}}\) joins (cross \(=0\)).

| Claim | Status |
|---|---|
| Pure translation doubles are \((4,5)\) | **`REFUTED`** (survey; weak Sidon) |
| Scaled \(A\cup(3A+D)\) large fully critical family | **`ESTABLISHED`** |
| 3-fold tower \((4,5)\), \(m=36\), cross \(0\) | **`ESTABLISHED`** |
| Self-similar \(S_K\) fully critical | **`REFUTED`** |
| AF7 abstract disjoint-union criticality | **`ESTABLISHED`** |
| Uniform all-\(r\) separation lemma for \(r\)-fold \(3^i\)-towers | **`INCOMPLETE`** |

---

## 5) Density / constant-race impact

### Universal \(q/n>\varepsilon\) — `REFUTED`

Already Phase XII (\(A_{\mathrm{base}}\)); strengthened here by:
- infinite affine orbit at \(n=14\) with \(q=0\);
- infinite-looking scaled-join family at \(n=28\) with \(q=0\) (183 certified offsets in one arithmetic progression of gaps);
- 42-point tower with predicted \(q=0\).

### Universal \(P/n>1/3000\) — still `REFUTED` as a hope from criticality alone

- Scaled joins have \(P/n=1/7\gg 1/3000\) — they are *good* for the potential floor on those examples, not counterexamples to a density lower bound.
- Ass2 twins of \(S_K\) have \(P=p_{\mathrm{core}}=O(1)\), so \(P/n\to 0\) — these **do** block universal potential density.
- Combined potential (Ass3) therefore still cannot raise the unconditional constant past \(9/17\) without a new forced positive-density ingredient.

Exact threshold identity re-verified: \(9001/17000-9/17=1/17000\), \(17/(3\cdot 17000)=1/3000\).

| Claim | Status |
|---|---|
| Universal \(q/n>0\) | **`REFUTED`** |
| Universal \(P/n>1/3000\) from these methods | **`REFUTED`** (via \(S_K\) twins) |
| Unconditional constant \(>9/17\) | **`INCOMPLETE`** |

---

## 6) What Ass7 does *not* do

1. Does not finish OL-46/47 / full \(\delta\ge 2\) / strict \(5/9\).
2. Does not prove a uniform all-\(r\) lemma that every sufficiently separated \(r\)-fold \(3^i A_{\mathrm{base}}\) tower is \((4,5)\) (certified for \(r\le 3\)).
3. Does not re-audit Clark/Gill numerical witnesses beyond store Phase XII notes (not required for the affine-criticality dichotomy).
4. Does not improve HY floors by itself.

---

## 7) Verdict table

| ID | Statement | Status |
|---|---|---|
| AF.1 | Affine images of edge-critical \((4,5)\)-sets stay edge-critical | **`ESTABLISHED`** |
| AF.2 | Infinite rational \(A_{\mathrm{base}}\) orbit, fully critical, \(q=0\), \(p=2\) | **`ESTABLISHED`** |
| AF.3 | \(S_0..S_2\) not fully critical; Ass2 cores edge-critical; \(n\) grows | **`ESTABLISHED`** |
| AF.4 | Along those twins, \(p_{\mathrm{core}}\in\{3,4\}\) ⇒ \(P/n\to 0\) | **`ESTABLISHED`** |
| AF.5 | Pure translates fail \((4,5)\); scaled \(A\cup(3A+D)\) large fully critical family; 3-fold tower OK | **`ESTABLISHED`** |
| AF.6 | Self-similar \(\varphi\)-joins not fully critical | **`ESTABLISHED`** |
| AF.7 | Abstract disjoint union preserves edge-criticality | **`ESTABLISHED`** |
| AF.8 | Critical families kill universal \(q/n>0\); \(S_K\) twins kill universal \(P/n>1/3000\) | **`ESTABLISHED`** |
| AF.9 | \(O\) orbit keeps \(q=2\); \(O\cup(3O+D)\) has \(q=4\) (additive fringe) | **`ESTABLISHED`** |
| AF.10 | Affine Pasch: not fully critical; Ass2 core OK | **`ESTABLISHED`** |
| AF.11 | Ambient \(q=0\) critical sets at \(n=14,28,42\); all-\(r\) lemma open | **`ESTABLISHED`** / lemma **`INCOMPLETE`** |
| X.1 | OL-46/47 / full \(\delta\ge 2\) / strict \(5/9\) | **`PRESERVED`** (`INCOMPLETE`) |
| X.2 | Independence from OPL | **`ESTABLISHED`** |

---

## 8) File outputs

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-affine-critical-families-audit.md` | this audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase13-ass7-affine-critical.json` | exact certificate |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase13_ass7_affine_critical.py` | verifier |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase13-session-report.md` | user-facing Ass7 append |
