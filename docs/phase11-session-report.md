# Phase XI — Conflict Density, Anchor Points, and Arithmetic Rigidity

**Audience:** Rocket Sloth  
**Date:** 2026-12-02 (America/Chicago)  
**Project:** OP-Labs / Erdős #757 independent research

All Phase XI user-facing responses live here. OL-46/OL-47 multi-pair gaps stay preserved; full deg-1 ban and strict \(5/9\) are **not** established.

---

## Layman’s summary (start here)

Picture each 3-term AP as a conflict that eats budget from the Sidon “fuel tank.” Henning–Yeo turns conflict count into a hard floor on how many conflicts you need. Separately, think of midpoints as bolts and non-midpoints as free hinges (anchors): if the bolts really pin everything once hinges are fixed, the system has only \(n-m\) degrees of freedom. Phase XI audits those two engineering claims first, then asks whether low freedom plus conflict floors kill small counterexamples (especially size 20) and whether a barycentric / Plotly view of the same equations helps.

---

## Preserved statuses (do not reopen)

| Claim | Status |
|---|---|
| T5 / Ass1 / Conj A / B(\(t=1\)) / no deg-1 at \(n=11\) | **ESTABLISHED** |
| No deg-1 at \(n=20\) (Ass5 HY+stabbing) | **ESTABLISHED** |
| Multi-pair Lemmas A/B; full \(\delta\ge 2\); strict \(9\alpha>5n\) | **INCOMPLETE** / Step-1 **REFUTED** |
| T7/T8 sandwiches; HT.1–7; RTC.1–9 | **ESTABLISHED** (Phase X) |

---

## Roadmap

| Ass | Topic | Effort | Status |
|---|---|---|---|
| 1 | Conflict-density / HY ⇒ \(27m\ge 23n-17S\) | 25%→~20% | **ESTABLISHED** (floors; nec≠suff) |
| 2 | Anchor-point rank theorem | 30%→~24% | **ESTABLISHED** |
| 3 | Combine anchors + density (\(p\) bounds) | — | **ESTABLISHED** (bands; nec≠suff) |
| 4 | Exact arithmetic reconstruction | 20%→~16% | **ESTABLISHED** (unique rational extension; \(p=2\) checklist) |
| 5 | Size-20 leaf + partner deg bounds | 15%→~12% | **ESTABLISHED** (no deg-1 at \(n=20\); gen. \(\deg\le\lfloor 4k/3\rfloor\)) |
| 6 | Global two-anchor rigidity | — | **ESTABLISHED** (min/max; oriented≠realizable); transversal upgrade **INCOMPLETE** |
| 7 | Universal bound toward \(5/9\) | — | ongoing |
| 8 | Multidimensional geometry + Plotly viz | ~20% | **ESTABLISHED** (convex barycentric + viz tooling) |

---

## Workspace scaffolds created (Phase XI)

All are **CANDIDATE / INCOMPLETE** until independent audits land.

