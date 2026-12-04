---
cursor:
  subagentId: "bc-9d37ad27-253a-557f-8984-aa5a2a76972a"
---

# Phase XIII Ass1–2 — Edge-deletion realizability + realizable edge-critical reduction

**Auditor:** worker `bc-9d37ad27-253a-557f-8984-aa5a2a76972a`  
**Task:** OL-63 (Ass1; Ass2 after Ass1)  
**Date:** 2026-12-02 (America/Chicago)

**Priors (store only; no OPL):**
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/general-arithmetic-realizability.md` (Thms G–H, Lemma F)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-anchor-rank-audit.md` (AR: \(\mathrm{rank}(M)=m\))
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase12-critical-core-audit.md` (C1–C2 cores)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase12-redundant-constraint-audit.md` (critical / jointly removable)

**Certificate:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase13-ass1-ass2.json`  
**Verifier:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase13_ass1_ass2.py`

**Preserved:** OL-46/47 remain **`INCOMPLETE`**. Independence from OPL: **`ESTABLISHED`** for this audit.

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED` · `HYPOTHESIS`

---

## 0) Layman’s summary

Think of each 3-AP as a bolt fixing three points on the number line. If a real \((4,5)\)-set has some bolts you are allowed to unscrew (as a spanning edge-subhypergraph), can you wiggle the coordinates a tiny bit so those bolts truly vanish, the kept bolts stay tight, the left-to-right order of points stays the same, everything stays rational, and no sneaky new bolts or repeated pair-sums appear?

**Yes.** The kept bolts cut out a linear kernel of labelings. Full row-rank of the original bolt matrix (Phase XI AR) means each deleted bolt is a genuine free constraint: the “still bolted” locus is a proper subspace of that kernel. Unintended APs and repeated 2-sums are likewise proper subspaces. Over \(\mathbb Q\), a vector space is never a finite union of proper subspaces, so a good rational labeling exists. Because the original labeling already avoids every bad locus *except* the deleted bolts, a small move off those deleted-bolt hyperplanes stays in the same order cone and keeps weak Sidon / no new APs.

**Payoff (Ass2).** Delete a maximum jointly removable bolt set, then realize the \(\alpha\)-critical core by Ass1. Every \((4,5)\)-set has a same-size rational twin whose AP-hypergraph is edge-critical with the same Sidon capacity \(\alpha\). Universal-constant arguments may therefore assume edge-critical hosts. This does **not** ban degree-1 vertices or finish OL-46/47.

---

## 1) Setup

Let \(A\subset\mathbb R\) be a finite \((4,5)\)-set, \(n=|A|\), with midpoint-oriented AP-hypergraph \((H,\mu)=H(A)\). Write \(M=M(H,\mu)\) for the \(m\times n\) midpoint matrix, \(L=\ker_{\mathbb R}(M)\), \(W=\mathrm{rowspan}_{\mathbb Q}(M)\). By Phase XI AR (realizable \(+\) injective \(\mu\)): \(\mathrm{rank}(M)=m\) and \(\dim L=n-m\).

Let \(H'=(V,E')\) be any **spanning edge-subhypergraph** of \(H\) (same vertex set; \(E'\subseteq E\); \(\mu'=\mu|_{E'}\)). Write \(M'\), \(L'=\ker(M')\), \(W'\), \(m'=|E'|\). Then \(L\subseteq L'\) and \(W'\subseteq W\), and the original realizing vector \(x\in\mathbb R^V\) (coordinates of \(A\)) lies in \(L'\).

A labeling \(y\in L'\) is a **good exact \((4,5)\)-realization of \(H'\)** if it is injective, weak Sidon, induces no AP outside \(E'\), and (equivalently by store Cor. D1) \(\{y_v\}\) is a \((4,5)\)-set with AP-hypergraph \(H'\).

---

## 2) Ass1 — Edge-deletion realizability

### Theorem ED (edge-deletion realizability) — `ESTABLISHED`

Let \((H,\mu)\) be the midpoint-oriented AP-hypergraph of a \((4,5)\)-set \(A\), and let \(H'\) be any spanning edge-subhypergraph. Then:

1. \(H'\) is linear, \(\mu'\) injective, and **AP-closed** relative to \(W'\) (hence Theorem H of the general realizability note applies).
2. There exists a **rational** exact \((4,5)\)-realization of \(H'\) (integer after clearing denominators).
3. (**Nearby / same order.**) There exist such rational realizations **arbitrarily close** to the original coordinate vector \(x\) of \(A\) in \(L'\), and in particular ones that induce the **same total order** on \(V\) as \(x\).

### 2.1 AP-closure and Theorem H hypotheses

**Full rank ⇒ deleted edges are not forced.**  
AR gives \(\mathrm{rank}(M)=m\), so each row \(\varphi_e\) of \(M\) is independent of the others. For \(e\in E\setminus E'\),
\[
\varphi_e\notin W'=\mathrm{rowspan}(M').
\]
Thus \(H'\) does not force any deleted AP.

**No new forced collisions / 2-sums.**  
If \(\varepsilon_u-\varepsilon_v\in W'\) or a distinct-pair 2-sum form \(\sigma\in W'\), then the same form lies in \(W\), contradicting that \(x\) is an injective weak-Sidon realization of \(H\). So Theorems G(1)–(2) hold for \(H'\).

**Linearity / injectivity.** Inherited by edge-subgraphs of a \((4,5)\) AP-hypergraph.

**AP-closed.** If \(\varphi_{a,b,c}\in W'\) for distinct \(a,b,c\), then \(\varphi\in W\), so by exactness of \(H\) one has \(\{a,b,c\}\in E\) with midpoint \(b\). That edge cannot have been deleted (else \(\varphi_e\notin W'\) by the rank argument). Hence \(\{a,b,c\}\in E'\) with \(\mu'=b\). Conversely every edge of \(H'\) contributes its form to \(W'\). So \(H'\) equals its AP-closure.

Therefore Theorem H supplies a generic rational exact \((4,5)\)-realization of \(H'\). This is (1)–(2).

### 2.2 Kernel + finite proper subspaces; nearby same-order

Work in the infinite-dimensional-over-\(\mathbb Q\) sense inside the finite-dimensional space \(L'_{\mathbb Q}=\ker_{\mathbb Q}(M')\) (equivalently \(L'=L'_{\mathbb Q}\otimes\mathbb R\)).

Bad loci inside \(L'\):

| Locus | Defining form | Proper subspace of \(L'\)? |
|---|---|---|
| Deleted edge \(e\) still an AP | \(\varphi_e=0\) | **Yes** — \(\varphi_e\notin W'\) (§2.1) |
| Vertex collision \(u\neq v\) | \(\varepsilon_u-\varepsilon_v=0\) | **Yes** — not in \(W'\) |
| Distinct-pair 2-sum | \(\sigma=0\) | **Yes** — not in \(W'\) |
| Unforced extra AP | \(\varphi_{a,b,c}=0\) with \(\varphi\notin W'\) | **Yes** |

Finitely many such subspaces. Lemma F (store): \(L'_{\mathbb Q}\) is not their union, so a rational good point exists — recovering (2) without citing Theorem H by name.

**Nearby + same order.** Let \(O=\{y\in L': y\) strictly respects the \(x\)-order of \(V\}\). Then \(O\) is relatively open in \(L'\) and contains \(x\).

- For every **non-deleted** bad form \(\psi\) (collision, 2-sum, unforced AP), already \(\psi(x)\neq 0\). Continuity ⇒ a neighborhood of \(x\) in \(L'\) stays off those loci.
- For each **deleted** edge \(e\), \(\varphi_e(x)=0\), but \(\{y\in L':\varphi_e(y)=0\}\) is a proper closed subspace, hence has empty interior in \(L'\). So every neighborhood of \(x\) in \(L'\) contains points with \(\varphi_e(y)\neq 0\) for all deleted \(e\) simultaneously (finite intersection of dense opens).

Intersecting with \(O\) yields a nonempty open set of good nearby labelings. Density of \(L'_{\mathbb Q}\) in \(L'\) supplies rational points in every nonempty open of \(L'\). This is (3). ∎

**Remark (order is not an extra obstruction).** Midpoint betweenness for kept edges is automatic for injective solutions of \(M'y=0\) (store §0.2). Preserving the global \(x\)-order keeps combinatorial midpoints aligned with geometric medians.

### 2.3 Exact example — `ESTABLISHED`

\[
A=\{0,1,2,5,9\}\qquad\longrightarrow\qquad A'=\Bigl\{\tfrac1{10},\,1,\,2,\,5,\,9\Bigr\}.
\]

| Check | \(A\) | \(A'\) |
|---|---|---|
| Sorted order | \(0<1<2<5<9\) | \(\tfrac1{10}<1<2<5<9\) (same vertex order if \(0\mapsto\tfrac1{10}\)) |
| APs | \(\{0,1,2\},\{1,5,9\}\) | \(\{1,5,9\}\) only |
| Weak Sidon | yes (exact sum census) | yes |
| Every 4-set has \(\ge 5\) distances | yes | yes (certificate) |
| \((4,5)\) | **yes** | **yes** |

So deleting the edge \(\{0,1,2\}\) is realized by a rational same-order nearby \((4,5)\)-set. Verifier: `scripts/verify_phase13_ass1_ass2.py`.

### 2.4 Extra spot check: Pasch minus one edge — `ESTABLISHED`

Pasch \(P=\{0,4,7,8,9,14\}\) has four edges; \(\mathrm{rank}=4\). After deleting \(\{0,7,14\}\), \(\mathrm{rank}=3\), \(\dim L'=3\). The rational perturbation with free anchors \((0,7,14)=(\tfrac1{10},7,14)\) extends to
\[
\Bigl\{\tfrac1{10},\,\tfrac{142}{35},\,7,\,\tfrac{561}{70},\,\tfrac{316}{35},\,14\Bigr\},
\]
same order as \(P\), still \((4,5)\), with AP-edges exactly the three kept edges (deleted AP broken). Certificate records the fractions.

---

## 3) Ass2 — Realizable edge-critical reduction

### Theorem CR (critical representative) — `ESTABLISHED` (uses ED)

Let \(A\) be a finite \((4,5)\)-set with AP-hypergraph \(H\), independence number \(\alpha=\alpha(H)\). Let \(H_\star=H-F_\star\) be any \(\alpha\)-critical spanning core (Phase XII: \(F_\star\) jointly removable of size \(q_{\max}\); every edge of \(H_\star\) is critical relative to \(H_\star\) by C2).

By Theorem ED, there is a rational \((4,5)\)-set \(A'\) with \(|A'|=|A|\), AP-hypergraph \(H(A')\cong H_\star\), and (optionally) the same vertex order as \(A\). Then:

1. \(\alpha(H(A'))=\alpha(H_\star)=\alpha(H)\);
2. \(H(A')\) is **edge-critical**: deleting any remaining edge raises \(\alpha\) by \(1\);
3. hence every finite \((4,5)\)-set admits a same-size rational \((4,5)\) **edge-critical twin** with the same hypergraph Sidon number \(\alpha\).

*Proof.* Joint removability ⇒ \(\alpha(H_\star)=\alpha(H)\). Exact realization ⇒ \(H(A')\cong H_\star\). Core criticality C2 ⇒ every edge of \(H_\star\) is critical in \(H_\star\), hence in \(H(A')\). ∎

### Consequences for the constant race — `ESTABLISHED` as methodology

| Consequence | Status |
|---|---|
| WLOG: analyze only edge-critical (equivalently \(\alpha\)-critical-core) realizable hosts when the bound depends on \((n,\alpha,m)\) through \(H_\star\) | **`ESTABLISHED`** |
| Individually removable fringe may be discarded **after** passing to a jointly removable set and re-realizing | **`ESTABLISHED`** |
| \(m(H_\star)=m-q_{\max}\ge\|E_{\mathrm{crit}}\|\) (Phase XII C1); saturated CE still forces \(q_{\max}=0\) | **unchanged** (prior) |
| Redundant-constraint HY credit \(q\) still requires **joint** removability in the abstract hypergraph before re-realization | **unchanged** — Ass1 does not turn individual removability into joint |

### What Ass2 does *not* do

1. Does not change HY / conflict-density numerical floors by itself.
2. Does not forbid deg-1 vertices in critical twins (leaves may be critical edges).
3. Does not finish OL-46/47 / multi-pair Conjecture B / strict \(5/9\).
4. Does not claim the twin preserves the jump parameter \(S\) or a fixed integer support — only \(n\), \(\alpha\), and the core edge set up to order-preserving rational re-labeling.

---

## 4) Audit of the proposed argument (soundness checklist)

| Proposed piece | Verdict |
|---|---|
| Spanning edge-subhypergraph of realizable MidInj \(H\) is again Theorem-H realizable | **`ESTABLISHED`** (§2.1; uses AR full rank for AP-closure) |
| Kernel + finite proper subspaces ⇒ rational good labeling | **`ESTABLISHED`** (Lemma F + §2.2) |
| Same order / near original coords | **`ESTABLISHED`** (§2.2; deleted-AP hyperplanes are the only loci through \(x\)) |
| Example \(A\to A'\) is \((4,5)\) | **`ESTABLISHED`** (exact `Fraction` census) |
| Ass2 critical twin if Ass1 holds | **`ESTABLISHED`** (Theorem CR) |
| Silent gap: without AR full rank, deleted edges could remain forced | **acknowledged** — hypothesis “realizable MidInj” is essential; abstract injective \(\mu\) alone is not enough (AR.6 `REFUTED`) |
| Silent gap: “individual removable ⇒ re-realize critical” skipping joint \(q_{\max}\) | **`REFUTED` as a reading** — must use \(H_\star\), not \(H_{\mathrm{crit}}\) (Phase XII \(O\)) |

**Overall Ass1 proposal:** **sound** under the stated realizable MidInj hypothesis.  
**Overall Ass2 proposal:** **sound** as the core-representative corollary.

---

## 5) OL-46/47 preservation

Nothing here forces \(\delta\ge 2\) or repairs multi-pair Conjecture B. An edge-critical twin may still carry deg-1 vertices. OL-46/47 stay **`INCOMPLETE`**.

---

## 6) Verdict table

| ID | Statement | Status |
|---|---|---|
| ED.1 | Spanning edge-subgraph of realizable MidInj \((4,5)\) \(H\) is AP-closed + Theorem-H realizable over \(\mathbb Q\) | **`ESTABLISHED`** |
| ED.2 | Nearby same-order rational exact \((4,5)\) realization in \(L'\) | **`ESTABLISHED`** |
| ED.3 | Example \(\{0,1,2,5,9\}\to\{\tfrac1{10},1,2,5,9\}\) is \((4,5)\) with only \(\{1,5,9\}\) | **`ESTABLISHED`** |
| ED.4 | Pasch\(-\,1\) nearby rational same-order \((4,5)\) spot check | **`ESTABLISHED`** |
| CR.1 | Every finite \((4,5)\)-set has a same-size rational edge-critical \((4,5)\) twin (\(H_\star\)-realization) | **`ESTABLISHED`** |
| CR.2 | Universal-constant race may assume edge-critical realizable hosts | **`ESTABLISHED`** (methodology) |
| X.1 | OL-46/47 / full \(\delta\ge 2\) / strict \(5/9\) | **`PRESERVED`** (`INCOMPLETE`) |
| X.2 | Independence from OPL | **`ESTABLISHED`** |

---

## 7) File outputs

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-edge-deletion-realizability-audit.md` | this audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase13-ass1-ass2.json` | exact example + Pasch cert |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase13_ass1_ass2.py` | verifier |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase13-session-report.md` | user-facing append |
