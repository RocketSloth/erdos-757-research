---
cursor:
  subagentId: "bc-7e38067e-dda1-5a60-ba7c-eee830145d9e"
---

# Phase XIV Ass8 — Phase XIII leftover corrections

**Auditor:** worker `bc-7e38067e-dda1-5a60-ba7c-eee830145d9e`  
**Task:** OL-76 (Phase XIV Ass8)  
**Date:** 2026-12-02 (America/Chicago)

**Priors (store only; no OPL):**
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase13-session-report.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase14-session-report.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-affine-critical-families-audit.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-combined-potential-audit.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-reweighted-hy-audit.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-self-similar-allK-audit.md` (OL-70 remount: **do not reopen**)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/erdos-757-sources.md` (Ma–Tang extracts: Lemmas 2.3–2.5, 5.1–5.3, Thms 1.5–1.6 — **no Lemma 3.6**)

**Certificate:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase14-ass8-phase13-corrections.json`  
**Verifier:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase14_ass8_phase13_corrections.py`

**Preserved:** OL-46/47 **`INCOMPLETE`**. Independence from OPL: **`ESTABLISHED`**.  
**OL-70:** all-depth self-similar `(4,5)` remains **`ESTABLISHED`** — not reopened.

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED` · `HYPOTHESIS`

---

## 0) Layman’s summary

Six Phase XIII leftovers get cleaned without touching OPL or reopening the all-depth self-similar theorem.

1. **Affine copies of arbitrary size.** Stretch/shift a critical bolt pattern, park several copies far apart on different scales, and the Sidon numbers add while every bolt stays load-bearing. Fixed scale-3 towers work through three layers; beyond that you must vary the scale (a ratio-avoidance join). Ma–Tang’s Lemma 3.6 is **not** in the store extracts, so the argument here is independent.
2. **\(S_K\) twins and \(P/n\to 0\).** Only depths \(K\le 2\) were classified. That is not enough for arbitrary depth. Henning–Yeo only caps core anchors by a \(\Theta(n)\) bound with ratio \(\to 4/27\), so it does **not** prove density vanishing. The all-depth claim is **`INCOMPLETE`**; the finite \(K\le 2\) rows stay.
3. **Combined potential.** Vertex deletion always weakly decreases capacity; the nontrivial edge credit needs the **residual** after deleting vertices to keep the same capacity when those edges are removed — no double-counting.
4. **Reweighted \(h\).** On the public form, \(+983h\) sits on the \(\tau\) upper bound, so larger \(h\) weakens the Sidon floor. Store extracts never define \(h\); using \(h=0\) is **`CONDITIONAL`**, not free.
5. **Strict vs nonstrict.** Meeting \(3000P=n\) recovers exactly \(9001/17000\), not a strict improvement. Same hygiene for RH’s \(3990Q=n\) vs leading \(9002/17000\).
6. **OL-70** stays established.

---

## 1) Arbitrary-size affine-copy — `ESTABLISHED`

### Setup

Let \(A\) be a finite edge-critical \((4,5)\)-set (e.g. Ma–Tang \(A_{\mathrm{base}}\): \(n=14\), \(m=12\), \(\alpha=8\), \(q_{\max}=0\), \(p=2\)). Write \(H(A)\) for its AP-hypergraph. Affine maps preserve \((4,5)\), MidInj, \(\alpha\), and edge-criticality (Phase XIII AF1).

Abstract disjoint union (Phase XIII AF7): if \(H_1,H_2\) are vertex-disjoint edge-critical \(3\)-graphs, then \(H_1\sqcup H_2\) is edge-critical and \(\alpha(H_1\sqcup H_2)=\alpha(H_1)+\alpha(H_2)\).

### Theorem AFR1 (binary separated join)

Let \(A,B\subset\mathbb Q\) be finite \((4,5)\)-sets. There exist \(q\in\mathbb Q_{>0}\) and \(t\in\mathbb Q\) such that
\[
C:=A\cup(qB+t)
\]
satisfies:

1. \(|C|=|A|+|B|\) (disjoint blocks, \(A\) strictly left of \(qB+t\));
2. \(C\) is \((4,5)\);
3. \(H(C)=H(A)\sqcup H(qB+t)\) (no cross-AP edges);
4. \(\alpha(C)=\alpha(A)+\alpha(B)\);
5. if both hosts are edge-critical, so is \(C\).

*Proof (exact, store-independent).* Translate so \(\min A=\min B=0\). Let \(D_A=\max A\), \(D_B=\max B\). The ratio set
\[
\mathcal R:=\Bigl\{\frac{a-a'}{b-b'}:a,a'\in A,\ b\neq b'\in B\Bigr\}
\]
is finite. Pick \(q\in\mathbb Q_{>0}\setminus\mathcal R\), then
\[
t>D_A+\max\{D_A,qD_B\}
\]
so \(A\) lies strictly left of \(qB+t\).

**No cross midpoints / AP edges.** Every mixed absolute difference has size \(> \max\{D_A,qD_B\}\), hence cannot equal a within-block difference. A mixed-midpoint equation \(q(b_1-b_2)=a_1-a_2\) forces \(q\in\mathcal R\) unless both sides vanish. Thus every 3AP of \(C\) lies in one block, so \(H(C)\) is the disjoint union of the two block hypergraphs.

**Weak Sidon.** Within-block WS is inherited. Mixed pair-sums sit in an open band strictly between all \(A\)-sums and all \(qB+t\)-sums under the separation \(t\). Two distinct mixed sums collide iff \(q\in\mathcal R\). Hence \(C\) is weak Sidon.

**\((4,5)\).** By store Cor. D1: weak Sidon + linear \(\Leftrightarrow\) \((4,5)\). Each block is linear; no cross edges ⇒ \(H(C)\) linear. Alternatively, direct 4-set case analysis on split types \((1,3)/(3,1)/(2,2)\): mixed differences are pairwise distinct and larger than within-block diameters, so every 4-set yields at least five distinct pairwise distances.

**Independence / criticality.** Disjoint union ⇒ \(\alpha\) additive; AF7 ⇒ edge-criticality. ∎

### Theorem AFR2 (arbitrary \(r\))

For every integer \(r\ge 1\) there exist rationals \(q_i>0\), \(t_i\) such that
\[
C_r=\bigcup_{i=0}^{r-1}(q_i A+t_i)
\]
is a \((4,5)\)-set with \(|C_r|=r|A|\), no cross-AP edges, \(\alpha(C_r)=r\alpha(A)\), and \(H(C_r)\) edge-critical whenever \(A\) is. In particular for \(A=A_{\mathrm{base}}\),
\[
n=14r,\quad m=12r,\quad \alpha=8r,\quad p=2r,\quad \frac Pn=\frac{2r}{14r}=\frac17,\quad q_{\max}=0.
\]

*Proof.* Induction on \(r\). The \(r=1\) case is \(A\). Given \(C_r\), apply AFR1 to the pair \((C_r,A)\) to attach one more affine copy. ∎

### Finite certificates

| \(r\) | Construction | \(n\) | \(m\) | cross | criticality |
|---:|---|---:|---:|---:|---|
| 1 | \(A_{\mathrm{base}}\) | 14 | 12 | 0 | MIS **ESTABLISHED** |
| 2 | \(A\cup(3A+5000)\) | 28 | 24 | 0 | MIS **ESTABLISHED** (\(\alpha=16\)) |
| 3 | \(+\ (9A+10^6)\) | 42 | 36 | 0 | AF7+cross0 |
| 4 | var-scale join \(q=62\), \(t=2019009\) | 56 | 48 | 0 | AF7+cross0 |
| 5 | var-scale join \(q=73\), \(t=4168963\) | 70 | 60 | 0 | AF7+cross0 |

**Fixed scale \(3^i\) alone is insufficient past \(r=3\):** adjoining \(27A+D\) to the \(r=3\) tower fails weak Sidon for every tested \(D\) (D-independent mixed collisions). Variable scale (AFR1) repairs this — matching the Phase XIII “uniform all-\(r\) lemma **INCOMPLETE**” gap for *fixed* scale, now closed for *variable* scale.

### Ma–Tang Lemma 3.6 — store extracts

`erdos-757-sources.md` records Ma–Tang Lemmas 2.3–2.5, 5.1–5.3 and Theorems 1.5–1.6. **Lemma 3.6 is not present** in store extracts. Per assignment rule (“compare Ma–Tang 3.6 if available in store extracts only”), no extract comparison is performed. AFR1–2 are independent. (Public MT 3.6, if later extracted, is a subadditivity lemma \(h(C)\le h(A)+h(B)\) for existence of \(c_*\); AFR1 is stronger on the criticality / equality / no-cross-edge side needed here.)

| Claim | Status |
|---|---|
| AFR1 binary separated join | **`ESTABLISHED`** |
| AFR2 arbitrary \(r\) | **`ESTABLISHED`** |
| Finite towers \(r\le 5\) | **`ESTABLISHED`** |
| Fixed-scale \(3^i\) for all \(r\) | **`REFUTED`** as a uniform recipe (fails at \(r=4\)) |
| MT 3.6 comparison from store extracts | **`UNAVAILABLE`** |

---

## 2) Reaudit: \(S_K\) Ass2 twins and \(P/n\to 0\) — correction

### Phase XIII claim (AF.4)

Ass2 twins of \(S_0,S_1,S_2\) have \(p_{\mathrm{core}}\in\{3,4\}\), hence \(P/n\to 0\) “along the family.” Exact: \(4/12001<1/3000\).

### Finite reaudit — `ESTABLISHED`

| \(K\) | \(n\) | \(m\) | \(\alpha\) | \(q_{\max}\) | \(p\) | \(p_{\mathrm{core}}=p+q_{\max}\) | \(P/n\) |
|---:|---:|---:|---:|---:|---:|---:|---|
| 0 | 11 | 9 | 7 | 2 | 2 | 4 | \(4/11\) |
| 1 | 20 | 18 | 12 | 1 | 2 | 3 | \(3/20\) |
| 2 | 29 | 27 | 17 | 1 | 2 | 3 | \(3/29\) |

Ambient MidInj: \(p=n-m=2\) for every \(K\) (since \(m=9(K+1)\), \(n=11+9K\)). On the Ass2 twin, \(p_{\mathrm{core}}=2+q_{\max}\).

### All-depth extrapolation — `INCOMPLETE` (correction)

OL-70 establishes \(S_K\) is \((4,5)\) for every \(K\), so Ass2 twins exist at every depth. That does **not** bound \(q_{\max}(S_K)\).

**HY upper bound on the core (exact).** With \(\tau=4+4K\) and MidInj core \(m_{\mathrm{core}}=n-p_{\mathrm{core}}\),
\[
17\tau\le 5n+3m_{\mathrm{core}}=8n-3p_{\mathrm{core}}
\implies p_{\mathrm{core}}\le\frac{20+4K}{3}.
\]
Hence
\[
\frac{p_{\mathrm{core}}}{n}\le\frac{20+4K}{3(11+9K)}\xrightarrow{K\to\infty}\frac4{27}.
\]
The limit \(4/27\gg 1/3000\). HY alone **cannot** prove \(P/n\to 0\).

**Verdict correction.**

| Claim | Phase XIII | Ass8 correction |
|---|---|---|
| \(S_0..S_2\) cores: \(p_{\mathrm{core}}\in\{3,4\}\) | ESTABLISHED | **`ESTABLISHED`** (reconfirmed) |
| \(P/n\to 0\) along Ass2 twins for **all** \(K\) | claimed via finite rows | **`INCOMPLETE`** |
| Universal \(P/n>1/3000\) from forced ingredients | REFUTED (Ass3 C3) | **`REFUTED`** (unchanged; \(P=2\), \(n>6000\)) |
| Universal \(P/n>1/3000\) via \(S_K\) twins alone | claimed | **`INCOMPLETE`** as an all-depth constructive obstruction |

Finite \(K\le 2\) is **insufficient** for arbitrary depth. Closing all-depth \(P/n\to 0\) needs a structural bound \(q_{\max}(S_K)=o(n)\) (ideally \(O(1)\)).

---

## 3) Combined potential — residual-\(\alpha\) hygiene — `ESTABLISHED`

### What was already correct

For vertex deletion \(T\) with \(|T|=t\): always \(\alpha(H-T)\le\alpha(H)\). The useful hypothesis is equality \(\alpha(H-T)=\alpha(H)\). Writing “\(\alpha(H)\ge\alpha(H-T)\)” as a hypothesis is vacuous — **OK as a true inequality, not as a side condition**.

### Clarification (correction)

Let \(P=p+e(X)-4t+q\) as in Ass3. The edge credit \(q\) and the vertex ledger \(e(X)-4t\) may be combined **only** if there is a residual jointly removable set \(F\) in \(H':=H-T\) with
\[
\alpha(H'-F)=\alpha(H')=\alpha(H),\qquad |F|=q,
\]
and the edges counted in \(e(X)\) (those meeting \(T\)) are **not** also counted in \(F\).

Equivalently: deleted hyperedges credited as \(q\) must preserve residual \(\alpha\) **after** the vertex deletion. One may not:

- import a jointly removable set of the original \(H\) that ceases to be \(\alpha\)-preserving in \(H-T\);
- double-count an edge both in \(e(X)\) and in \(q\).

Ass3’s proof sketch already required “the same \(\alpha\) is retained after performing both”; this audit makes the residual order and no-double-count explicit. The inequality
\[
\alpha\ge\frac{9n+3P}{17}
\]
remains **`ESTABLISHED`** under the clarified hypotheses. Universal density / unconditional constant conclusions unchanged.

| Claim | Status |
|---|---|
| \(\alpha(H)\ge\alpha(H-T)\) always | **`ESTABLISHED`** (trivial) |
| Nontrivial: \(\alpha(H-T)=\alpha(H)\) | **`CONDITIONAL`** (hypothesis) |
| \(q\)-credit requires \(\alpha((H-T)-F)=\alpha(H-T)\) | **`ESTABLISHED`** (clarified) |
| No double-count \(e(X)\) and \(q\) | **`ESTABLISHED`** (clarified) |

---

## 4) Reweighted HY parameter \(h\) — sign / definition — `ESTABLISHED` (hygiene)

### Public form (citation; no OPL)

\[
17000\,\tau\le 4009n+3990m+983h
\]
(Tao \(C_{5b}\); Phase XIII Ass8).

### Sign — `ESTABLISHED`

The coefficient of \(h\) on the \(\tau\) upper bound is \(+983>0\). Larger \(h\) enlarges the RHS ⇒ weakens the deduced \(\alpha\) floor:
\[
\alpha\ge\frac{9001n+3990p-983h}{17000}.
\]
So \(h\) is a **nonnegative defect / slack** in the natural reading: \(h=0\) is the strongest special case of the public inequality.

### Definition — `INCOMPLETE` in store extracts

Neither Tao’s public blurb nor `erdos-757-sources.md` defines \(h\). Phase XIII treated it as “a nonnegative integer weakening the \(\tau\) upper bound.” That reading of **sign** is fine; a first-principles combinatorial definition (without OPL / Lean `HenningYeoK`) remains **`INCOMPLETE`**.

### Using \(h=0\) — `CONDITIONAL`

Any consequence that assumes \(h=0\) (leading constant \(9001/17000\), conditional CE kills \(\{20,22,35,37\}\), dominance vs classical HY\(\times 1000\)) is **conditional on \(h=0\) being admissible** for the instance class under consideration. It is **not** free from MidInj / \((4,5)\) alone until \(h\) is defined and shown to vanish.

| Claim | Status |
|---|---|
| Sign: \(+983h\) weakens \(\alpha\) floor | **`ESTABLISHED`** |
| Definition of \(h\) from store extracts | **`INCOMPLETE`** |
| Consequences under \(h=0\) | **`CONDITIONAL`** |

---

## 5) Strict vs nonstrict threshold hygiene — `ESTABLISHED`

### Classical combined potential

Exact:
\[
\frac{9001}{17000}-\frac9{17}=\frac1{17000},\qquad \frac{17}{3\cdot 17000}=\frac1{3000}.
\]
From \(\alpha\ge(9n+3P)/17\):
\[
\frac\alpha n\ge\frac{9001}{17000}\quad\Longleftrightarrow\quad 3000P\ge n
\]
(**nonstrict**). Equality \(3000P=n\) yields **exactly** \(9001/17000\), not a strict improvement.

- Example: \(P=2\), \(n=6000\): \(3000\cdot 2=6000\) ⇒ floor meets \(9001/17000\) with equality in the continuous form.
- At \(n=6001\): \(3000\cdot 2<6001\), so \(P=2\) fails the nonstrict test; need \(P\ge 3\).

**Uniform strict** improvement \(c_*>9001/17000\) still needs some \(\varepsilon>0\) with \(P/n\ge 1/3000+\varepsilon\) for all large instances (Ass3 C2). Writing “\(P/n>1/3000\)” for an asymptotic leading-coefficient lift is acceptable for \(\limsup\); claiming a uniform constant strictly above \(9001/17000\) from mere \(P/n\ge 1/3000\) (equality allowed infinitely often) is **not**.

### Reweighted path

Under RH+\(h=0\),
\[
\frac\alpha n\ge\frac{9001}{17000}+\frac{3990Q}{17000\,n}.
\]
Leading coefficient \(\ge 9002/17000\) needs \(3990Q\ge n\) (**nonstrict**). Equality \(3990Q=n\) gives continuous leading **exactly** \(9002/17000\), not higher.

| Claim | Status |
|---|---|
| \(3000P\ge n\Leftrightarrow\alpha/n\ge 9001/17000\) (nonstrict) | **`ESTABLISHED`** |
| Equality \(\neq\) strict improvement | **`ESTABLISHED`** |
| Uniform \(c_*>9001/17000\) needs \(+\varepsilon\) density | **`ESTABLISHED`** |
| RH: \(3990Q\ge n\) nonstrict for leading \(9002/17000\) | **`ESTABLISHED`** |

---

## 6) Self-similar all-depth — `PRESERVED ESTABLISHED` (OL-70)

No claim in OL-70 is reopened. Headline: \(S_K\) is `(4,5)` for every \(K\ge 0\) remains **`ESTABLISHED`**. Writeup Lemma 7/8 prose caveats from the remount stand as before; they are not re-litigated here.

---

## 7) Verdict table

| ID | Statement | Status |
|---|---|---|
| AFR.1 | Binary separated join: \((4,5)\), cross \(0\), \(\alpha\) additive, criticality | **`ESTABLISHED`** |
| AFR.2 | Arbitrary \(r\) affine-copy towers | **`ESTABLISHED`** |
| AFR.3 | Fixed-scale \(3^i\) uniform for all \(r\) | **`REFUTED`** |
| AFR.4 | MT 3.6 from store extracts | **`UNAVAILABLE`** |
| SK.1 | \(S_0..S_2\) cores \(p_{\mathrm{core}}\in\{3,4\}\) | **`ESTABLISHED`** |
| SK.2 | All-depth Ass2-twin \(P/n\to 0\) | **`INCOMPLETE`** (correction) |
| SK.3 | HY core bound \(\to 4/27\) | **`ESTABLISHED`** |
| CP.1 | Residual-\(\alpha\) / no-double-count for \(q\) | **`ESTABLISHED`** (clarified) |
| RH.h | Sign of \(h\); definition missing; \(h=0\) conditional | **`ESTABLISHED`** / def **`INCOMPLETE`** / use **`CONDITIONAL`** |
| THR | Strict vs nonstrict threshold hygiene | **`ESTABLISHED`** |
| OL70 | All-depth self-similar `(4,5)` | **`PRESERVED ESTABLISHED`** |
| X.1 | OL-46/47 | **`PRESERVED`** (`INCOMPLETE`) |
| X.2 | Independence from OPL | **`ESTABLISHED`** |

---

## 8) Paths

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-phase13-corrections-audit.md` | this audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase14-ass8-phase13-corrections.json` | exact certificate |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase14_ass8_phase13_corrections.py` | verifier |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase14-session-report.md` | user-facing Ass8 append |