- **Ass1 conflict density**: `/agent/Erdos-757-Research/theory/lemmas/conflict_density.md`
- **Ass2 anchor rank**: `/agent/Erdos-757-Research/theory/lemmas/anchor_point_rank.md`
- **Ass4 reconstruction / rigidity**: `/agent/Erdos-757-Research/theory/lemmas/arithmetic_rigidity.md`
- **Ass5 size-20 leaf / partner bounds**: `/agent/Erdos-757-Research/theory/lemmas/leaf_partner_degree_bounds.md`
- **Ass8 barycentric / geometry**: OPL scaffold path was absent; store audit + viz: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-geometric-representation.md`

Ass7 (in parallel): self-similar `(4,5)` for all \(K\) remains **OPEN**; small-\(K\) cross-layer 4-set evidence:

- `/agent/Erdos-757-Research/data/certificates/self-similar-45-cross-layer-analysis-K0-K2-20261202T173756Z.json` (evidence only)

## Kickoff formalisms (under audit)

**Conflict density.** From HY \(17\tau\le 5n+3m\) and \(\tau=(4n-S)/9\): claim \(27m\ge 23n-17S\). If \(27m\le 23n\) then \(\alpha\ge 5n/9\); if \(27m<23n\) then \(\alpha>5n/9\). For min CE use exact \(S\) and \(m\le n-2\). **Ass1: derivation + sufficiency band + CE floors audited below.**

**Anchor rank.** Midpoint map injective ⇒ \(n-m\) anchors; claim \(\mathrm{rank}(M)=m\), \(\dim\ker M=n-m\), non-anchors uniquely determined by anchors (max-\(|w|\) walk to an anchor). **Ass2/Ass3 audited below.**

**Ass1 audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-conflict-density-audit.md`  
**Ass1 certificate:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/conflict_density_table.json`  
**Ass2/Ass3 audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-anchor-rank-audit.md`  
**Ass3 size cert:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/anchor_rank_ass3_sizes.json`  
**Ass4 audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-arithmetic-reconstruction.md`  
**Ass6 audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-two-anchor-rigidity.md`  
**Ass4/Ass6 cert:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase11-ass4-ass6-reconstruction.json`

---

## Ass1 — Conflict-density / HY (2026-12-02)

### Layman

Each 3-AP is a conflict. Henning–Yeo turns conflict count into a hitting-set budget. For a would-be counterexample that budget is too big, so you need many conflicts. Cap that against “at most \(n-2\) midpoints”: some sizes die outright; others are forced up against \(n-2\), \(n-3\), or \(n-4\) edges. Hitting the floor is required — it is not a construction. Lonely-point / multi-pair gaps (OL-46/47) stay open.

### Formal verdicts

**Context (Ma–Tang arXiv:2602.23282v2, no OPL):** Lem 2.3 (\(h=\alpha\)); Lem 2.4 (\(m\le n-2\)); Lem 2.5 (linear); Lem 5.2 (\(F_7\)-free); Thm 5.3 (HY \(17\tau\le 5n+3m\)).

**Setup.** Slack \(S=9\alpha-5n\) ⇒ \(\tau=(4n-S)/9\). Size-min CE on jump residues \(\{1,2,4,6,8\}\): \(\alpha=g(n)-1\) with \(S_{\mathrm{CE}}\in\{-5,-1,-2,-3,-4\}\) respectively.

| Claim | Status |
|---|---|
| HY + \(\tau=(4n-S)/9\) ⇒ \(27m\ge 23n-17S\) | **ESTABLISHED** |
| \(27m\le 23n\) ⇒ \(\alpha\ge 5n/9\); \(27m<23n\) ⇒ \(\alpha>5n/9\) | **ESTABLISHED** (sparse regime; \(m=n-2\) is sparse enough only for jump \(n\le 13\)) |
| Min CE: \(m\ge\lceil(23n-17S_{\mathrm{CE}})/27\rceil\), vs cap \(m\le n-2\) | **ESTABLISHED** |
| Necessary edge floor ⇒ CE exists | **REFUTED** as a claim (nec≠suff) |
| OL-46/47 / full \(\delta\ge 2\) | **PRESERVED** (`INCOMPLETE`) |

**Exact floors, jump residues \(n\le 500\)** (certificate JSON):

| Floor class | Sizes |
|---|---|
| Impossible (\(m_{\min}>n-2\)) | \(1,2,4,6,8,10,11,13,15,17,19,24,26,28\) |
| Need \(\ge n-2\) (forced exact) | \(20,22,35,37\) |
| Need \(\ge n-3\) | \(29,31,33,46\) |
| Need \(\ge n-4\) | \(40,42,44\) |
| \(m_{\min}\le n-5\) | all other jump \(n\le 500\) (253 sizes) |

Notable: \(n=11\) dies by HY alone; \(n=20\) CE would need midpoint-saturated \(m=18=n-2\).

