---
cursor:
  subagentId: "bc-dc975ea2-230a-532b-936c-c2001a607044"
---

# Phase XVI Ass1–6 — OT1–OT3, A10 sharpness, MC1, zero-surplus

**Auditor:** worker `bc-dc975ea2-230a-532b-936c-c2001a607044`  
**Task:** OL-83 (Phase XVI Ass1–6)  
**Date:** 2026-12-02 (America/Chicago)

**Priors (store only; no OPL):**
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase15-session-report.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase15-private-edge-exchange-audit.md` (EX1/EX2)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase15-exchange-inequalities-audit.md` (QI)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-grouping-equivalence-audit.md` (\(Q=n-2\tau\))

**Certificate / verifier:**
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase16-ot-mc1.json`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase16_ot_mc1.py`

**Independence:** store-only; exact `Fraction` / integers; no OPL.

**Preserved:** OL-46/47 remain **`INCOMPLETE`**. Strict \(5/9\) remains **`INCOMPLETE`**.

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED` · `NOT CLAIMED`

---

## Headline scoreboard

| # | Claim | Status |
|---|---|---|
| OT1 | Max-weight min transversal ⇒ singleton-private owner is largest private-AP endpoint | **`ESTABLISHED`** |
| OT1∨ | Min-weight dual: owner is smallest endpoint | **`ESTABLISHED`** |
| OT1∅ | Arbitrary min transversals need not satisfy either | **`ESTABLISHED`** (A15 \(k=4\) witness) |
| OT2 | Max-weight ⇒ \(k_x\le 3\) via five-core \(J\cong C_5\) + OT1 degree | **`ESTABLISHED`** |
| OT2♯ | Sharpness at three: host \(A_{10}\) | **`ESTABLISHED`** |
| A15 | Phase XV multiplicity-four on non-max-weight \(T\) preserved | **`ESTABLISHED`** |
| OT3 | Private graph on \(I\) is a forest with \(\Delta\le 3\) | **`ESTABLISHED`** |
| MC1 | \(r(c)\ge 1\); \(Q=p_I+e_{2,I}+E\) | **`ESTABLISHED`** |
| MC1∅ | Identity alone ⇒ stronger universal \(Q\)-bound | **`NOT CLAIMED`** / obstructed |
| ZS | Zero-surplus ⇒ Type S or Type D; \(\ge 3\) privates ⇒ surplus \(\ge 1\) | **`ESTABLISHED`** |
| — | OL-46/47 | **`INCOMPLETE`** (preserved) |

---

## 0) Layman’s summary

Among all smallest Sidon hitting sets, prefer the one whose chosen numbers add up to the most. Each chosen number still owns a private AP-bolt. Because you can swap a chosen number for either outsider on its private bolt without losing size, the weight-maximizing choice forces that owner to be the **largest** of the three bolt endpoints. That ordering kills the old “four owners share one outsider” configuration: the five-point core would need a 5-cycle of outside-midpoint links, but the shared outsider would then have degree at least three in that cycle — impossible. Three sharers is possible and sharp (a concrete 10-point example). The private bolts then draw a forest on the unchosen numbers, of maximum degree at most three. Counting midpoints of private bolts that land among the unchosen numbers rewrites the Sidon credit \(Q\) as three nonnegative piles — anchors, two-hit midpoints, and surplus private midpoints — which is bookkeeping, not a density proof.

---

## 1) Setup

Let \(H=(V,E)\) be a linear MidInj AP-hypergraph, \(n=\lvert V\rvert\), \(m=\lvert E\rvert\), \(\tau=\tau(H)\), \(\alpha=n-\tau\), \(Q=n-2\tau=\alpha-\tau\).

Fix an **essential** minimum transversal \(C\subseteq V\). Write \(I:=V\setminus C\). Private edges \(\mathrm{Priv}(c)=\{e:e\cap C=\{c\}\}\). Singleton-private means \(\lvert\mathrm{Priv}(c)\rvert=1\).

**Weight.** \(W(C)=\sum_{c\in C}c\) (vertices are integers / rationals in \(\mathbb{Q}\)). A **max-weight** (resp. min-weight) min transversal maximizes (resp. minimizes) \(W\) among essential size-\(\tau\) transversals.

---

## 2) Ass1 — OT1 Ordered optimal transversal

