---
cursor:
  subagentId: "bc-fa6f59e3-98ae-59dd-89f3-a4c2e067001d"
---

# Phase XV Ass1–3 — Private-edge exchange EX1/EX2 and sharp \(k=4\)

**Auditor:** worker `bc-fa6f59e3-98ae-59dd-89f3-a4c2e067001d`  
**Task:** OL-77 (Ass1–3)  
**Date:** 2026-12-02 (America/Chicago)

**Priors (store only; no OPL):**
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase14-session-report.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase15-session-report.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-grouping-equivalence-audit.md` (Ass1–2)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-critical-singleton-audit.md` (Ass5)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-geometric-representation.md` (vector 2-sums)

**Certificate / verifier:**
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase15-ass1-ass3-private-edge-exchange.json`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase15_ass1_ass3_private_edge_exchange.py`

**Independence:** no Open Problems Lab / `Erdos-757-Research` checkout. Exact `Fraction` / integer arithmetic only.

**Preserved:** OL-46/47 remain **`INCOMPLETE`**.

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED` · `NOT CLAIMED`

---

## Headline scoreboard

| # | Claim | Status |
|---|---|---|
| EX1.1 | Unique-private owners \(c,d\) sharing outsider \(x\) force a \(cd\)-edge | **`ESTABLISHED`** |
| EX1.2 | Same without unique-private hypothesis | **`REFUTED`** (seed \(O\)) |
| EX1.3 | Private edges \(\neq\) arbitrary grouping assignment | **`ESTABLISHED`** |
| EX1.4 | Many singleton-private verts sharing \(x\) ⇒ pairwise \(cd\)-edges | **`ESTABLISHED`** |
| EX2.1 | Outside-midpoint graph \(J\) has girth \(\ge 5\) | **`ESTABLISHED`** |
| EX2.2 | \(k_x\le 4\) (at most four singleton-private owners share one outsider) | **`ESTABLISHED`** |
| EX2.3 | \(k>5\) reduces to a 5-subset; \(\lvert U\rvert=6\) counting kills \(k\ge 6\) | **`ESTABLISHED`** |
| EX2.4 | Sharpness at \(k=4\) for WS and for \((4,5)\) | **`ESTABLISHED`** |
| EX2.5 | Sharp host compatible with min CE | **`REFUTED`** (\(\alpha=11>8\)) |
| A3.1 | 15-point host: \(n=15,m=10\), WS, linear, MidInj, \(\tau=4,\alpha=11\) | **`ESTABLISHED`** |
| A3.2 | Same host is \((4,5)\) | **`ESTABLISHED`** |
| A3.3 | \(J\) on the sharp host is a 4-vertex tree (not \(C_5\)) | **`ESTABLISHED`** |
| A3.4 | Symbolic 5D kernel coeffs + exact projection certificate | **`ESTABLISHED`** |
| — | OL-46/47 | **`INCOMPLETE`** (preserved) |

**Bottom line.** With the unique-private hypothesis, shared outsiders force pair-edges; the outside-midpoint graph \(J\) is \(C_3\)/\(C_4\)-free; counting plus a \(C_5\) collision kill \(k_x\ge 5\). Sharpness at \(k=4\) is realized by an explicit 15-point \((4,5)\) set with \(\tau=4\), but that host is far from a minimal counterexample.

---

## 0) Layman’s summary

In a smallest Sidon transversal, every chosen number owns at least one private AP-bolt that no other transversal number touches. If two owners each have exactly one such private bolt, and both bolts run through the same outsider, you cannot swap those two owners for the outsider — so another bolt that hits both owners is forced. Doing this for every pair among many owners sharing one outsider builds a dense web of forced bolts. Tracking which of those bolts have their midpoint outside the owner set gives a graph \(J\) with no triangles or 4-cycles. Too many owners then overcounts: six is impossible, five collapses to a forbidden \(C_5\). Four owners is possible — a concrete 15-point example achieves it — but that example has Sidon capacity \(11/15\), nowhere near a counterexample to \(5/9\).

---

## 1) Setup and the private / grouping distinction

Let \(H=(V,E)\) be a \(3\)-uniform **linear** hypergraph admitting an injective midpoint map \(\mu\) (in particular: AP-hypergraph of a weak Sidon / \((4,5)\)-set). Write \(n=\lvert V\rvert\), \(m=\lvert E\rvert\), \(\tau=\tau(H)\), \(\alpha=n-\tau\).

Fix an **essential** minimum transversal \(T\subseteq V\), \(\lvert T\rvert=\tau\). For \(v\in T\) define the **private edges**
\[
\mathrm{Priv}_T(v)\;:=\;\{e\in E:e\cap T=\{v\}\}.
\]
Essentiality ⇒ \(\mathrm{Priv}_T(v)\neq\emptyset\) for every \(v\in T\).

Call \(v\) **singleton-private** (w.r.t. \(T\)) if \(\lvert\mathrm{Priv}_T(v)\rvert=1\).

