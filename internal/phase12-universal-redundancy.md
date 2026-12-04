---
cursor:
  subagentId: "bc-0b9015a9-9945-55d5-85ac-a425775a2e36"
---

# Phase XII Ass4 — Universal redundancy / constant improvement

**Auditor:** worker `bc-0b9015a9-9945-55d5-85ac-a425775a2e36`  
**Task:** OL-61 (Ass4)  
**Date:** 2026-12-02 (America/Chicago)

**Priors:** Ass2 redundant-constraint audit; Ass3 critical-core audit (sibling); Phase XI HY floors; public Tao \(C_{5b}\) page for the asterisked \(9001/17000\) claim.

**Certificate / verifier:** same as Ass3  
`/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase12-ass3-ass4.json`  
`/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase12_ass3_ass4.py`

**Preserved:** OL-46/47 **`INCOMPLETE`**. No OPL checkout.

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED` · `HYPOTHESIS`

---

## 0) Layman’s summary

Unscrewing \(q\) bolts **together** without raising Sidon capacity improves the Henning–Yeo floor by a \(3q\) credit, i.e.
\[
\frac\alpha n\ge\frac9{17}+\frac{3}{17}\cdot\frac qn+\frac{6}{17n}
\]
whenever the midpoint cap \(m\le n-2\) holds. The asterisked public constant \(9001/17000\) sits exactly \(1/17000\) above \(9/17\), so beating it *asymptotically by redundancy alone* needs a uniform density \(q/n>1/3000\). Known examples split: Ma–Tang \(A_{\mathrm{base}}\) has \(q=0\) (fully critical), while self-similar \(S_K\) carries a thin removable fringe with \(q/n\gg 1/3000\). For would-be minimal counterexamples the news is sharper and negative for this path: plain HY on any \(\alpha\)-preserving core **cannot** push capacity up to \(g(n)\), because the core is still forced to keep at least \(L\) edges — the same floor that already tolerates the CE transversal. So the redundancy dichotomy is real as structure, but it does **not** yield an unconditional constant above \(9/17\). The published \(9001/17000\) reweighting is a different machine; it is not re-proved here.

---

## 1) Universal improvement formula — `ESTABLISHED`

### Theorem U1 (from Ass2 Theorem R)

If \(F\subseteq E\) is jointly removable of size \(q\) and \(m\le n-2\), then
\[
\alpha\ge\frac{9n+6+3q}{17},
\]
hence
\[
\boxed{\frac\alpha n\ge\frac9{17}+\frac{3}{17}\cdot\frac qn+\frac{6}{17n}.}
\]

Without the midpoint cap, the exact form is \(\alpha\ge(12n-3m+3q)/17\).

| Claim | Status |
|---|---|
| U1 formula | **`ESTABLISHED`** |
| Same with individually removable count in place of \(q\) | **`REFUTED`** (Ass2/Ass3) |

---

## 2) Beating \(9001/17000\) — threshold — `ESTABLISHED`

Public lower-bound table (Tao \(C_{5b}\)): asterisked \(9001/17000\) [OPL26], plain \(9/17\) [MT26].

Exact arithmetic:
\[
\frac{9001}{17000}-\frac9{17}=\frac1{17000},\qquad
\frac{17}{3\cdot 17000}=\frac1{3000}.
\]

**Theorem U2.** Ignoring the vanishing \(6/(17n)\) term, the redundancy increment \(3(q/n)/17\) exceeds \(1/17000\) iff
\[
\frac qn>\frac1{3000}.
\]
With the \(+6/(17n)\) term, for each fixed \(n\) the inequality \(\alpha/n\ge 9001/17000\) already follows from U1 whenever
\[
\frac{3q+6}{17n}\ge\frac1{17000}\iff 3000(3q+6)\ge 17n.
\]

| Claim | Status |
|---|---|
| \(9001/17000-9/17=1/17000\) | **`ESTABLISHED`** |
| Asymptotic need \(q/n>1/3000\) | **`ESTABLISHED`** |

---

## 3) Search: large edge-critical realizable AP-hypergraphs

Goal: find realizable examples with \(q_{\max}=0\) (obstructions to universal \(q/n>0\)) and examples with large \(q/n\).

| Example | \(n\) | \(m\) | \(\alpha\) | \(q_{\max}\) | \(q/n\) | Role |
|---|---:|---:|---:|---:|---:|---|
| \(A_{\mathrm{base}}\) | 14 | 12 | 8 | **0** | 0 | fully edge-critical extremal |
| \(O=S_0\) | 11 | 9 | 7 | 2 | \(2/11\approx 0.182\) | joint≪individual |
| \(S_1\) | 20 | 18 | 12 | \(\ge 1\) | \(\ge 0.05\) | fringe |
| \(S_2\) | 29 | 27 | 17 | \(\ge 1\) | \(\ge 0.034\) | fringe |
| Pasch | 6 | 4 | 4 | 1 | \(1/6\) | small core |

**Theorem U3.** There exist realizable \((4,5)\) AP-hypergraphs with \(q_{\max}=0\) (e.g. \(A_{\mathrm{base}}\)). — **`ESTABLISHED`**

**Corollary.** No universal positive lower bound \(q/n\ge\varepsilon>0\) holds for all \((4,5)\)-sets. — **`ESTABLISHED`**

**Observation.** Self-similar \(S_K\) at small \(K\) has \(q/n>1/3000\), so *those* examples already clear the U2 threshold — but an upper-bound construction with large \(q\) does not force large \(q\) in worst-case (CE / critical) instances.

| Claim | Status |
|---|---|
| Fully edge-critical realizable example (\(A_{\mathrm{base}}\)) | **`ESTABLISHED`** |
| Universal \(q/n>1/3000\) | **`REFUTED`** (counterexample \(A_{\mathrm{base}}\); also saturated CE would have \(q=0\)) |
| \(S_K\) fringe gives \(q/n>1/3000\) at \(K=0,1,2\) | **`ESTABLISHED`** (examples only) |

---

## 4) Dichotomy — structure vs CE-killing

### Structural dichotomy — `ESTABLISHED`

For any \((4,5)\) AP-hypergraph \(H\):

1. **Redundant branch.** If \(q_{\max}\ge 1\), U1 improves the plain HY floor by a \(3q\) credit; the \(\alpha\)-critical core \(H_\star\) has \(m-q_{\max}\) edges and is fully edge-critical relative to itself (Ass3).
2. **Critical branch.** If \(q_{\max}=0\), then \(H=H_{\mathrm{crit}}=H_\star\) is edge-critical: every edge has a unique-AP witness of size \(\alpha+1\).

In a **size-minimal CE**, Ass2 already caps \(q_{\max}\le m-L\); saturation \(m=L\) forces the critical branch.

### CE-killing via plain HY + redundancy — `REFUTED` as a method

**Theorem U4.** Let \(n\) be a jump residue and \(L=\lceil(17\tau_{\mathrm{CE}}-5n)/3\rceil\) with \(\tau_{\mathrm{CE}}=n-g(n)+1\). For every integer \(m_c\ge L\),
\[
\frac{12n-3m_c}{17}<g(n).
\]
In particular, Henning–Yeo applied to **any** \(\alpha\)-preserving spanning subgraph of a size-min CE cannot force \(\alpha\ge g(n)\).

*Proof.* Write \(x=12n-17g(n)\). Then
\[
17\tau_{\mathrm{CE}}-5n=x+17,\qquad L=\Bigl\lceil\frac{x+17}{3}\Bigr\rceil,
\]
so \(3L\ge x+17>x\). Hence if \(m_c\ge L\) then \(12n-3m_c\le 12n-3L\le 12n-(x+17)=17g(n)-17\), and
\[
\frac{12n-3m_c}{17}\le g(n)-1.
\]
∎

Verified on all jump survivors \(n<2000\) (certificate): the max HY lower bound after spending the entire \(q\le m-L\) budget is always \(\le g(n)-1\).

**Moral.** The dichotomy organizes structure, but the redundant branch **never upgrades a min CE past \(g(n)-1\)** inside plain HY. Killing CEs needs a sharper transversal inequality, geometric constraints on critical witnesses, or both.

| Claim | Status |
|---|---|
| Structural redundancy dichotomy | **`ESTABLISHED`** |
| Dichotomy + plain HY kills min CEs | **`REFUTED`** |
| Saturated CE ⇒ critical branch with \(\Delta\le 4\) (Ass2/5) | **`ESTABLISHED`** (conditional on existence) |

---

## 5) Review: reweighted HY / \(9001/17000\)

### Public statement (Tao \(C_{5b}\), accessed 2026-12-02)

Asterisked lower bound \(9001/17000\) [OPL26], described as a reweighting of Henning–Yeo:
\[
17000\,\tau\le 4009n+3990m+983h
\]
for linear \(F_7\)-free 3-uniform hypergraphs with no 3-regular subhypergraph (Lean: `nine001_le_sSup` / `Lab/HenningYeoK`, per that page).

### What follows if one grants the public form — `CONDITIONAL`

Assume \(h=0\) and \(m\le n-2\):
\[
17000\tau\le 4009n+3990(n-2)=7999n-7980,
\]
\[
\alpha\ge\frac{9001n+7980}{17000}=\frac{9001}{17000}n+\frac{7980}{17000}.
\]
So the constant \(9001/17000\) is exactly the \(h=0\) midpoint-capped consequence of that inequality. A positive \(h\) weakens the bound.

### Independent status in this Project — `INCOMPLETE`

- No OPL Lean checkout; the reweighting coefficients and the role of \(h\) were **not** re-derived from HY’s LP / weighting scheme here.
- Redundancy (U1) is orthogonal: it improves the **classical** \(17\tau\le 5n+3m\) by deleting edges, and does not recover \(9001/17000\) without a uniform \(q/n>1/3000\).
- Therefore OP-Labs does **not** claim \(c_*\ge 9001/17000\) as an established theorem in this audit.

| Claim | Status |
|---|---|
| Public form quoted accurately from Tao \(C_{5b}\) | **`ESTABLISHED`** (citation) |
| \(h=0,+\,m\le n-2\Rightarrow\alpha/n\ge 9001/17000\) | **`CONDITIONAL`** on the public inequality |
| Reweighting proved / audited here without OPL | **`INCOMPLETE`** |
| Redundancy alone ⇒ unconditional \(>9/17\) constant | **`INCOMPLETE`** (no proof; obstructed by \(q=0\) examples) |

---

## 6) Goal check: unconditional constant improvement?

| Route | Outcome |
|---|---|
| Plain HY + \(m\le n-2\) | \(9/17\) (Ma–Tang) — already known |
| Plain HY + joint redundancy | density \(9/17+3(q/n)/17\); needs uniform \(q/n>0\) — **blocked** by \(A_{\mathrm{base}}\) and by saturated-CE logic |
| Plain HY + redundancy vs min CEs | **cannot** force \(g(n)\) (U4) |
| Reweighted HY (public \(9001/17000\)) | not independently established here |
| Critical-core geometry / witnesses | Ass3 open (`INCOMPLETE`) |

**Verdict on the Ass4 goal.** Unconditional constant improvement past \(9/17\) via the redundancy method is **`INCOMPLETE`** — and the obstruction is mathematical (existence of \(q_{\max}=0\) extremals; CE cores stay HY-feasible), not merely missing computation. Honest status: do **not** advertise a new OP-Labs constant above \(9/17\) from Ass4.

---

## 7) OL-46/47 preservation

Nothing here bans deg-1 vertices or finishes multi-pair Conjecture B. Fully critical saturated CEs still allow \(\Delta\le 4\) with leaves (Ass2). OL-46/47 stay **`INCOMPLETE`**.

---

## 8) Verdict table (Ass4)

| ID | Statement | Status |
|---|---|---|
| U.1 | \(\alpha/n\ge 9/17+3(q/n)/17+6/(17n)\) for jointly removable \(q\), \(m\le n-2\) | **`ESTABLISHED`** |
| U.2 | Asymptotic beat of \(9001/17000\) via U.1 needs \(q/n>1/3000\) | **`ESTABLISHED`** |
| U.3 | Realizable fully edge-critical example (\(A_{\mathrm{base}}\), \(q=0\)) | **`ESTABLISHED`** |
| U.4 | Universal \(q/n>1/3000\) (or even \(q\ge 1\)) | **`REFUTED`** |
| U.5 | Structural dichotomy (redundant vs critical cores) | **`ESTABLISHED`** |
| U.6 | Dichotomy + plain HY forces \(\alpha\ge g(n)\) in min CEs | **`REFUTED`** |
| U.7 | Reweighted HY / \(9001/17000\) independently established | **`INCOMPLETE`** |
| U.8 | Unconditional constant \(>9/17\) from Ass4 methods | **`INCOMPLETE`** |
| U.9 | OL-46/47 | **`PRESERVED`** (`INCOMPLETE`) |
| U.10 | Independence from OPL | **`ESTABLISHED`** |

---

## 9) File outputs

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase12-universal-redundancy.md` | this audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase12-critical-core-audit.md` | Ass3 sibling |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase12-ass3-ass4.json` | shared certificate |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase12-session-report.md` | user-facing append |