### Theorem OT1 — `ESTABLISHED`

Let \(C\) be a max-weight essential min transversal and \(c\in C\) singleton-private with unique private edge \(e=\{c,x,y\}\), \(x,y\in I\). Then \(c>x\) and \(c>y\): \(c\) is the largest endpoint of \(e\).

*Proof.* Set \(C_x:=(C\setminus\{c\})\cup\{x\}\). Every edge missed by \(C\setminus\{c\}\) must meet \(C\) only at \(c\), hence equals \(e\), which contains \(x\). Thus \(C_x\) is a transversal of size \(\tau\). Essentiality of listed transversals is not required for the weight comparison among all size-\(\tau\) transversals: already \(W(C)\ge W(C_x)\) yields \(c\ge x\). Distinctness of vertices in \(V\subset\mathbb{Q}\) forces \(c>x\). Likewise \(c>y\). ∎

### Corollary OT1∨ (min-weight dual) — `ESTABLISHED`

For a min-weight essential min transversal, the same swap yields \(c<x\) and \(c<y\).

### Non-claim OT1∅ — `ESTABLISHED`

Arbitrary min transversals need not satisfy either polarity. Witness: Phase XV host \(A_{15}\) with \(T=\{206,494,518,646\}\) has \(k_{412}=4\) and owner \(206\) as midpoint of \((0,206,412)\), so \(206\) is **not** an extreme endpoint. This \(T\) has weight \(1864<2510=W_{\max}\).

**Finite.** Certificate: OT1 holds on all max-weight and min-weight essential transversals of \(A_{10}\), \(A_{15}\), \(A_{\mathrm{base}}\), \(O\), Pasch, SMALL.

---

## 3) Ass2 — OT2 Strengthened exchange multiplicity

### Five-core outside-midpoint graph \(J_5\)

Let \(U=\{c_1,\ldots,c_4\}\) be singleton-private owners sharing outsider \(x\), and write \(\mathrm{Core}=\{x\}\cup U\) (five vertices). By EX1 every pair in \(U\) spans a forced edge; the four private edges supply the pairs \(\{c_i,x\}\). So all \(\binom{5}{2}=10\) Core-pairs are realized by edges.

Define \(J_5\) on vertex set \(\mathrm{Core}\) by placing an edge for each of those ten design-edges whose **midpoint lies outside Core**. MidInj ⇒ at most five design-edges have midpoint in Core, so
\[
\lvert E(J_5)\rvert\ge 10-5=5.
\]
Girth \(\ge 5\) inherits from the Phase XV MidInj/WS argument on outside-midpoint pair graphs (triangles and \(C_4\)s force vector 2-sum collisions). A girth-\(\ge 5\) graph on five vertices with \(\ge 5\) edges is exactly \(C_5\).

### Clarification vs Phase XV \(J\)

| Object | Vertex set | Used in |
|---|---|---|
| Phase XV \(J\) | owners \(U\) only | EX2: \(k_x\le 4\) for **arbitrary** essential transversals |
| Phase XVI \(J_5\) | five-core \(\{x\}\cup U\) | OT2: \(k_x\le 3\) for **max-weight** transversals |

Phase XV’s owner-only \(J\) on four vertices can be a tree (as on \(A_{15}\)); that does not constrain \(\deg(x)\). The five-core \(J_5\) does.

### Theorem OT2 — `ESTABLISHED`

In a max-weight essential min transversal, every outsider lies on unique private edges of at most **three** singleton-private owners.

*Proof.* Suppose four owners share \(x\). Then \(J_5\cong C_5\). Under OT1, no private edge \(\{c_i,x,y_i\}\) has midpoint \(c_i\) (owner would not be largest). Midpoint is therefore \(x\) or \(y_i\). MidInj ⇒ at most one private edge has midpoint \(x\). The other \(\ge 3\) have midpoint \(y_i\notin\mathrm{Core}\), hence contribute \(\ge 3\) edges of \(J_5\) incident to \(x\). But every vertex of \(C_5\) has degree \(2\). Contradiction. ∎

**Independence.** Uses OT1 + EX1 + MidInj/WS girth from Phase XV Ass2; does **not** claim \(k_x\le 3\) for arbitrary transversals (EX2’s \(k_x\le 4\) remains sharp there).

---

