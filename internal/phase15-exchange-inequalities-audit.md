---
cursor:
  subagentId: "bc-a70924a5-a3a1-5126-9a38-40072d9aefaa"
---

# Phase XV Ass4 — Quantitative exchange inequalities

**Auditor:** worker `bc-a70924a5-a3a1-5126-9a38-40072d9aefaa`  
**Task:** OL-80 (Ass4)  
**Date:** 2026-12-02 (America/Chicago)

**Priors (store only; no OPL):**
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase15-session-report.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-grouping-equivalence-audit.md` (Ass1–2; \(Q=p+m-2\tau\))
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-critical-singleton-audit.md` (criticality ↔ opt-singleton)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-construction-grouping-census.md` (\(S_K\): \(Q/n\to 1/9\))
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-matching-deficiency-audit.md` / residual matching (anchors \(p=n-m\))

**EX1/EX2 dependence (re-sync 2026-12-02, America/Chicago):**  
`/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase15-private-edge-exchange-audit.md` is now **present** (Ass1–3 **`ESTABLISHED`**). Handshaking QI.1/QI.3/QI.4 and the \(\Delta\le 4\Rightarrow k_x\le 4\) bound remain unconditional. The binom injection QI.2 is now **`ESTABLISHED`** (prior EX1 landed). General EX2 beyond \(\Delta\le 4\) and rigid \(k_x=4\) are likewise **`ESTABLISHED`** by Ass2–3 (cited; not re-proved here). Uniform \(Q\)-density from QI alone stays **`INCOMPLETE`**.

**Certificate / verifier:**
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase15-ass4-exchange-inequalities.json`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase15_ass4_exchange_inequalities.py`

**Independence:** store-only; exact integers / `Fraction`; no OPL.

