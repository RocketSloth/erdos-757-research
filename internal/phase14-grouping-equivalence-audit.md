---
cursor:
  subagentId: "bc-47878da8-a7af-5a21-b8c5-febe7a1344e4"
---

# Phase XIV Ass1–2 — Conflict intersection graph \(G=L(H)\) and exact common-vertex grouping ≡ \(\tau\)

**Auditor:** worker `bc-47878da8-a7af-5a21-b8c5-febe7a1344e4`  
**Task:** OL-71 (Ass1–2)  
**Date:** 2026-12-02 (America/Chicago)

**Priors (store only; no OPL):**
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-conflict-density-audit.md` (\(\alpha+\tau=n\), HY floors)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-anchor-rank-audit.md` (\(p=n-m\) under MidInj)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase12-critical-core-audit.md` (cores / criticality)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-degree4-regimes-audit.md` (\(\Delta\le 4\) band)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase13-session-report.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase14-session-report.md`

**Certificate / verifier:**  
`/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase14-ass1-ass2-grouping.json`  
`/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase14_ass1_ass2_grouping.py`

**Independence:** no Open Problems Lab / `Erdos-757-Research` checkout. Exact `Fraction` / integer arithmetic only.

**Preserved:** OL-46/47 remain **`INCOMPLETE`**.

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED` · `NOT CLAIMED`

---

## 0) Layman’s summary

Each 3-term AP is a bolt. Draw a new graph whose dots are the bolts, and connect two dots whenever the bolts share a number. Because the host is linear, that shared number is unique, so every link in the new graph carries a clean label. A clump of bolts that all pass through one common number is a “star clump”; ordinary clumps of pairwise-sharing bolts need not share one number (Pasch already shows a triangle of bolts with three different hinges).

Packing every bolt into star clumps is exactly as hard as building a minimum Sidon transversal: the fewest clumps you need is exactly \(\tau=n-\alpha\). In the hard degree-\(\le 4\) band you can count clumps by size (\(4\)-clumps, \(3\)-clumps, \(2\)-clumps, singletons) and read Sidon capacity off the counts. When the packing is optimal the formula is exact, not merely a lower bound. Beating \(5/9\) or the asterisked \(9001/17000\) then becomes a pure inequality on one integer combination \(Q=p+t+2u-d\). The reformulation does **not** by itself prove those inequalities for every host — that remains open. OL-46/47 stay incomplete.

---

## 1) Ass1 — Conflict intersection graph \(G=L(H)\)

### Setup

Let \(H=(V,E)\) be a \(3\)-uniform **linear** hypergraph on \(n=\lvert V\rvert\) vertices with \(m=\lvert E\rvert\) edges (in particular: the AP-hypergraph of a \((4,5)\)-set; linearity is Ma–Tang Lem. 2.5 / Phase XI). Write \(\alpha=\alpha(H)\), \(\tau=\tau(H)\), so \(\alpha+\tau=n\).

**Midpoint / barycentric data (only as needed).** Under an injective midpoint map \(\mu\) (weak Sidon / MidInj), Phase XI anchor-rank gives \(p:=n-m\ge 2\) for \(n\ge 2\). No further barycentric analysis is used below.

### Definition (conflict intersection graph)

The **conflict intersection graph** \(G=L(H)\) is the simple graph with
\[
V(G)=E(H),
\]
and
\[
e\sim_G f \quad\Longleftrightarrow\quad e\cap f\neq\emptyset\quad(e\neq f).
\]
By linearity, \(\lvert e\cap f\rvert\le 1\), so whenever \(e\sim_G f\) the intersection is a singleton \(\{v_{ef}\}\). Label the \(G\)-edge \(\{e,f\}\) by \(v_{ef}\).

| Claim | Status |
|---|---|
| \(G=L(H)\) well-defined; linearity ⇒ unique intersection labels | **`ESTABLISHED`** |

### Ordinary cliques vs common-vertex cliques

**Common-vertex clique.** A set \(S\subseteq E(H)\) is a **common-vertex clique** if \(\bigcap_{e\in S}e\neq\emptyset\) (equivalently: \(S\) is contained in the star of a single vertex \(v\in V\)). Every common-vertex set of size \(\ge 2\) is a clique in \(G\), and the full star \(\mathrm{st}(v)=\{e\in E:v\in e\}\) is a clique of size \(\deg(v)\). Under linearity, \(\bigcap\mathrm{st}(v)=\{v\}\) whenever \(\deg(v)\ge 2\).