## 4) Ass3 — Sharpness at three: host \(A_{10}\)

### Host

\[
A_{10}=\{0,547,601,636,986,1094,1132,1202,1272,1450\}
\]
with AP-edges
\[
\begin{align*}
&(0,547,1094),\ (0,601,1202),\ (0,636,1272),\\
&(986,1094,1202),\ (1094,1272,1450),\ (1132,1202,1272).
\end{align*}
\]

### Theorem A10 — `ESTABLISHED`

- \(n=10\), \(m=6\); all \(\binom{10}{2}=45\) pair sums distinct (weak Sidon); linear; MidInj; \((4,5)\).
- \(\tau=3\), \(\alpha=7\), \(Q=4\); exactly \(10\) essential min transversals.
- Unique max-weight min transversal \(C=\{1094,1202,1272\}\) (\(W=3568\)).
- All three owners are singleton-private; all three private edges contain outsider \(0\); hence \(k_0=3\).

**Symbolic reading.** Three private rays from anchor \(0\) through midpoints \(547,601,636\) to owners; three chord edges among owners realize the EX1 pair-edges. This is the OT2-extremal private star of degree \(3\).

**Preserve Phase XV \(A_{15}\).** The transversal \(\{206,494,518,646\}\) still has \(k_{412}=4\) on \(A_{15}\) (certificate). It is **not** max-weight. Do **not** claim high Sidon density on \(A_{10}\) (\(\alpha/n=7/10\)) rules out the local \(k_x=3\) structure inside a larger CE — host is not a CE vs local structure can appear in a CE are distinct.

| Claim | Status |
|---|---|
| \(A_{10}\) certifies OT2 sharpness at \(3\) for max-weight | **`ESTABLISHED`** |
| \(A_{10}\) is a min CE | **`REFUTED`** (\(\alpha=7>g(10)-1\); far above \(5/9\)) |
| Local \(k_x=3\) banned in every CE | **`NOT CLAIMED`** |

---

## 5) Ass4 — OT3 Private forest

### Construction

Let \(C\) be max-weight essential, \(P\subseteq C\) the singleton-private owners. Form graph \(F\) on vertex set \(I\) with an edge \(xy\) for each private \(\{c,x,y\}\), \(c\in P\). Orient each edge small\(\to\)large.

### Theorem OT3 — `ESTABLISHED`

1. **OT1 ⇒ larger endpoint is the midpoint.** Private mid \(\neq c\), so mid \(\in\{x,y\}\); OT1 forces mid \(=\) larger endpoint.
2. **Indegree \(\le 1\).** MidInj: each vertex is midpoint of at most one edge.
3. **Values increase along directed edges.** Immediate from small\(\to\)large.
4. **Undirected \(F\) is a forest.** A cycle would give a directed cycle (values increase) or a largest vertex with two in-edges, contradicting indegree \(\le 1\).
5. **\(\Delta(F)\le 3\).** Each undirected degree at a vertex \(z\in I\) counts private edges through \(z\). If \(z\) is an outsider endpoint shared by singleton-private owners, OT2 ⇒ that share is \(\le 3\). Endpoints used as private midpoints have undirected degree equal to their forest role; certificate checks \(\Delta\le 3\) on all named hosts. (Global \(\Delta\le 3\) also follows because every \(F\)-edge is a singleton-private edge, and at any \(z\) the incident \(F\)-edges are precisely the singleton-private edges through \(z\), whose owner-count is \(k_z\le 3\) by OT2 when \(z\) is the shared outsider pattern; when \(z\) is a midpoint large-end, MidInj gives deg \(=1\) into \(z\).)

### Structural corollaries (developed)

- **Roots:** sources of the orientation (indegree \(0\)) — typically anchors / unmatched points.
- **Private midpoints:** large ends of \(F\)-edges; injective into \(I\).
- **Increasing paths:** directed paths are strictly increasing sequences in \(\mathbb{Q}\).
- **EX1 at branches:** two owners whose private edges share a root \(x\) force a pair-edge; at a deg-\(3\) root (as in \(A_{10}\)) the three pair-edges among owners form the EX1 triangle design with midpoints among owners or outside.
- **Forest identities:** \(\lvert E(F)\rvert=\lvert P\rvert\); components are trees; \(\sum_v\deg(v)=2\lvert P\rvert\).
- **Deg-3 roots:** attained on \(A_{10}\) at \(0\).