**Preserved:** OL-46/47 remain **`INCOMPLETE`**.

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED` · `NOT CLAIMED`

**Promotion note (Ass8 worker `bc-6d2f5c8e-6862-51f2-ab9d-f80350a80629`):** QI.2 / QI.EX2 / QI.rigid4 rows promoted below; original Ass4 proof text retained. Frontmatter ownership unchanged.

---

## Headline scoreboard

| # | Claim | Status |
|---|---|---|
| QI.1 | \(\sum_x k_x = 2\|P\|\) | **`ESTABLISHED`** |
| QI.3 | \(e_1 \ge 2\|C\| - \|P\|\) | **`ESTABLISHED`** |
| QI.4 | \(e_2+e_3 \le m - 2\|C\| + \|P\|\) | **`ESTABLISHED`** |
| QI.Δ | \(\Delta\le 4\Rightarrow k_x\le\deg(x)\le 4\) | **`ESTABLISHED`** |
| QI.2 | \(\sum_x \binom{k_x}{2} \le e_2\) | **`ESTABLISHED`** (EX1 prior) |
| QI.EX2 | EX2 \(k_x\le 4\) outside \(\Delta\le 4\) | **`ESTABLISHED`** (Ass2 prior) |
| QI.rigid4 | Rigid \(k_x=4\) attained | **`ESTABLISHED`** (Ass3 prior; min-CE incompatible) |
| QI.multi | Multi-vertex exchange bookkeeping | **`ESTABLISHED`** (structure; no new \(Q\)-floor) |
| QI.Pmm | Max/min \(\|P\|\) on named hosts | **`ESTABLISHED`** (census) |
| QI.Q | Uniform \(Q\ge n/9\) / \(Q/n\ge 501/8500+\delta\) from QI alone | **`INCOMPLETE`** (precise obstruction) |
| — | OL-46/47 | **`INCOMPLETE`** (preserved) |

**Bottom line.** With \(P\) the singleton-private private-edge system of an essential min transversal \(C\), the handshaking identities \(\sum k_x=2\|P\|\), \(e_1\ge 2\|C\|-\|P\|\), and \(e_2+e_3\le m-2\|C\|+\|P\|\) are unconditional. Under \(\Delta\le 4\), \(k_x\le 4\) is free from degree. With EX1 now established, each co-located singleton-private pair injects into a distinct type-\(e_2\) edge, so \(\sum\binom{k_x}{2}\le e_2\) is unconditional. These constraints do **not** force a uniform \(Q\)-density above the self-similar \(1/9\) asymptote: the worst-case exchange profile is all \(k_x\le 1\) (\(B=0\)), and Phase XIV Ass6 already realises \(Q/n\to 1/9\). OL-46/47 stay open.

---

## 0) Layman’s summary

Each number in a smallest Sidon hitting set “owns” at least one private bolt that no other chosen number hits. Owners with **exactly one** private bolt are the exchangeable ones. Counting how those private bolts meet outsiders gives hard arithmetic: twice the number of such bolts equals the sum of outsider-shares; owners with two or more private bolts pad the private-bolt total; leftover bolts that hit two or three chosen numbers fill the rest of the inventory. If two single-private owners share an outsider, the exchange lemma (EX1) forces a bolt through both owners — and those forced bolts cannot outnumber the two-hit bolts. In the degree-\(\le 4\) world no outsider can meet more than four such owners. None of this counting upgrades every host past the self-similar five-ninths density: you can spread private bolts so no two owners share an outsider, and the known tower already sits at one \(Q\)-credit per nine vertices.

---

## 1) Setup

Let \(H=(V,E)\) be a **linear** \(3\)-uniform hypergraph (in particular a realizable MidInj / \((4,5)\) AP-hypergraph), \(n=\lvert V\rvert\), \(m=\lvert E\rvert\), \(\tau=\tau(H)\), \(\alpha=n-\tau\), \(p=n-m\).

Fix an **essential** minimum transversal \(C\subseteq V\) (\(\lvert C\rvert=\tau\); deleting any point of \(C\) destroys the transversal property). For \(e\in E\) write
\[
e_i := \#\{\,e\in E:\lvert e\cap C\rvert=i\,\}\qquad(i=1,2,3),
\]
so \(e_1+e_2+e_3=m\) (every edge meets \(C\)).

**Private edges.** For \(c\in C\) let
\[
\mathrm{Priv}(c) := \{\,e\in E:e\cap C=\{c\}\,\}.
\]
Essentiality \(\Rightarrow \lvert\mathrm{Priv}(c)\rvert\ge 1\) for every \(c\in C\), and \(e_1=\sum_{c\in C}\lvert\mathrm{Priv}(c)\rvert\).

**Singleton-private system.** Call \(c\) **singleton-private** if \(\lvert\mathrm{Priv}(c)\rvert=1\). Let
\[
P := \{\text{the unique private edge of }c:c\text{ singleton-private}\},
\qquad s:=\lvert P\rvert.
\]
Owners outside this set are **multi-private**: \(\lvert\mathrm{Priv}(c)\rvert\ge 2\). Write \(M:=\tau-s\).

**Exchange multiplicities.** For \(x\in V\setminus C\),
\[
k_x := \#\{\,e\in P:x\in e\,\}.
\]
(Only singleton-private edges contribute.)

**EX1 / EX2 (OL-77; now landed — Ass1–3 `ESTABLISHED`).**

- **EX1.** If distinct singleton-private \(c,d\in C\) have their private edges both containing an outsider \(x\), then there exists an edge \(f\ni\{c,d\}\) (a “\(cd\)-edge”).
- **EX2.** \(k_x\le 4\) for every outsider \(x\) (stated globally; in the \(\Delta\le 4\) band this is absorbed by degree — QI.Δ).

---

## 2) Unconditional handshaking — QI.1, QI.3, QI.4

### Theorem QI.1 — `ESTABLISHED`

\[
\sum_{x\notin C} k_x = 2\lvert P\rvert = 2s.
\]

*Proof.* Each \(e\in P\) meets \(C\) in exactly one vertex, hence contributes exactly two vertices to \(V\setminus C\). Summing incidences between \(P\) and \(V\setminus C\) counts \(\sum k_x\) on the outsider side and \(2s\) on the edge side. ∎

### Theorem QI.3 — `ESTABLISHED`

\[
e_1 \ge 2\lvert C\rvert - \lvert P\rvert = 2\tau - s.
\]

*Proof.* Partition \(C\) into singleton-private owners (\(s\) of them, each contributing \(1\) private edge) and multi-private owners (\(M=\tau-s\) of them, each contributing \(\ge 2\) private edges):
\[
e_1 = \sum_{c\in C}\lvert\mathrm{Priv}(c)\rvert \ge s + 2M = s + 2(\tau-s) = 2\tau-s.
\]
Equality iff every multi-private owner has **exactly** two private edges. ∎

### Corollary QI.4 — `ESTABLISHED`

\[
e_2+e_3 = m-e_1 \le m-2\tau+s = m-2\lvert C\rvert+\lvert P\rvert.
\]

*Proof.* Immediate from QI.3 and \(e_1+e_2+e_3=m\). ∎

| Claim | Status |
|---|---|
| QI.1 handshaking | **`ESTABLISHED`** |
| QI.3 private lower bound | **`ESTABLISHED`** |
| QI.4 complementary upper bound | **`ESTABLISHED`** |

---

## 3) Degree bound and EX2 — QI.Δ / QI.EX2

### Lemma QI.Δ — `ESTABLISHED`

For every outsider \(x\),
\[
k_x \le \deg(x).
\]
In particular, under \(\Delta(H)\le 4\),
\[
k_x \le 4.
\]

*Proof.* Each singleton-private edge counted in \(k_x\) is an edge incident to \(x\). Distinct edges in \(P\) are distinct, so \(k_x\le\deg(x)\). ∎

Thus in the saturated Phase XII–XIV band \(\Delta\le 4\), the numerical content of EX2 is already present. The **independent** content of EX2 (banning \(k_x\ge 5\) even when \(\deg(x)\ge 5\), via forced \(cd\)-edges + weak Sidon) is now **`ESTABLISHED`** by Ass2 (`internal/phase15-private-edge-exchange-audit.md`).

| Claim | Status |
|---|---|
| \(k_x\le\deg(x)\) always | **`ESTABLISHED`** |
| \(\Delta\le 4\Rightarrow k_x\le 4\) | **`ESTABLISHED`** |
| EX2 beyond \(\Delta\le 4\) | **`ESTABLISHED`** (Ass2) |

---

## 4) Binom injection — QI.2 (`ESTABLISHED`; EX1 prior)

### Theorem QI.2 — `ESTABLISHED`

With EX1 (Ass1):
\[
\sum_{x\notin C}\binom{k_x}{2} \le e_2.
\]

*Proof.* Fix \(x\) with \(k_x\ge 2\). Each pair of distinct edges of \(P\) through \(x\) determines a pair of distinct singleton-private owners \(\{c,d\}\) (each owner contributes at most one edge to \(P\)). EX1 supplies a \(cd\)-edge \(f\ni\{c,d\}\).

**Type \(e_2\).** The witnessing edge for the failed exchange \((C\setminus\{c,d\})\cup\{x\}\) must avoid \(x\) and avoid \(C\setminus\{c,d\}\), hence \(f\cap C=\{c,d\}\) and \(f\) contributes to \(e_2\) (not \(e_3\)). Moreover \(x\notin f\): otherwise \(f=\{c,d,x\}\) would share the two-point set \(\{c,x\}\) with the private edge of \(c\), contradicting linearity.

**Injectivity.** Distinct owner-pairs yield distinct \(cd\)-edges by linearity (two vertices lie in at most one edge). A fixed owner-pair contributes to \(\sum\binom{k_x}{2}\) for **at most one** outsider: their two private edges share at most one vertex. Hence the map
\[
\{\text{pairs of }P\text{-edges co-located at some }x\} \longrightarrow \{\text{type-}e_2\text{ edges}\}
\]
is injective, and the count is \(\sum\binom{k_x}{2}\le e_2\). ∎

**Finite check (certificate; does not replace EX1).** On all essential min transversals of \(A_{\mathrm{base}}\) (\(201\) EX1-pairs), \(O\) (\(9\)), Pasch / SMALL (\(0\)), \(80\) affine images, and \(68\) random linear \((4,5)\) hosts at \(n\in\{8,9,10,11\}\): \(0\) EX1 failures, \(0\) QI.2 failures, every forced \(cd\)-edge has \(\lvert f\cap C\rvert=2\).

| Claim | Status |
|---|---|
| QI.2 under EX1 + linearity | **`ESTABLISHED`** |
| Finite EX1/QI.2 support | **pass** (cert) |

---

## 5) Rigid \(k_x=4\), criticality, anchors

### Rigid \(k=4\) — `ESTABLISHED` (Ass3 prior)

Under QI.Δ / EX2, \(k_x\le 4\). **Rigidity** \(k_x=4\) means some outsider meets four distinct singleton-private transversal vertices. Then QI.2 forces
\[
\binom{4}{2}=6\le e_2
\]
from that outsider alone. Attainment is Phase XV Ass3 (sharp 15-point host \(A_{15}\), WS + \((4,5)\), \(k_x=4\)) — now **`ESTABLISHED`**; min-CE incompatible (\(\alpha=11>8\)). Named seeds \(A_{\mathrm{base}}\), \(O\), affines realise \(k_{\max}\le 2\) only.

### Criticality link (Phase XIV Ass5)

A singleton-private owner \(c\) with \(\lvert\mathrm{Priv}(c)\rvert=1\) **need not** isolate that private edge as an optimal grouping singleton: the unique private edge may still be merged into a larger star at \(c\) together with type-\(e_2\)/\(e_3\) edges assigned to \(c\). Conversely, Ass5 says critical edges are exactly those isolable as opt-singletons — a dual packing statement, not an exchange multiplicity bound. No conflict with QI; no new \(Q\)-credit.

### Anchors

Phase XI: \(p=n-m\) under MidInj. QI never uses more than this identity plus \(Q=p+m-2\tau=n-2\tau=2\alpha-n\) (Ass2). Matching-deficiency / \(p_{\mathrm{live}}\) controls (Ass3–Ass4 Phase XIV; Ass5 Phase XV) are not required for QI.1–QI.4.

---

## 6) Multi-vertex exchanges

Suppose \(k_x=r\ge 2\), with singleton-private owners \(C_x\subset C\), \(\lvert C_x\rvert=r\).

**Single-outsider swap fails hard.** The candidate \(C'=(C\setminus C_x)\cup\{x\}\) has size \(\tau-r+1\), but misses every EX1-forced \(cd\)-edge among pairs in \(C_x\) (those edges avoid \(x\) by the linearity argument in §4). There are exactly \(\binom{r}{2}\) such edges, and they form the complete pair-system on \(C_x\). Covering them requires additional hits outside \(\{x\}\).

| \(r=k_x\) | Forced type-\(e_2\) edges |
|---:|---:|
| \(2\) | \(1\) |
| \(3\) | \(3\) |
| \(4\) | \(6\) |

So a genuine improving multi-vertex exchange must replace \(r\) owners by a set of size \(<r\) that transverses both the private edges through \(x\) **and** the \(\binom{r}{2}\) forced \(cd\)-edges — a strictly stronger demand than EX1’s pairwise obstruction. No uniform size drop \(\tau\mapsto\tau-1\) follows from \(k_x\) alone.

---

## 7) Max / min \(\lvert P\rvert\)

Among essential min transversals (certificate):

| Host | \(\tau\) | \(s_{\min}\) | \(s_{\max}\) | \(k_{\max}\) | \(Q\) |
|---|---:|---:|---:|---:|---:|
| \(A_{\mathrm{base}}\) | \(6\) | \(2\) | \(6\) | \(2\) | \(2\) |
| \(O\) | \(4\) | \(0\) | \(3\) | \(2\) | \(3\) |
| Pasch | \(2\) | \(0\) | \(0\) | \(0\) | \(2\) |
| SMALL | \(1\) | \(0\) | \(0\) | \(0\) | \(3\) |

**Maximising \(s=\lvert P\rvert\)** maximises the exchange pool \(\sum k_x=2s\) and the potential binom mass under concentration. **Minimising \(s\)** forces more double-private owners and tightens QI.3 toward \(e_1\ge 2\tau\) (Pasch: \(s=0\), \(e_1=4=2\tau\), equality). Both extremes occur on named hosts; neither forces a host-independent \(Q\)-lift.

---

## 8) Combination toward \(Q\) / uniform transversals — obstruction

Recall Ass2: at an optimal grouping, \(\alpha=(n+Q)/2\) with \(Q=p+m-2\tau=n-2\tau\). Thresholds (exact):
\[
\alpha\ge\frac{5n}{9}\iff Q\ge\frac{n}{9},\qquad
\frac{\alpha}{n}\ge\frac{9001}{17000}\iff\frac{Q}{n}\ge\frac{501}{8500},
\]
and a uniform margin \(\varepsilon\) needs \(Q/n\ge 501/8500+2\varepsilon\).

### Unconditional lower bound (QI.2 now established)

Write \(B:=\sum\binom{k_x}{2}\). Then
\[
m = e_1+e_2+e_3 \ge e_1+e_2 \ge (2\tau-s)+B.
\]
On a two-anchor host \(p=2\) (\(m=n-2\)):
\[
n-2 \ge 2\tau-s+B = 2(n-\alpha)-s+B
\quad\Rightarrow\quad
\alpha \ge \frac{n+2+B-s}{2}.
\]
Beating \(5n/9\) via this path needs
\[
B-s \ge \frac{n-18}{9}.
\]

### Exact obstruction — `ESTABLISHED` as obstruction

Under \(0\le k_x\le 4\) and \(\sum k_x=2s\),
\[
B-s = \sum_x \frac{k_x(k_x-2)}{2}.
\]
Per outsider: \(k=1\mapsto -\tfrac12\), \(k=2\mapsto 0\), \(k=3\mapsto \tfrac32\), \(k=4\mapsto 4\). The **minimum** is achieved by spreading into \(k_x\in\{0,1\}\) (no shared outsiders): \(B=0\), \(B-s=-s\ge -\tau\). Then the \(p=2\) bound collapses to
\[
\alpha \ge \frac{n+2-s}{2},
\]
which for admissible \(s\) up to \(\tau\) never yields a uniform linear improvement past constructions.

Phase XIV Ass6: self-similar \(S_K\) has \(Q=K+3\), \(n=11+9K\), so
\[
\frac{Q}{n}=\frac{K+3}{11+9K}\to\frac19,
\]
with exact gap
\[
\frac19-\frac{501}{8500}=\frac{3991}{76500}.
\]
QI+Δ≤4 is compatible with the all-\(k_x\le 1\) regime, hence **cannot** prove \(Q/n\ge 501/8500+\delta\) (nor even uniform \(Q\ge n/9\) beyond what constructions already saturate asymptotically).

| Claim | Status |
|---|---|
| QI ⇒ \(\alpha\ge(n+2+B-s)/2\) on \(p=2\) | **`ESTABLISHED`** |
| Worst-case \(B-s=-s\) under \(k_x\le 4\) | **`ESTABLISHED`** |
| Uniform \(Q\)-density from QI alone | **`INCOMPLETE`** |
| Obstruction = spread profile + \(S_K\to 1/9\) | **`ESTABLISHED`** (as obstruction) |

---

## 9) What Ass4 does *not* do

1. Does **not** re-prove EX1/EX2/Ass3 (cites Ass1–3 as priors; QI.2/EX2/rigid4 now promoted).
2. Does **not** prove uniform \(Q\ge n/9\) or beat \(9001/17000\).
3. Does **not** finish OL-46/47 / strict \(5/9\).
4. Does **not** claim a new unconditional constant — **`NOT CLAIMED`**.

---

## 10) File outputs

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase15-exchange-inequalities-audit.md` | this audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase15-ass4-exchange-inequalities.json` | finite + exact-Fraction certificate |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase15_ass4_exchange_inequalities.py` | verifier |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase15-session-report.md` | user-facing Ass4 append |
