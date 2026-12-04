---
cursor:
  subagentId: "bc-9b2dfb65-4d34-5a05-8e03-2e5dc170821c"
---

# Phase XI Ass2–Ass3 — Anchor-point rank theorem + density combination

**Auditor:** worker `bc-9b2dfb65-4d34-5a05-8e03-2e5dc170821c`  
**Task:** OL-53 (Ass2; Ass3 started after Ass1 cert)  
**Date:** 2026-12-02 (America/Chicago)

**Independence:** no Open Problems Lab / `Erdos-757-Research` checkout used. Exact rational / integer arithmetic only. OPL scaffold paths named in the Phase XI report were **not** present on this VM and were not consulted.

**Priors (store only):**
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase11-session-report.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-conflict-density-audit.md` (Ass1 cert)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/general-arithmetic-realizability.md` (matrix \(M\) setup)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/conflict_density_table.json`

**Preserved:** OL-46/47 — full deg-1 ban and multi-pair Conjecture B for \(t\ge 2\) remain **`INCOMPLETE`**.

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED`

---

## Headline scoreboard

| # | Claim | Status |
|---|---|---|
| AR.1 | For realizable midpoint-oriented systems with injective \(\mu\): \(\mathrm{rank}(M)=m\), \(\dim\ker M=n-m\) | **`ESTABLISHED`** |
| AR.2 | Non-anchors (=anchors \(A=V\setminus\mathrm{im}\,\mu\)) uniquely determine every \(w\in\ker M\); restriction \(\ker M\to\mathbb R^{A}\) is an isomorphism | **`ESTABLISHED`** |
| AR.3 | Max-\(\lvert w\rvert\) + strictly-larger-coordinate endpoint walk (geometric) | **`ESTABLISHED`** as a correct proof |
| AR.4 | Abstract generalization: injective \(\mu\) + directed path from every midpoint to an anchor ⇒ same rank / unique reconstruction | **`ESTABLISHED`** |
| AR.5 | Realizability ⇒ the abstract path-to-anchor hypothesis | **`ESTABLISHED`** |
| AR.6 | Injective \(\mu\) alone (no path / no realization) ⇒ \(\mathrm{rank}=m\) | **`REFUTED`** (simple counterexamples exist; all fail path-to-anchor) |
| AR.7 | Packaging as “anchor-point rank theorem” for Erdős #757 is original as organization; underlying max-principle / Dirichlet uniqueness is classical | **literature note** (do not claim deep novelty) |
| C.1 | Ass1 + AR ⇒ \(2\le p\le\lfloor(4n+17S)/27\rfloor\) for \((4,5)\) AP-hypergraphs | **`ESTABLISHED`** |
| C.2 | Hereditary-tight \(n=9k\), \(S=0\): \(2\le p\le\lfloor 4k/3\rfloor\) | **`ESTABLISHED`** |
| C.3 | Size consequences at \(20,22,29,18,27\) as listed below | **`ESTABLISHED`** |
| C.4 | Combination finishes OL-46/47 / full \(\delta\ge 2\) / strict \(5/9\) | **not claimed**; **`INCOMPLETE`** preserved |

**Bottom line.** The midpoint equation matrix of a realizable injective orientation has full row rank \(m\), so there are exactly \(p=n-m\) free anchor coordinates and every non-anchor is the unique harmonic extension of the anchors. The geometric max-\(\lvert w\rvert\) argument is sound; the combinatorial path-to-anchor axiom is the right abstraction and is forced by realizability. Combined with Ass1’s density floor, anchor count is pinned in a narrow integer band — at \(n=20\) and \(n=22\) a size-min CE would need **exactly two** anchors (midpoint-saturated).

---

## 0) Layman’s summary

Each 3-AP is a bolt that forces the middle point to sit halfway between its two ends. Non-middles are free hinges (anchors). The claim is that if the bolts come from a real number set, then:

1. the \(m\) bolt-equations are independent (no hidden redundancy),
2. once you fix the hinges, every bolted point is forced,
3. so the whole configuration has exactly \(n-m\) degrees of freedom.

Proof idea: if two labelings agree on the hinges and both obey every halfway law, their difference \(w\) is zero on hinges and halfway-harmonic everywhere. Take a site where \(\lvert w\rvert\) is largest; if it were a middle, both endpoints would share that same \(\lvert w\rvert\), and the geometrically farther endpoint would contradict maximality of position among maximizers — so the maximum must sit on a hinge, hence \(w\equiv 0\). Same uniqueness is what discrete harmonic functions do on graphs (Dirichlet problem).

Density (Ass1) then caps how many bolts you must have, which caps how few hinges you may have. At sizes \(20\) and \(22\) a counterexample would be forced down to exactly two hinges.

---

## 1) Setup