**Ordinary clique.** Any clique of \(G\). Every common-vertex clique is an ordinary clique; the converse fails.

**Certificate (Pasch).** On \(\{0,4,7,8,9,14\}\) the three edges
\[
\{0,4,8\},\;\{0,7,14\},\;\{4,9,14\}
\]
form a \(K_3\) in \(G\) with pairwise labels \(0,14,4\) respectively and empty triple intersection — an ordinary clique that is **not** a common-vertex clique. The same phenomenon appears in \(A_{\mathrm{base}}\) and the self-similar seed \(O\).

| Claim | Status |
|---|---|
| Stars = common-vertex cliques in \(G\) | **`ESTABLISHED`** |
| Ordinary clique ⇏ common-vertex clique | **`ESTABLISHED`** (Pasch \(K_3\); also \(A_{\mathrm{base}}\), \(O\)) |
| Max common-vertex clique size \(=\Delta(H)\) | **`ESTABLISHED`** |

---

## 2) Ass2 — Exact conflict-grouping equivalence (PRIMARY)

### Definition (common-vertex grouping)

A **common-vertex grouping** of \(H\) is a partition
\[
E(H)=S_1\sqcup\cdots\sqcup S_k
\]
into nonempty parts such that each \(S_i\) is a common-vertex set (there exists \(v_i\in V\) with \(S_i\subseteq\mathrm{st}(v_i)\)). Call \(k\) the **size** of the grouping, and \(\{v_1,\ldots,v_k\}\) a **cover set** of the grouping (vertices need not be distinct in the abstract definition, but an optimal grouping may always be taken with distinct covers — see below).

### Theorem G1 (grouping ≡ transversal) — `ESTABLISHED`

\[
\min\bigl\{\,k:\text{there is a common-vertex grouping of size }k\,\bigr\}
\;=\;
\tau(H).
\]
Equivalently: the edge set admits a partition into \(k\) nonempty common-vertex groups if and only if \(\tau\le k\), and the minimum such \(k\) equals \(\tau=n-\alpha\).

*Proof.*  
(\(\tau\ge\) min grouping.) Let \(T\) be a transversal of size \(\tau\). For each edge \(e\) choose some \(v_e\in T\cap e\), and set \(S_v:=\{e:v_e=v\}\) for \(v\in T\). Discard empty \(S_v\). The nonempty parts partition \(E\) into at most \(\tau\) common-vertex groups. If some \(v\in T\) is redundant ( \(T\setminus\{v\}\) still hits every edge), delete it and repeat; an inclusion-minimal transversal yields **exactly** \(\tau\) nonempty groups.  

(\(\tau\le\) min grouping.) Conversely, if \(E=S_1\sqcup\cdots\sqcup S_k\) with \(S_i\subseteq\mathrm{st}(v_i)\), then \(\{v_1,\ldots,v_k\}\) meets every edge, so \(\tau\le k\). ∎

| Claim | Status |
|---|---|
| Min common-vertex grouping size \(=\tau=n-\alpha\) | **`ESTABLISHED`** |
| Partition into common-vertex groups ⇔ each part covered by one original vertex | **`ESTABLISHED`** (by definition + G1) |

**Finite checks.** On \(A_{\mathrm{base}}\) (\(n=14,\tau=6\)), \(O\) (\(n=11,\tau=4\)), Pasch (\(n=6,\tau=2\)), and \(\{0,2,3,6,10\}\) (\(n=5,\tau=1\)), an essential minimum transversal produces a grouping of size exactly \(\tau\) (certificate).

---

## 3) Ass2 — Degree \(\le 4\) ledger

Assume \(\Delta(H)\le 4\) (the saturated min-CE band after Phase XII–XIII). In any common-vertex grouping every part has size in \(\{1,2,3,4\}\). Write
\[
\begin{aligned}
u&=\#\{\text{parts of size }4\},\\
t&=\#\{\text{parts of size }3\},\\
b&=\#\{\text{parts of size }2\},\\
d&=\#\{\text{parts of size }1\},
\end{aligned}
\]
so
\[
\boxed{m=3t+4u+2b+d,}
\qquad
k=t+u+b+d.
\]
(The cover vertex of a size-\(s\) part must have degree \(\ge s\); under \(\Delta\le 4\) this is feasible.)