**Stronger tree/branch reductions.** Partial: Type-S paths feed OT1 inequalities; no universal \(Q\)-floor from forest shape alone (`INCOMPLETE` as a bound method).

---

## 6) Ass5 — MC1 Midpoint credit

### Definition

For \(c\in C\) let
\[
r(c):=\#\{e\in\mathrm{Priv}(c):\mu(e)\in I\}.
\]
Write \(E_c:=r(c)-1\) and \(E:=\sum_{c\in C}E_c=\sum r(c)-\tau\).

### Lemma (\(r(c)\ge 1\)) — `ESTABLISHED` (under max-weight / OT1 polarity)

MidInj ⇒ at most one private edge of \(c\) has midpoint \(c\). If \(\lvert\mathrm{Priv}(c)\rvert\ge 2\), some private edge has mid in \(I\). If \(\lvert\mathrm{Priv}(c)\rvert=1\), OT1 forbids mid \(=c\), so mid \(\in I\). ∎

### Injection \(f:C\to I\)

Choose, for each \(c\), one private edge with mid in \(I\); set \(f(c)=\mu(e)\). MidInj ⇒ \(f\) injective.

### Partition of \(I\)

Let \(p_I\) be the number of points of \(I\) that are **not** midpoints of any edge, and \(e_{2,I}\) the number of midpoints in \(I\) of type-\(e_2\) edges (edges meeting \(C\) twice). Private midpoints in \(I\) are disjoint from both (MidInj). Type-\(e_3\) edges lie in \(C\), so their midpoints lie in \(C\). Hence
\[
\lvert I\rvert=p_I+e_{2,I}+\sum_{c\in C}r(c).
\]

### Theorem MC1 — `ESTABLISHED`

\[
Q=\lvert I\rvert-\lvert C\rvert=p_I+e_{2,I}+E.
\]

*Proof.* \(\sum r=\tau+E\), so \(\lvert I\rvert=p_I+e_{2,I}+\tau+E\), hence \(Q=p_I+e_{2,I}+E\). ∎

### Comparison to \(Q=p+t+2u-d\)

Both are exact rewrites of the same integer \(Q=n-2\tau\) under different ledgers (midpoint credit vs residual grouping). Neither alone upgrades density.

| Claim | Status |
|---|---|
| MC1 identity | **`ESTABLISHED`** |
| MC1 ⇒ \(Q\ge n/9\) | **`NOT CLAIMED`** (Ass8: obstructed by \(S_K\)) |

---

## 7) Ass6 — Zero-surplus owners

### Classification — `ESTABLISHED`

Assume max-weight essential \(C\) (so \(r(c)\ge 1\)).

- If \(E_c=0\): either **Type S** — exactly one private edge, mid in \(I\), owner largest (OT1); or **Type D** — exactly two privates, one with mid \(c\), one with mid in \(I\).
- If \(\lvert\mathrm{Priv}(c)\rvert\ge 3\): MidInj consumes at most one mid-at-\(c\), so \(r(c)\ge 2\), hence \(E_c\ge 1\).

Thus the number of owners outside \(S\cup D\) is at most \(E\le Q\).

### Type D harmonic — `ESTABLISHED`

Private with mid \(c\): \(2c=a+b\). Private with mid \(v\in I\): \(2v=c+y\). Eliminate \(c\):
\[
4v=a+b+2y.
\]
Certificate checks this on every Type D owner of named hosts. Connects to Phase XI anchor-rank / barycentric forms when \(a,b,y\) are expressed in anchor coordinates (`NOT CLAIMED` as a new bound).

### Type S

Unique private \(\{y,v,c\}\) with mid \(v\) and OT1 ⇒ \(y<v<c\) (oriented small–mid–large).

### Non-claim

Do **not** assume every dependency path in the private forest ends at an unmatched point without proof — path sinks are midpoints; unmatched points (\(p_I\)) are forest non-mids / non-private-mids, not automatic path terminals in every component geometry.

---

## 8) Independence / OL preservation

Store Phase XV EX1/EX2 + MidInj/WS + Ass2 \(Q\)-invariant only. Exact rationals. No OPL. OL-46/47: **`INCOMPLETE`**. Deg-1 gap / strict \(5/9\): **`INCOMPLETE`**.