**Independence:** Ma–Tang + exact arithmetic only; no OPL checkout.

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-conflict-density-audit.md`  
**Table:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/conflict_density_table.json`

---

## Ass5 — Size-20 leaf partner degree bounds (2026-12-02)

### Layman

At size \(20\), a lonely point creates two exact-\(5/9\) pieces of size \(18\). Henning–Yeo demands \(\ge 16\) conflicts in each piece; the whole graph has \(\le 18\) midpoints, so each partner of the lonely point can belong to at most \(2\) triples. But a single interior tax-triple is illegal in a smallest counterexample (it leaves a \(15\)-set under the ceiling), so each partner needs degree \(\ge 3\). Degree \(\le 2\) versus \(\ge 3\) kills lonely points at \(20\). For larger awkward sizes \(n=9k+2\) the same count only gives \(\deg\le\lfloor 4k/3\rfloor\), which still allows multi-triple taxes — general \(\delta\ge 2\) stays open.

### Formal verdicts

**Inputs.** T7 twin cores; HY Thm 5.3; midpoint cap \(m\le n-2\); Lemma 5 / T6 (no two-leaf pendant); Ass1/RTC dual stabbing; independently re-audited single-pair exclusion.

| Claim | Status |
|---|---|
| \(n=20\) deg-1 ⇒ \(T_y,T_z\) tight \(18/10\); HY ⇒ \(m(T)\ge 16\) | **ESTABLISHED** |
| \(m(H)=m(T_y)+\deg(y)\); \(m(H)\le 18\) ⇒ \(\deg(y),\deg(z)\le 2\) | **ESTABLISHED** |
| Pendant + blocking ⇒ \(\deg=2\) exactly under deg-1 hyp. | **ESTABLISHED** |
| Single-pair cover banned in min CE (re-audited; \(\alpha(I\setminus P)\le 5k-2<g(9k-3)\)) | **ESTABLISHED** |
| Dual stabbing + single-pair ban ⇒ \(r\ge 2\) ⇒ \(\deg\ge 3\) | **ESTABLISHED** |
| **No deg-1 at \(n=20\)** (\(\le 2\) vs \(\ge 3\)) | **ESTABLISHED** |
| General \(n=9k+2\): \(\deg(y),\deg(z)\le\lfloor 4k/3\rfloor\) | **ESTABLISHED** |
| Same kill for all \(k\) with \(\lfloor 4k/3\rfloor<3\) (only \(k=1,2\)) | **ESTABLISHED** |
| Deg-1 ban at \(k\ge 3\) (\(n=29,\ldots\)) via this budget | **INCOMPLETE** |
| OL-46/47 multi-pair / full \(\delta\ge 2\) | **PRESERVED** (`INCOMPLETE`) |

**Exact arith.** \(\lceil 23k/3\rceil\) HY floor on the \(9k\)-core; \(9k-\lceil 23k/3\rceil=\lfloor 4k/3\rfloor\). At \(k=2\): floor \(16\), cap \(18\), deg \(\le 2\). Certificate \(k\le 40\): `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/leaf_partner_degree_table.json`.

**Independence:** Ma–Tang + store T7/RTC/T5/T6 + exact arithmetic; no OPL checkout. Kill at \(20\) does **not** use multi-pair Lemmas A/B.

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-leaf-partner-degree-audit.md`

---

*Append later assignment results below.*

---

## Ass5 adversarial re-audit — no deg-1 at \(n=20\) (OL-56, 2026-12-02)

**Auditor:** `bc-82d8f4dd-a9b6-5331-9eab-129994498980`  
**Attacked:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-leaf-partner-degree-audit.md`