**Private vs grouping assignment.** An edge meeting \(T\) in two or more vertices is **not** private: under the Ass2 grouping built from \(T\), it may be assigned to any of those hits. Only private edges are forced to a unique owner. Certificate on seed \(O\): multi-hit edges are freely reassigned across enumerated essential transversals, while private edges are immobile.

| Claim | Status |
|---|---|
| Private edges forced by \(e\cap T=\{v\}\); multi-hit edges have assignment freedom | **`ESTABLISHED`** |

---

## 2) Ass1 — Private-edge exchange EX1

### Theorem EX1 — `ESTABLISHED`

Let \(c,d\in T\) be distinct singleton-private vertices, and suppose there is an outsider \(x\notin T\) lying on both unique private edges \(e_c\in\mathrm{Priv}_T(c)\) and \(e_d\in\mathrm{Priv}_T(d)\). Then there exists an edge \(f\) with \(\{c,d\}\subseteq f\).

*Proof.* Set \(T':=(T\setminus\{c,d\})\cup\{x\}\). Then \(\lvert T'\rvert=\tau-1\), so \(T'\) is not a transversal. Let \(f\) be an edge missed by \(T'\). Then \(f\cap T\subseteq\{c,d\}\) and \(x\notin f\). Since \(T\) hits \(f\), the intersection \(f\cap\{c,d\}\) is nonempty.

- If \(f\cap T=\{c\}\), then \(f\in\mathrm{Priv}_T(c)=\{e_c\}\), so \(x\in f\), contradiction.
- Likewise \(f\cap T\neq\{d\}\).
- Therefore \(f\cap T=\{c,d\}\), and by \(3\)-uniformity \(f=\{c,d,y\}\) for some \(y\notin T\cup\{x\}\). ∎

**Generalization.** If \(U\subseteq T\) is a set of singleton-private vertices all sharing the same outsider \(x\) on their unique private edges, then every pair in \(U\) spans a forced edge. (Apply EX1 pairwise; the unique-private hypothesis is inherited.)

### Naive EX1 without unique-private — `REFUTED`

Dropping \(\lvert\mathrm{Priv}_T(v)\rvert=1\), the missed edge after the exchange may be a **second** private edge of \(c\) (or \(d\)) that avoids \(x\), with no \(cd\)-edge present.

**Witness (seed \(O\)).** Transversal \(T=\{49,75,83,117\}\), owners \(75,83\), outsider \(x=121\):  
\(\mathrm{Priv}(75)=\{(75,98,121)\}\), \(\mathrm{Priv}(83)=\{(83,101,119),(83,121,159)\}\) (not unique), and no edge contains both \(75\) and \(83\). Certificate records \(59\) such naive failures across essential transversals of \(O\), and \(0\) failures of the unique-private form.

| Claim | Status |
|---|---|
| EX1 with unique-private | **`ESTABLISHED`** |
| EX1 without unique-private | **`REFUTED`** |

---

## 3) Ass2 — Outside-midpoint graph and \(k_x\le 4\)

Let \(U\subseteq T\) be singleton-private with common outsider \(x\), and write \(k=\lvert U\rvert=k_x\). By EX1 every pair \(\{c,d\}\subseteq U\) determines a unique edge \(f_{cd}=\{c,d,z_{cd}\}\) (linearity).

### Definition (outside-midpoint graph \(J\))

\(V(J)=U\), and \(\{c,d\}\in E(J)\) iff \(\mu(f_{cd})=z_{cd}\) (the midpoint is the third vertex, outside \(U\cup\{x\}\)). Equivalently: non-edges of \(J\) are exactly those pair-edges whose midpoint lies in \(U\).

### Lemma (girth \(\ge 5\)) — `ESTABLISHED`

**No \(C_4\).** If \(c{-}d{-}e{-}f{-}c\) is a \(4\)-cycle in \(J\), then
\[
z_{cd}+z_{ef}=\frac{c+d+e+f}{2}=z_{ce}+z_{df},
\]
with \(\{z_{cd},z_{ef}\}\neq\{z_{ce},z_{df}\}\) as pairs — a weak-Sidon collision.

**No \(C_3\).** Every MidInj orientation of the triangle design (three private edges through \(x\), three outside-midpoint pair-edges) has a forced vector \(2\)-sum collision in the midpoint kernel (certificate: all \(18\) admissible private-midpoint patterns collide; typical witnesses \(C_0+Z_{12}=Z_{01}+Z_{02}\) or \(X+Z_{ij}=A_i+A_j\)).

Hence girth\((J)\ge 5\).

### Midpoint budget

By MidInj each vertex is midpoint of at most one edge. Pair-edges with midpoint in \(U\) therefore consume distinct elements of \(U\), so their number \(F\) satisfies \(F\le k\). Consequently
\[
\lvert E(J)\rvert=\binom{k}{2}-F\ge\binom{k}{2}-k.
\]

### Theorem EX2 (\(k_x\le 4\)) — `ESTABLISHED`