Let \((H,\mu)\) be a midpoint-oriented 3-uniform system on \(V\), \(\lvert V\rvert=n\), \(\lvert E\rvert=m\): \(\mu:E\to V\) with \(\mu(e)\in e\). The **equation matrix** \(M=M(H,\mu)\) is the \(m\times n\) integer matrix with one row per edge \(e=\{a,\mu(e),c\}\),
\[
M_{e,a}=1,\qquad M_{e,c}=1,\qquad M_{e,\mu(e)}=-2,
\]
and \(0\) elsewhere. Partial arithmetic realizations are the injective vectors in \(\ker_{\mathbb R}(M)\).

**Anchors.** \(A:=V\setminus\mathrm{im}(\mu)\). If \(\mu\) is injective then \(\lvert\mathrm{im}\,\mu\rvert=m\) and \(p:=\lvert A\rvert=n-m\).

For weak Sidon / \((4,5)\)-sets: \(\mu\) is injective and \(m\le n-2\), hence \(p\ge 2\) (Ma–Tang Lemmas 2.4–2.5 in Ass1’s numbering). Extremal elements of a realizing set are always anchors.

**Digraph \(D(H,\mu)\).** Vertices \(V\); for each edge \(\{a,\mu(e),c\}\) put arcs \(\mu(e)\to a\) and \(\mu(e)\to c\). Say \((H,\mu)\) has **paths to anchors** if every midpoint admits a directed \(D\)-path into \(A\).

---

## 2) Anchor-rank theorem (realizable case) — `ESTABLISHED`

**Theorem AR.** Let \((H,\mu)\) admit an injective partial realization \(x\in\ker(M)\) (in particular \(\mu\) may be taken injective on the support of a weak-Sidon / \((4,5)\) realization). Then:

1. \(\mathrm{rank}(M)=m\) and \(\dim\ker(M)=n-m\);
2. the restriction \(\rho:\ker(M)\to\mathbb R^{A}\), \(w\mapsto w|_{A}\) is a linear isomorphism;
3. every assignment of values on \(A\) extends uniquely to an element of \(\ker(M)\).

### 2.1 Proof of injectivity of \(\rho\) (max-\(\lvert w\rvert\) + extreme endpoint)

Let \(w\in\ker(M)\) with \(w|_{A}=0\). Need \(w\equiv 0\).

If \(w\not\equiv 0\), set \(S:=\{v\in V:\lvert w_v\rvert=\max_u\lvert w_u\rvert\}\) and pick \(v\in S\) maximizing the realization coordinate \(x_v\).

**Claim.** \(v\notin\mathrm{im}(\mu)\).  
Suppose \(v=\mu(e)\) for \(e=\{a,v,c\}\). Midpoint harmonicity gives \(2w_v=w_a+w_c\). Since \(\lvert w_a\rvert,\lvert w_c\rvert\le\lvert w_v\rvert\), necessarily \(w_a=w_c=w_v\), so \(a,c\in S\). Injectivity of \(x\) and the midpoint equation for \(x\) force \(v\) to lie **strictly between** \(a\) and \(c\) on \(\mathbb R\). Relabel so \(x_a<x_v<x_c\). Then \(c\in S\) and \(x_c>x_v\), contradicting maximality of \(x_v\) on \(S\). ∎

Thus \(v\in A\), so \(w_v=0\). Hence \(\max\lvert w\rvert=0\), so \(w\equiv 0\). Therefore \(\rho\) is injective and
\[
\dim\ker(M)\le\lvert A\rvert.
\]
When \(\mu\) is injective, \(\lvert A\rvert=n-m\). Always \(\mathrm{rank}(M)\le m\), so \(\dim\ker(M)\ge n-m\). Combining yields \(\mathrm{rank}(M)=m\), \(\dim\ker=n-m\), and \(\rho\) is an isomorphism (surjectivity free from dimension). ∎

**Notes on the proof.**

- The “strictly-smaller-endpoint walk” slogan in the kickoff is the same argument read as a walk: from a max-\(\lvert w\rvert\) midpoint one may step to the endpoint of **strictly larger** \(x\)-coordinate, staying inside \(S\), until an anchor is reached. The one-shot extremal selection above is equivalent and avoids an inductive walk writeup.
- Constants lie in \(\ker(M)\) (rows sum to \(0\)); with \(\lvert A\rvert\ge 1\) this is consistent with \(\dim\ker=n-m\ge 1\).
- Full row rank uses injectivity of \(\mu\) for \(\lvert A\rvert=n-m\). Without injectivity the same max argument still shows \(\dim\ker\le n-\lvert\mathrm{im}\,\mu\rvert\), hence \(\mathrm{rank}\ge\lvert\mathrm{im}\,\mu\rvert\), which may be \(<m\).