| Claim | Audit |
|---|---|
| HY on tight \(T_y,T_z\) ⇒ \(m(T)\ge 16\) | **ESTABLISHED** |
| \(m(H)=m(T)+\deg\le 18\) ⇒ \(\deg\le 2\) | **ESTABLISHED** |
| Single-pair ban + dual stabbing ⇒ \(r\ge 2\) ⇒ \(\deg\ge 3\) | **ESTABLISHED** |
| Contradiction ⇒ **no deg-1 at \(n=20\)** | **ESTABLISHED** |
| General \(\deg\le\lfloor 4k/3\rfloor\); budget kill only \(k=1,2\) | **ESTABLISHED** |
| Deg-1 ban for \(k\ge 3\) via this budget | **INCOMPLETE** |
| OL-46/47 multi-pair / full \(\delta\ge 2\) | **PRESERVED** |
| Silent reuse of refuted multi-pair A/B | **REFUTED** as a dependence |

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-n20-deg1-ban-audit.md`

---

## Ass2 — Anchor-point rank theorem (2026-12-02)

### Layman

Each 3-AP is a bolt forcing the middle to sit halfway between its ends; non-middles are free hinges (anchors). If the bolts come from a real labeling, the \(m\) halfway-laws are independent, and fixing the hinges uniquely determines every bolted point — exactly \(n-m\) degrees of freedom. Proof: the difference of two hinge-agreeing solutions is halfway-harmonic and zero on hinges; a largest-\(|w|\) site cannot be a middle (the geometrically farther endpoint would beat it), so the max sits on a hinge and \(w\equiv 0\). Same uniqueness as the discrete Dirichlet problem. Bare injective midpoint assignment without a path-to-anchor (or a realization) is **not** enough — closed midpoint blocks can be rank-deficient.

### Formal verdicts

**Independence:** store + exact `Fraction` linear algebra only; no OPL checkout. Literature: discrete harmonic / Dirichlet uniqueness is classical — do **not** claim deep novelty; the #757 packaging (anchors as freedom count) is the project-specific piece.

| Claim | Status |
|---|---|
| Realizable + injective \(\mu\) ⇒ \(\mathrm{rank}(M)=m\), \(\dim\ker=n-m\) | **ESTABLISHED** |
| Restriction \(\ker M\to\mathbb R^{A}\) isomorphism; non-anchors uniquely determined by anchors | **ESTABLISHED** |
| Max-\(|w|\) + extreme-endpoint (geometric) proof | **ESTABLISHED** |
| Abstract: injective \(\mu\) + path-to-anchor in mid→endpoint digraph ⇒ same | **ESTABLISHED** |
| Realizability ⇒ path-to-anchor | **ESTABLISHED** |
| Injective \(\mu\) alone ⇒ full row rank | **REFUTED** |
| OL-46/47 / full \(\delta\ge 2\) | **PRESERVED** (`INCOMPLETE`) |

**Spot checks.** Ma–Tang \(A_{\mathrm{base}}\) (\(14/12/2\)), self-similar \(O\) (\(11/9/2\)), and weak-Sidon samples: \(\mathrm{rank}=m\). Full intervals (non-injective mids): \(\mathrm{rank}<m\).

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-anchor-rank-audit.md`

---

## Ass3 — Anchors + conflict density (\(p\) bounds) (2026-12-02)

### Layman

Ass1 forces many bolts; Ass2 says hinges \(p=n-m\). Together the hinge count sits in a thin integer band. At sizes \(20\) and \(22\) a counterexample would need **exactly two** hinges (every eligible point bolted). Tight sets of size \(18\) are likewise forced to two hinges if they exist; size \(9\) tight is impossible (\(p\le 1\) but \(p\ge 2\)).

### Formal verdicts

**Input:** Ass1 \(27m\ge 23n-17S\) (**ESTABLISHED**); Ass2 \(p=n-m\); Ma–Tang \(m\le n-2\Rightarrow p\ge 2\).

