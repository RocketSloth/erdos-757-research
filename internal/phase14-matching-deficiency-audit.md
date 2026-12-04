---
cursor:
  subagentId: "bc-d06a5e8d-00b4-5ac8-b0f5-7435ae5ffed0"
---

# Phase XIV Ass3 — Anchor-controlled matching deficiency of \(G=L(H)\)

**Auditor:** worker `bc-d06a5e8d-00b4-5ac8-b0f5-7435ae5ffed0`  
**Task:** OL-72 (Ass3)  
**Date:** 2026-12-02 (America/Chicago)

**Independence:** no Open Problems Lab / `Erdos-757-Research` checkout. Exact integer arithmetic only.

**Priors (store only):**
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase14-session-report.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase13-session-report.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-anchor-rank-audit.md` (MidInj, \(p=n-m\), realizability)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/general-arithmetic-realizability.md`

**Certificate / verifier:**
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase14-ass3-matching-deficiency.json`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase14_ass3_matching_deficiency.py`

**Preserved:** OL-46/47 — full deg-1 ban / multi-pair gaps remain **`INCOMPLETE`**.

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED`

---

## Headline scoreboard

| # | Claim | Status |
|---|---|---|
| MD.1 | Edge-containing components of \(H-U\): \(n_i-m_i\ge 2\) (realizable MidInj) | **`ESTABLISHED`** |
| MD.2 | Components of \(G-U=L(H-U)\) ↔ edge-containing components of \(H-U\); isolates absent from \(G\) | **`ESTABLISHED`** |
| MD.3 | \(2c(G-U)\le p+\lvert U\rvert\) | **`ESTABLISHED`** |
| MD.4 | \(\mathrm{odd}(G-U)-\lvert U\rvert\le\lfloor p/2\rfloor\) | **`ESTABLISHED`** |
| MD.5 | Tutte–Berge ⇒ \(\mathrm{def}(G)=m-2\nu(G)\le\lfloor p/2\rfloor\) | **`ESTABLISHED`** |
| MD.6 | \(p=2\): perfect matching in \(G\) if \(m\) even; deficiency \(1\) if odd | **`ESTABLISHED`** |
| MD.7 | \(p=2\): deleting one conflict cannot split into two nonempty \(G\)-components | **`ESTABLISHED`** |
| MD.8 | Isolated original vertices: not in \(G\); only help the budget | **`ESTABLISHED`** |
| MD.9 | Bare injective \(\mu\) (no realization) ⇒ same bound | **`REFUTED`** (Fano MidInj) |
| MD.10 | Finishes OL-46/47 / full \(\delta\ge 2\) / strict \(5/9\) | **not claimed** |
| MD.11 | Deep literature novelty beyond Tutte–Berge + MidInj packaging | **`INCOMPLETE`** / not asserted |

**Bottom line.** The candidate is **true** for realizable MidInj AP-hypergraphs (in particular every finite weak-Sidon / \((4,5)\) AP-hypergraph): a maximum matching of the conflict graph \(G=L(H)\) leaves at most \(\lfloor p/2\rfloor\) vertices of \(G\) unmatched. Every listed proof step survives adversarial audit; realizability (or hereditary weak Sidon) is essential. No counterexample among named seeds or \(156\) random \((4,5)\) samples. Does **not** touch OL-46/47.

---

## 0) Layman’s summary

Each AP-bolt is a vertex of a “who-touches-whom” graph \(G\). Pair up as many touching bolts as you can. The claim: the number of leftover unpaired bolts is at most half the number of free hinges (anchors), rounded down. Proof idea: Tutte–Berge says the leftover count is controlled by how many odd clumps you create by deleting some bolts; MidInj forces every remaining clump of bolts to keep at least two hinges, so you cannot manufacture more odd clumps than the hinge budget allows.

**Not** the same as packing pairwise *disjoint* bolts (that is an independent set in \(G\)). Here the matching is inside \(G\) itself.

---

## 1) Setup

Let \(A\subset\mathbb R\) be finite and weak Sidon (equivalently: its AP-hypergraph admits an injective midpoint map \(\mu\)). Write \(H=H(A)=(V,E)\), \(n=\lvert V\rvert\), \(m=\lvert E\rvert\), \(p:=n-m\) (Phase XI anchors). Let
\[
G=L(H)
\]
be the **conflict intersection graph**: \(V(G)=E\), with \(e\sim f\) iff \(e\cap f\neq\emptyset\).

Let \(\nu(G)\) be the matching number of \(G\) and
\[
\mathrm{def}(G)\,:=\,m-2\nu(G)
\]
the number of unmatched vertices after a maximum matching. Tutte–Berge:
\[
\mathrm{def}(G)=\max_{U\subseteq V(G)}\bigl(\mathrm{odd}(G-U)-\lvert U\rvert\bigr).
\]

**Theorem MD.** For every such realizable MidInj AP-hypergraph,
\[
\boxed{\mathrm{def}(G)\le\Bigl\lfloor\frac{p}{2}\Bigr\rfloor.}
\]

*(The same statement holds for every \((4,5)\)-set, since those are weak Sidon.)*

---

## 2) Proof audit (step by step)

### 2.1 Deleting \(U\subseteq V(G)\) — components of \(H-U\)

Identify \(U\) with a set of hyperedges. Then \(G-U=L(H-U)\).

Edge-containing connected components of the 3-uniform hypergraph \(H-U\) are in bijection with the connected components of \(G-U\): two remaining edges lie in the same \(G\)-component iff one can walk between them along a sequence of pairwise intersecting remaining edges, which is exactly hypergraph connectivity among edges. Isolated vertices of \(H-U\) do **not** appear in \(G\) at all. **`ESTABLISHED`** (MD.2, MD.8).

### 2.2 MidInj / midpoint cap \(n_i-m_i\ge 2\)

Let \(C_i\) be an edge-containing component of \(H-U\), with \(n_i\) vertices and \(m_i\) edges.

**Geometric argument (realizable).** Restrict the injective realization \(x:V\to\mathbb R\) to \(C_i\). Among vertices of \(C_i\), let \(u\) minimize and \(w\) maximize \(x\). Neither can be a midpoint of a remaining edge inside \(C_i\) (betweenness: a midpoint lies strictly between its endpoints, which would still lie in \(C_i\)). Since \(C_i\) has an edge, \(n_i\ge 3\), so \(u\neq w\). The \(m_i\) midpoints are distinct (inherited MidInj) and avoid \(\{u,w\}\), hence \(n_i-m_i\ge 2\).

**Hereditary alternative.** The vertex set \(V_i\) of \(C_i\) is weak Sidon, so Ma–Tang’s midpoint cap gives \(m(H(V_i))\le n_i-2\). Remaining edges inside \(C_i\) are a subset of \(H(V_i)\), so \(m_i\le n_i-2\).

**Verdict:** **`ESTABLISHED`** (MD.1) under realizable MidInj / weak Sidon.  

**Adversarial:** bare injective \(\mu\) without realization is **not** enough — **`REFUTED`** (MD.9). The Fano plane admits an injective midpoint assignment with \(n=m=7\) (\(p=0\)), a single component with \(n-m=0<2\), and \(\mathrm{def}(L(H))=1>\lfloor 0/2\rfloor\). Certificate records this explicitly. Same phenomenon as Phase XI AR.6.

### 2.3 Budget \(2c(G-U)\le p+\lvert U\rvert\)

Write \(m'=m-\lvert U\rvert\). Partition \(V\) into edge-containing components plus isolates:
\[
\sum_i(n_i-m_i)=n-m'=p+\lvert U\rvert.
\]
By MD.1 each edge-containing summand is \(\ge 2\), and each isolate contributes \(1\), so
\[
p+\lvert U\rvert\ge 2c(G-U)+n_{\mathrm{iso}}\ge 2c(G-U).
\]
**`ESTABLISHED`** (MD.3). Isolates only tighten the inequality (MD.8).

### 2.4 Odd-component bound

\[
\mathrm{odd}(G-U)\le c(G-U)\le\Bigl\lfloor\frac{p+\lvert U\rvert}{2}\Bigr\rfloor,
\]
hence
\begin{align*}
\mathrm{odd}(G-U)-\lvert U\rvert
&\le\Bigl\lfloor\frac{p+\lvert U\rvert}{2}\Bigr\rfloor-\lvert U\rvert
=\Bigl\lfloor\frac{p-\lvert U\rvert}{2}\Bigr\rfloor
\le\Bigl\lfloor\frac{p}{2}\Bigr\rfloor.
\end{align*}
*(Writeup fill-in: the candidate’s leap “\(2c\le p+\lvert U\rvert\) ⇒ odd−|U|≤⌊p/2⌋” needs this one-line odd≤c + floor identity; no mathematical gap.)*  
**`ESTABLISHED`** (MD.4).

### 2.5 Tutte–Berge ⇒ deficiency bound

\[
\mathrm{def}(G)=\max_U\bigl(\mathrm{odd}(G-U)-\lvert U\rvert\bigr)\le\Bigl\lfloor\frac{p}{2}\Bigr\rfloor.
\]
**`ESTABLISHED`** (MD.5). No counterexample found on named seeds (\(A_{\mathrm{base}}\), \(O\), Pasch, \(\{0,2,3,6,10\}\)) or \(156\) random \((4,5)\) samples with edges (\(n\le 11\)); every \(U\)-ledger check passed.

---

## 3) Consequences for \(p=2\)

Here \(\lfloor p/2\rfloor=1\), so \(\mathrm{def}(G)\le 1\).

- \(\mathrm{def}(G)\equiv m\pmod 2\), hence:  
  — \(m\) even ⇒ \(\mathrm{def}=0\) (perfect matching in \(G\));  
  — \(m\) odd ⇒ \(\mathrm{def}=1\). **`ESTABLISHED`** (MD.6).  
  Spot checks: \(A_{\mathrm{base}}\) (\(m=12\)) \(\nu=6\); Pasch (\(m=4\)) \(\nu=2\); \(O\) (\(m=9\)) \(\nu=4\), deficiency \(1\).

- Delete one conflict: \(\lvert U\rvert=1\) ⇒ \(2c\le p+1=3\) ⇒ \(c\le 1\). So \(G-U\) has at most one component — deleting one conflict cannot split into two nonempty components. **`ESTABLISHED`** (MD.7).

- Bonus (same budget, \(U=\emptyset\)): \(2c+n_{\mathrm{iso}}\le 2\). If \(m\ge 1\) then \(c=1\) and \(n_{\mathrm{iso}}=0\): a MidInj host with \(p=2\) and at least one edge is connected with no isolated vertices.

---

## 4) Sharpness and scope

- Sharp at \(p=2\), \(m\) odd: seed \(O\) attains deficiency \(1=\lfloor p/2\rfloor\).
- Abstractly, a matching of \(k\) disjoint edges has \(G=\overline{K}_k\), deficiency \(k\), and \(p=n-m=2k\) when \(n=3k\), so \(\lfloor p/2\rfloor=k\) — equality in the pure disjoint model. Realizing that as a weak Sidon AP-hypergraph with no extra edges is a separate arithmetic question; not needed for the upper bound.
- Bound controls matchings **in** \(G\), not the hypergraph matching number \(\nu(H)=\alpha(G)\).

---

## 5) Literature novelty note

| Piece | Stance |
|---|---|
| Tutte–Berge formula | Classical matching theory |
| MidInj / \(m\le n-2\) / anchors \(p=n-m\) | Ma–Tang + Phase XI AR (store) |
| Packaging: Tutte–Berge on \(L(H)\) with per-component hinge budget \(n_i-m_i\ge 2\) | Project-specific organization |

Do **not** claim deep novelty or first discovery in the matching literature. Mark MD.11 **`INCOMPLETE`** / not asserted. No citations invented.

---

## 6) What Ass3 does *not* do

- Does not bound \(\alpha(H)\) or \(\tau(H)\) by itself (cf. Ass2 grouping).
- Does not ban deg-1 vertices; OL-46/47 remain **`INCOMPLETE`**.
- Does not improve \(9001/17000\) or force strict \(9\alpha>5n\).
- Does not apply to abstract MidInj without realizability (Fano).

---

## 7) OL-46/47 preservation

| Item | Status |
|---|---|
| Full \(\delta\ge 2\) / multi-pair B (\(t\ge 2\)) | **`INCOMPLETE`** preserved |
| Matching deficiency theorem MD | **`ESTABLISHED`** (independent; no OL-46 input) |

---

## 8) File outputs

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-matching-deficiency-audit.md` | this audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase14-ass3-matching-deficiency.json` | named seeds + Fano + sample cert |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase14_ass3_matching_deficiency.py` | verifier |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase14-session-report.md` | user-facing Ass3 append |