### 2.2 Spot checks (exact `Fraction` Gaussian elimination)

| Instance | \(n\) | \(m\) | \(\mathrm{rank}\) | \(p\) | \(\mu\) inj. |
|---|---:|---:|---:|---:|---|
| Ma–Tang \(A_{\mathrm{base}}\) | 14 | 12 | 12 | 2 | yes |
| Self-similar \(O\) | 11 | 9 | 9 | 2 | yes |
| \(A_{\mathrm{base}}\) prefixes \(k=6..14\) | \(k\) | \(m(k)\) | \(=m(k)\) | \(k-m\) | yes |
| \(\{0,2,3,6,10\}\) | 5 | 2 | 2 | 3 | yes |
| Full interval \(\{0,\ldots,5\}\) (not weak Sidon) | 6 | 6 | 4 | — | **no** |

Non-examples without injective midpoints show \(\mathrm{rank}<m\); every tested weak-Sidon / \((4,5)\) sample matched AR.1.

---

## 3) Abstract generalization — `ESTABLISHED`

**Theorem AR∘.** Assume \(\mu\) injective and every midpoint has a directed path in \(D(H,\mu)\) to an anchor. Then \(\mathrm{rank}(M)=m\), \(\dim\ker=n-m\), and \(\rho:\ker\to\mathbb R^{A}\) is an isomorphism — **no realization required**.

### 3.1 Proof

Again it is enough to show: \(w\in\ker\), \(w|_{A}=0\) ⇒ \(w\equiv 0\).

Let \(v\) maximize \(\lvert w_v\rvert\). If \(\lvert w_v\rvert=0\) done. Else \(v\notin A\), so \(v=\mu(e)\) for a unique edge \(\{a,v,c\}\), and \(w_a=w_c=w_v\) as before. Fix a \(D\)-path \(v=u_0\to u_1\to\cdots\to u_t\in A\). Inductively \(w_{u_i}=w_v\): the step out of a midpoint with \(\lvert w\rvert=\max\) forces both endpoints to share that value, and the next path vertex is one endpoint. At \(u_t\in A\) one gets \(w_v=w_{u_t}=0\), contradiction. ∎

### 3.2 Realizability ⇒ paths to anchors — `ESTABLISHED`

Suppose a nonempty set \(C\subseteq\mathrm{im}(\mu)\) is **closed**: every endpoint of every edge mid-pointed in \(C\) still lies in \(C\). On an injective realization \(x\), let \(v\in C\) maximize \(x_v\). Then \(v=\mu(e)\) and one endpoint has strictly larger \(x\), still in \(C\) — impossible. Hence no nonempty finite closed midpoint set exists, so from every midpoint a walk toward increasing \(x\) eventually exits \(\mathrm{im}(\mu)\) and hits an anchor. Thus Theorem AR follows from AR∘ + this implication (alternative packaging of §2).

### 3.3 Injective \(\mu\) alone is not enough — `REFUTED` as a bare claim

Exact search over simple injective orientations on \(n\le 8\), \(m\le 4\) found **125** examples with \(\mathrm{rank}(M)<m\); **all** failed path-to-anchor. **Zero** examples had path-to-anchor and deficient rank. Among **linear** injective orientations in the same range, **zero** deficient-rank examples appeared (consistent with paths often being automatic once a free anchor exists, but not offered as a theorem beyond AR∘).

Prototype without paths: a midpoint-only block (e.g. four vertices, four edges covering all as midpoints) has \(\mathrm{rank}\le n-1<m\) because \(\mathbf 1\in\ker\), while a disjoint anchor does not repair the deficient block.

---

## 4) Literature note (before any originality claim)

| Analogue | Relation |
|---|---|
| Discrete Dirichlet / harmonic uniqueness on graphs | Midpoint law \(w_\mu=(w_a+w_c)/2\) is the mean-value property; max principle ⇒ boundary (anchor) data determine the interior. Classical; see e.g. standard notes on discrete harmonic functions / gambler’s ruin. |
| Alon–Shapira gadgets | Independently require linear independence of systems of weighted midpoint-type equations; different purpose (property testing). |
| EinsteinArena / Ma–Tang “rank test” | Uses \(\mathrm{rowspan}(M)\) membership of forbidden forms for realizability; assumes linear algebra on \(M\) but does not package \(\mathrm{rank}=m\) via anchors. |
| Phase II–III store notes | Matrix \(M\), kernel \(L(H,\mu)\), DAG elimination heuristics already present; no completed anchor-rank theorem. |

**Originality stance.** Do **not** claim the max-principle argument as a new theorem of linear algebra. What is project-specific is the packaging: anchors \(p=n-m\) as the exact freedom count for Erdős #757 AP-hypergraphs, and the Ass3 fusion with conflict-density floors. Mark AR as **`ESTABLISHED`** mathematically; mark “first discovery in the literature” as **`INCOMPLETE`** / not asserted.