| Claim | Status |
|---|---|
| \(2\le p\le\lfloor(4n+17S)/27\rfloor\) | **ESTABLISHED** |
| Hereditary-tight \(n=9k\), \(S=0\): \(2\le p\le\lfloor 4k/3\rfloor\) | **ESTABLISHED** |
| \(n=20\) CE ⇒ \(p=2\); \(n=22\) CE ⇒ \(p=2\); \(n=29\) CE ⇒ \(2\le p\le 3\) | **ESTABLISHED** (necessary) |
| Tight \(n=18\) ⇒ \(p=2\); tight \(n=27\) ⇒ \(2\le p\le 4\) | **ESTABLISHED** bands; existence **INCOMPLETE** |
| Bands ⇒ CE exists / forbids deg-1 / finishes OL-46/47 | **not claimed** |

**Exact checks.** \(n=20\): \(S=-1\), \(\lfloor(80-17)/27\rfloor=\lfloor 63/27\rfloor=2\), \(m_{\min}=18\). \(n=22\): \(S=-2\), floor \(2\), \(m=20\). \(n=29\): floor \(3\), \(m\ge 26\). Tight \(k=2,3\): \(\lfloor 8/3\rfloor=2\), \(\lfloor 12/3\rfloor=4\). Certificate JSON agrees with Ass1 floors via \(p_{\max}=n-m_{\min}\).

**Independence:** Ass1 cert + Ass2 + exact arithmetic; no OPL.

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-anchor-rank-audit.md`  
**Table:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/anchor_rank_ass3_sizes.json`

---

## Ass4 — Exact arithmetic reconstruction (2026-12-02)

### Layman

Fix the hinges; every bolted point is forced. With two hinges, slide them to \(0\) and \(1\) — every other point gets a unique rational height. Distinctness, weak Sidon, surprise APs, and \((4,5)\) are then a finite exact checklist on that one labeling. With more hinges, each point is a fixed rational blend of hinge values; bad equalities either hold for every hinge setting (dead on arrival) or cut a thin slice of hinge space. Convex / harmonic / Markov talk is optional packaging, not an axiom.

### Formal verdicts

**Input:** Ass2 AR (rank \(m\), unique extension from anchors). Exact `Fraction` Gaussian elimination; no OPL.

| Claim | Status |
|---|---|
| Unique \(\mathbb Q\)-extension of any anchor assignment | **ESTABLISHED** |
| \(p=2\): unique norm anchors \(\mapsto 0,1\); realizations = affine transforms | **ESTABLISHED** |
| Distinct / betweenness / WS / unintended AP / \((4,5)\) decided on \(x^{\mathrm{norm}}\) | **ESTABLISHED** |
| \(p=2\): \(\varphi(\mathbf 1)=0\Rightarrow(\varphi\in W\iff\varphi(x^{\mathrm{norm}})=0)\) | **ESTABLISHED** (3367 forms on \(A_{\mathrm{base}}\)) |
| \(p\ge 3\): barycentric weights in \(\mathbb Q\); forced equalities = weight identities | **ESTABLISHED** |
| Convex / harmonic / Markov as assumptions | **not used** (`CANDIDATE` tools only) |
| Ass4 forbids CE at \(20,22\) / finishes OL-46/47 | **not claimed** |

**Spot checks.** \(A_{\mathrm{base}}\), \(O\), Pasch: reconstruct, distinct, WS, \((4,5)\), no unintended APs. Private \(C_3\): forced \(b+d=c+f\) from weights (no search).

**Independence:** store Ass2 + general realizability + exact arithmetic; no OPL.

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-arithmetic-reconstruction.md`  
**Cert:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase11-ass4-ass6-reconstruction.json`

---

## Ass6 — Global two-anchor rigidity (2026-12-02)

### Layman

If only two points are not midpoints, they must be the leftmost and rightmost. Stretch ends to \(0\) and \(1\); every other point is a fixed fraction along that segment. That single ruler reading is the whole story for weak Sidon / \((4,5)\). A tidy abstract bolt pattern with two hinges can still force two points to the same height — oriented is not the same as realizable. Whether this picture improves hitting-set floors or kills size-\(20\) CEs is still open.