**Case \(k\ge 6\).** Then \(\lvert E(J)\rvert\ge\binom{k}{2}-k\ge 9\). Already for a \(6\)-subset \(U_0\subseteq U\) one gets \(\lvert E(J[U_0])\rvert\ge 9\). A \(C_3\)-free graph on \(6\) vertices has at most \(9\) edges (Turán \(T(6,2)=K_{3,3}\)), with equality only for \(K_{3,3}\), which contains many \(C_4\)s. Contradiction to girth \(\ge 5\).

**Case \(k=5\).** Then \(\lvert E(J)\rvert\ge 5\). A girth-\(\ge 5\) graph on \(5\) vertices has at most \(5\) edges, so \(J\cong C_5\) and \(F=5\) (every owner is a chord-midpoint; no private edge can use an owner as midpoint). Exhaustion of MidInj orientations of the \(C_5\)+chord design: all \(12\) admissible configurations have a vector WS collision (certificate `ok=0`).

**Reduction \(k>5\to 5\).** Any \(5\)-subset of a larger \(U\) remains singleton-private sharing \(x\), so the \(k=5\) obstruction applies; alternatively any \(6\)-subset hits the counting obstruction.

| Claim | Status |
|---|---|
| Girth\((J)\ge 5\) | **`ESTABLISHED`** |
| \(k_x\le 4\) | **`ESTABLISHED`** |

---

## 4) Ass3 — Sharp \(k=4\) construction

### Host

\[
\begin{aligned}
A_{15}=\{&0,206,330,350,362,390,412,465,470,494,518,529,570,646,1086\}.
\end{aligned}
\]

| Property | Value | Status |
|---|---|---|
| \(n\) | \(15\) | **`ESTABLISHED`** |
| \(m\) | \(10\) | **`ESTABLISHED`** |
| weak Sidon | yes (\(105\) distinct pair-sums) | **`ESTABLISHED`** |
| linear | yes | **`ESTABLISHED`** |
| MidInj | yes (\(10\) distinct numeric mids) | **`ESTABLISHED`** |
| \((4,5)\) | yes (all \(\binom{15}{4}\) quads) | **`ESTABLISHED`** |
| \(\tau\) | \(4\) | **`ESTABLISHED`** |
| \(\alpha\) | \(11\) | **`ESTABLISHED`** |
| \(p=n-m\) | \(5\) | **`ESTABLISHED`** |
| \(Q=p+m-2\tau\) | \(7=(n+Q)/2\) matches \(\alpha\) | **`ESTABLISHED`** |

**Transversal / private structure.** \(T=\{206,494,518,646\}\), outsider \(x=412\). Each \(v\in T\) has a unique private edge through \(x\); every pair in \(T\) spans exactly one edge. Thus \(k_x=4\).

**Outside-midpoint graph.** \(J\) has edges \(\{C0C2,C0C3,C1C3\}\) (labels as in the certificate) — a **path on four vertices** (a tree). In particular \(J\not\cong C_5\) (that classification is the \(k=5\) obstruction, not the sharp host). All \(24\) vector-WS MidInj orientations of the abstract \(k=4\) design likewise realize \(J\) as a \(4\)-vertex tree (\(\lvert E(J)\rvert=3\)).

### Symbolic 5D certificate

Midpoint orientation: private mids \((C,A,A,X)\); pair mids \((C_j,Z,Z,C_j,Z,C_j)\) on pairs \(01,02,03,12,13,23\). The \(10\times 15\) midpoint matrix has rank \(10\) and kernel dimension \(5\). Kernel weight vectors (exact `Fraction`) are WS-collision-free as \(5\)D vector sums. Projection \(t=(-6,-5,-3,6,1)\) recovers \(A_{15}\) (after clearing denominators / translating / scaling) with **exactly** the ten designed AP-edges.

### Is EX2 sharp? Min CE?

| Question | Verdict |
|---|---|
| Sharp for weak Sidon / MidInj? | **Yes** — \(k_x=4\) attained |
| Sharp for \((4,5)\)? | **Yes** — same host is \((4,5)\) |
| Compatible with min CE? | **No** — \(g(15)=\lceil 75/9\rceil=9\), CE needs \(\alpha\le 8\), here \(\alpha=11\); also \(p=5\) (not the saturated \(p=2\) band) |

---

## 5) What Ass1–3 do *not* do

1. Do not finish OL-46/47 / full \(\delta\ge 2\).
2. Do not prove universal \(Q\ge n/9\).
3. Do not claim that every optimal grouping isolates private edges as size-\(1\) parts (grouping-singleton is Ass5-criticality; singleton-private here is the transversal-private notion).
4. Do not claim the sharp host is a CE or near-CE.

---

## 6) OL-46/47 preservation

| Item | Status |
|---|---|
| Full \(\delta\ge 2\) / multi-pair B | **`INCOMPLETE`** preserved |
| EX1/EX2 + sharp \(k=4\) | **`ESTABLISHED`** (independent of OL-46/47) |

---

## 7) File outputs

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase15-private-edge-exchange-audit.md` | this audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase15-ass1-ass3-private-edge-exchange.json` | finite + symbolic certificate |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase15_ass1_ass3_private_edge_exchange.py` | verifier |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase15-session-report.md` | user-facing Ass1–3 append |