---

## 5) Ass3 — Combine anchors + Ass1 density — `ESTABLISHED`

**Inputs.** Ass1 cert: \(27m\ge 23n-17S\) for \((4,5)\) AP-hypergraphs under HY (ESTABLISHED). AR.1: \(p=n-m\) when \(\mu\) injective. Ma–Tang: \(m\le n-2\) ⇒ \(p\ge 2\).

### 5.1 General \(p\)-band

From \(m\ge(23n-17S)/27\),
\[
p=n-m\le n-\frac{23n-17S}{27}=\frac{4n+17S}{27}.
\]
Since \(p\) is an integer,
\[
\boxed{2\le p\le\Bigl\lfloor\frac{4n+17S}{27}\Bigr\rfloor.}
\]
(If the floor is \(<2\), the band is empty ⇒ no such \((4,5)\)-set with that slack.)

| Derivation of \(2\le p\le\lfloor(4n+17S)/27\rfloor\) | **`ESTABLISHED`** |
|---|---|

### 5.2 Hereditary-tight case

For a hereditary-tight induced set with \(n=9k\), \(\alpha=5k\), slack \(S=0\):
\[
p\le\Bigl\lfloor\frac{4\cdot 9k}{27}\Bigr\rfloor=\Bigl\lfloor\frac{4k}{3}\Bigr\rfloor.
\]
Hence
\[
\boxed{2\le p\le\Bigl\lfloor\frac{4k}{3}\Bigr\rfloor.}
\]
At \(k=1\) (\(n=9\)): \(\lfloor 4/3\rfloor=1<2\) — empty band, matching Ass1/HY impossibility of a tight 9-set.

| Hereditary-tight \(2\le p\le\lfloor 4k/3\rfloor\) | **`ESTABLISHED`** |
|---|---|

### 5.3 Listed size consequences — verified (exact arithmetic)

Write \(S_{\mathrm{CE}}=9(g(n)-1)-5n\) on jump residues; for \(n\equiv 0\pmod 9\) use hereditary-tight \(S=0\) (CE at those sizes already HY-impossible by Ass1).

| Size | Regime | Slack | \(\lfloor(4n+17S)/27\rfloor\) | Band | Verdict |
|---|---|---|---:|---|---|
| \(20\) | size-min CE (\(r=2\)) | \(S=-1\) | \(2\) | \(p=2\) | **`ESTABLISHED`** (matches Ass1 forced \(m=18=n-2\)) |
| \(22\) | size-min CE (\(r=4\)) | \(S=-2\) | \(2\) | \(p=2\) | **`ESTABLISHED`** (forced \(m=20\)) |
| \(29\) | size-min CE (\(r=2\)) | \(S=-1\) | \(3\) | \(2\le p\le 3\) | **`ESTABLISHED`** (Ass1: \(m\ge 26=n-3\)) |
| \(18\) | hereditary-tight \(k=2\) | \(S=0\) | \(2\) | \(p=2\) | **`ESTABLISHED`** band; existence of tight 18-set **`INCOMPLETE`** |
| \(27\) | hereditary-tight \(k=3\) | \(S=0\) | \(4\) | \(2\le p\le 4\) | **`ESTABLISHED`** band; existence **`INCOMPLETE`** |

Cross-check: CE at \(n=18\) or \(27\) is already ruled out by Ass1 (\(m_{\min}>n-2\)); the table’s \(18,27\) rows are the tight-set reading, as in the kickoff Ass3 ask.

Certificate script values recomputed on this VM with Python floor division; agree with Ass1’s \(m_{\min}\) table via \(p_{\max}=n-m_{\min}\).

### 5.4 What Ass3 does *not* do

- Does not construct or forbid CE existence at \(20,22,29\) (necessary bands only).
- Does not ban deg-1 at surviving sizes beyond what Ass5 already did at \(n=20\); OL-46/47 preserved.
- Does not by itself yield strict \(9\alpha>5n\).

---

## 6) OL-46/47 preservation checklist

| Item | Status |
|---|---|
| Ass1 density floors | used as input; not reopened |
| Full \(\delta\ge 2\) / multi-pair B (\(t\ge 2\)) | **`INCOMPLETE`** preserved |
| Lemma B Step-1 | stays **`REFUTED`** |
| No deg-1 at \(n=11\) / T5 / single-pair | untouched **`ESTABLISHED`** |
| No deg-1 at \(n=20\) (Ass5) | untouched **`ESTABLISHED`** |

---

## 7) File outputs

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-anchor-rank-audit.md` | this audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/anchor_rank_ass3_sizes.json` | size-consequence certificate |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase11-session-report.md` | user-facing Ass2/Ass3 append |