### Formal verdicts

| Claim | Status |
|---|---|
| Realizable ⇒ geometric min/max are anchors | **ESTABLISHED** |
| Realizable \(p=2\) ⇒ anchors \(=\{\min,\max\}\); interior weights in \((0,1)\) | **ESTABLISHED** |
| Orientation → unique candidate coords; checklist decides realizability | **ESTABLISHED** |
| Abstract \(p=2\) + path-to-anchor + full rank ⇒ realizable | **REFUTED** (U1: collision \(c=f\)) |
| Injective \(\mu\) alone ⇒ realizable / full rank | **REFUTED** (Ass2; private \(C_3\)) |
| Anchors separate \(H\) / feed separator DP | **INCOMPLETE** |
| Two-anchor rigidity improves HY/\(\tau\) beyond Ass1–Ass3 | **INCOMPLETE** |
| Forbids CE at \(n=20,22\) by itself | **INCOMPLETE** |
| OL-46/47 / full \(\delta\ge 2\) | **PRESERVED** (`INCOMPLETE`) |

**Independence:** Ass2–Ass4 + exact arithmetic; no OPL.

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-two-anchor-rigidity.md`  
**Cert:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase11-ass4-ass6-reconstruction.json`

---

## Ass8 — Multidimensional geometry + Plotly viz (2026-12-02)

### Layman

Each bolted point is a recipe of the free hinges it can walk to — nonnegative rational weights that add to one (a convex blend). Draw the hinges at the corners of a triangle (or on a line when there are only two) and put every bolted point at that blend: the halfway laws still hold as vector halfway laws. Bad “two pairs share a sum” collisions are the same linear identities in every dimension. 3D pictures help intuition; Sidon / \((4,5)\) still live on the number line (or a linear projection). Do not swap in ordinary Euclidean lengths. Pictures suggest hypotheses; they do not prove.

### Formal verdicts

**Independence:** store Ass2/Ass4/Ass6 + exact `Fraction` arithmetic; no OPL / `Erdos-757-Research` checkout (absent on VM — viz under store `scripts/` + `media/`).

| Claim | Status |
|---|---|
| Path-to-anchor ⇒ every dependent vertex = convex combo of reachable anchors (\(\lambda\in\mathbb Q_{\ge 0}\), sum \(1\)) | **ESTABLISHED** |
| Midpoint eqs valid in barycentric / \(\mathbb R^d\) placement | **ESTABLISHED** |
| Forbidden 2-sums lift to vector-sum equalities in every embedding | **ESTABLISHED** |
| 1D projections carry Sidon/\((4,5)\); do **not** replace 1D distances with Euclidean | **ESTABLISHED** (methodology) |
| Injective \(\mu\) alone ⇒ unique convex combo | **REFUTED** (closed midpoint block) |
| Ass4 affine weights upgraded to nonnegative under AR∘ | **ESTABLISHED** |
| Plotly structural 3D + exact geometric modes (Ass8.3 options) | **ESTABLISHED** as tooling |
| Visual patterns prove CE / finish OL-46/47 | **not claimed** (`HYPOTHESIS` only) |
| OL-46/47 / full \(\delta\ge 2\) | **PRESERVED** (`INCOMPLETE`) |

**Ass8.4 cert.** \(A_{\mathrm{base}}\), \(O\), Pasch, \(\{0,2,3,6,10\}\), private \(C_3\): convex + midpoint weights/geometry + projection matches extension. Private \(C_3\) forced vector \(b+d=c+f\). Closed block: no unique extension. Pasch lift: 1D midpoints ok, Euclidean midpoints fail.

**Viz CLI:** `scripts/plotly_ass8_anchor_viz.py --mode {structural,geometric} --example … --triangles/--spokes/--labels --out file.html` (Windows-ok offline HTML).

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-geometric-representation.md`  
**Cert:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase11-ass8-geometry.json`  
**Media:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/media/ass8-*.html`