### Lemma L1 (transversal from grouping) — `ESTABLISHED`

Any such grouping yields a transversal of size \(\le k=t+u+b+d\), hence \(\tau\le t+u+b+d\) and
\[
\alpha=n-\tau\ge n-(t+u+b+d).
\]

### Theorem G2 (closed form) — `ESTABLISHED`

Let \(p=n-m\). For any \(\Delta\le 4\) grouping with parameters \((t,u,b,d)\),
\[
\boxed{\alpha\ge\frac{n+p+t+2u-d}{2}.}
\]

*Proof.* From \(m=3t+4u+2b+d\) and \(k=t+u+b+d\),
\[
m-2k=t+2u-d.
\]
Thus \(k=(m-t-2u+d)/2\), and
\begin{align*}
n-k
&=\frac{2n-m+t+2u-d}{2}
=\frac{n+(n-m)+t+2u-d}{2}
=\frac{n+p+t+2u-d}{2}.
\end{align*}
Lemma L1 gives \(\alpha\ge n-k\). (Note \(b\) cancels.) ∎

Define the **grouping charge**
\[
Q:=p+t+2u-d.
\]
Then \(\alpha\ge(n+Q)/2\).

### Theorem G3 (exactness at optimum) — `ESTABLISHED`

If the grouping is **optimal** (\(k=\tau\)), then equality holds:
\[
\alpha=\frac{n+p+t+2u-d}{2}=\frac{n+Q}{2}.
\]
In particular \(n+Q\) is even, and
\[
Q=p+m-2\tau
\]
depends only on \((n,m,\tau)\) (equivalently on \((n,p,\alpha)\)), not on how the optimal parts are split among sizes — every optimal grouping yields the same \(Q\).

*Proof.* Optimality ⇒ \(\alpha=n-k\), and the algebra of G2 is an identity. For the invariant: \(Q=p+(m-2k)=p+m-2\tau\). ∎

| Claim | Status |
|---|---|
| \(m=3t+4u+2b+d\), \(\tau\le t+u+b+d\) | **`ESTABLISHED`** |
| \(\alpha\ge(n+p+t+2u-d)/2\) | **`ESTABLISHED`** |
| Optimal grouping ⇒ equality (exact \(\alpha\)) | **`ESTABLISHED`** |
| \(Q=p+m-2\tau\) invariant of optimal groupings | **`ESTABLISHED`** |

**Certificate (exact).**

| Host | \(n\) | \(m\) | \(p\) | \(\alpha\) | \(\tau\) | \(Q\) | \((n+Q)/2\) |
|---|---:|---:|---:|---:|---:|---:|---:|
| \(A_{\mathrm{base}}\) | 14 | 12 | 2 | 8 | 6 | 2 | 8 |
| \(O\) | 11 | 9 | 2 | 7 | 4 | 3 | 7 |
| Pasch | 6 | 4 | 2 | 4 | 2 | 2 | 4 |
| \(\{0,2,3,6,10\}\) | 5 | 2 | 3 | 4 | 1 | 3 | 4 |

---

## 4) Ass2 — Threshold conditions (exact rationals)

Work throughout with an **optimal** \(\Delta\le 4\) grouping, so \(\alpha=(n+Q)/2\).

### Theorem T5 (exact \(5/9\) condition) — `ESTABLISHED`

\[
\alpha\ge\frac{5n}{9}
\quad\Longleftrightarrow\quad
Q\ge\frac{n}{9}
\quad\Longleftrightarrow\quad
p+t+2u-d\ge\frac{n}{9}.
\]

*Proof.* \((n+Q)/2\ge 5n/9\Leftrightarrow 9(n+Q)\ge 10n\Leftrightarrow 9Q\ge n\). ∎

Strict form: \(\alpha>5n/9\Leftrightarrow Q>n/9\).

### Theorem T90 (exact \(9001/17000\) condition) — `ESTABLISHED`

\[
\alpha\ge\frac{9001}{17000}\,n
\quad\Longleftrightarrow\quad
Q\ge\frac{501}{8500}\,n
=\frac{1002}{17000}\,n.
\]

*Proof.* \(\tfrac12=8500/17000\), so
\[
\frac{n+Q}{2}\ge\frac{9001}{17000}n
\Leftrightarrow
\frac{Q}{2n}\ge\frac{501}{17000}
\Leftrightarrow
\frac{Q}{n}\ge\frac{1002}{17000}=\frac{501}{8500}.
\]
∎

### Corollary (uniform positive margin) — `ESTABLISHED`

For \(\varepsilon>0\),
\[
\frac{\alpha}{n}\ge\frac{9001}{17000}+\varepsilon
\quad\Longleftrightarrow\quad
\frac{Q}{n}\ge\frac{501}{8500}+2\varepsilon.
\]
A **uniform** improvement past \(9001/17000\) is exactly a uniform density lower bound \(Q/n\ge 501/8500+2\varepsilon\).

**Exact companion identities (certificate):**
\[
\frac{9001}{17000}-\frac{9}{17}=\frac{1}{17000},
\qquad
\frac{9}{17}-\frac12=\frac{1}{34},
\qquad
\frac{9001}{17000}-\frac12=\frac{501}{17000}.
\]

| Claim | Status |
|---|---|
| \(5/9\) ⇔ \(Q\ge n/9\) | **`ESTABLISHED`** |
| \(\ge 9001/17000\) ⇔ \(Q/n\ge 501/8500\) | **`ESTABLISHED`** |
| Uniform margin \(\varepsilon\) ⇔ \(Q/n\ge 501/8500+2\varepsilon\) | **`ESTABLISHED`** |

---

## 5) What this does *not* do

1. **Does not prove** \(Q\ge n/9\) (or \(Q/n\ge 501/8500+\delta\)) for every relevant host. The reformulation is exact bookkeeping; the inequality on \(Q\) is the remaining analytic content of \(5/9\) / beating \(9001/17000\) in the \(\Delta\le 4\) band.
2. **Does not claim** the Erdős #757 conjecture (or \(\alpha\ge\lceil 5n/9\rceil\), or any new unconditional constant) from the grouping equivalence alone — **`NOT CLAIMED`**.
3. Does not finish OL-46/47 / full \(\delta\ge 2\).
4. Does not assert that every ordinary clique of \(G\) is a star (false; Pasch).
5. Outside \(\Delta\le 4\), the size-\(\{1,2,3,4\}\) ledger needs larger part sizes; the equivalence \(k_{\min}=\tau\) remains valid without a degree bound.

---

## 6) Scoreboard

| # | Claim | Status |
|---|---|---|
| A1.1 | \(G=L(H)\) with unique intersection labels (linearity) | **`ESTABLISHED`** |
| A1.2 | Common-vertex cliques = substars; stars are cliques | **`ESTABLISHED`** |
| A1.3 | Ordinary clique may fail common-vertex (Pasch \(K_3\)) | **`ESTABLISHED`** |
| A2.1 | Min common-vertex grouping size \(=\tau=n-\alpha\) | **`ESTABLISHED`** |
| A2.2 | \(\Delta\le 4\): \(m=3t+4u+2b+d\), \(\alpha\ge(n+Q)/2\) | **`ESTABLISHED`** |
| A2.3 | Optimal grouping ⇒ \(\alpha=(n+Q)/2\) exact | **`ESTABLISHED`** |
| A2.4 | \(5/9\) ⇔ \(Q\ge n/9\) | **`ESTABLISHED`** |
| A2.5 | Beat \(9001/17000\) ⇔ \(Q/n\ge 501/8500\); margin \(+2\varepsilon\) | **`ESTABLISHED`** |
| A2.6 | Conjecture / new constant from reformulation alone | **`NOT CLAIMED`** |
| — | OL-46/47 | **`INCOMPLETE`** (preserved) |

**Bottom line.** Common-vertex groupings are an exact dual language for transversals: fewest clumps \(=\tau\). In the \(\Delta\le 4\) band the clump-size ledger gives an exact formula for \(\alpha\) at optimum, and converts constant-hunting into lower bounds on \(Q=p+t+2u-d\). No universal density for \(Q\) is proved here.

---

## 7) File outputs

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-grouping-equivalence-audit.md` | this audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase14-ass1-ass2-grouping.json` | finite + exact-Fraction certificate |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase14_ass1_ass2_grouping.py` | verifier |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase14-session-report.md` | user-facing Ass1–2 append |
