---
cursor:
  subagentId: "bc-6f106894-bb29-5523-935b-d9480929deba"
---

# Phase XI Ass8 — Multidimensional geometric representation + Plotly viz

**Auditor:** worker `bc-6f106894-bb29-5523-935b-d9480929deba`  
**Task:** OL-55 (Ass8; ~20% effort priority after math)  
**Date:** 2026-12-02 (America/Chicago)

**Independence:** no Open Problems Lab / `Erdos-757-Research` checkout used (none present on this VM). Exact `Fraction` / integer arithmetic only. Priors: Ass2 anchor-rank audit, Ass4 reconstruction (affine weights), Ass6 two-anchor rigidity.

**Preserved:** OL-46/47 — full deg-1 ban and multi-pair Conjecture B for \(t\ge 2\) remain **`INCOMPLETE`**.

**Certificate:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase11-ass8-geometry.json`  
**Verifier:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase11_ass8_geometry.py`  
**Viz:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/plotly_ass8_anchor_viz.py`  
**Lib:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/phase11_ass8_geometry_lib.py`

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED` · `HYPOTHESIS` (viz only)

---

## Headline scoreboard

| # | Claim | Status |
|---|---|---|
| G.1 | Under Ass2 path-to-anchor (AR∘): every dependent vertex is a **convex** combination of **reachable** anchors (nonneg rationals summing to \(1\)) | **`ESTABLISHED`** |
| G.2 | Midpoint equations remain valid under barycentric / multidimensional placement of the same weights | **`ESTABLISHED`** |
| G.3 | Forbidden 2-sum forms in \(W\) lift to **vector-sum** equalities in any \(\mathbb R^d\) barycentric embedding | **`ESTABLISHED`** |
| G.4 | 1D linear projections preserve midpoints and are the correct carrier of Sidon/\((4,5)\) tests; Euclidean \(\lVert\cdot\rVert_2\) must **not** replace 1D distances | **`ESTABLISHED`** (methodology) |
| G.5 | Bare injective \(\mu\) without path-to-anchor ⇒ unique convex combo | **`REFUTED`** (closed midpoint block) |
| G.6 | Ass4 affine weights (possibly signed) upgraded to nonnegative under AR∘ | **`ESTABLISHED`** (strengthens Ass4 R.8 from CANDIDATE→theorem under AR) |
| G.7 | Plotly structural + geometric modes (Ass8.3); Ass8.4 tests pass | **`ESTABLISHED`** as tooling |
| G.8 | Visual patterns prove CE nonexistence / finish OL-46/47 | **not claimed**; patterns = **`HYPOTHESIS` only** |

**Bottom line.** Ass2’s Dirichlet uniqueness already forces rational affine weights on anchors (Ass4). Ass8 adds the max-principle / absorption reading: under path-to-anchor those weights are **nonnegative** and supported exactly on **reachable** anchors — a true convex combination. Placing anchors anywhere in \(\mathbb R^d\) and dependents at those blends preserves midpoint equations by linearity. Forbidden additive collisions remain linear vector-sum identities; they are **not** Euclidean-distance statements. Higher-dim pictures are for intuition and Plotly; the #757 constraints live in 1D additive structure (or its linear projections).

---

## 0) Layman’s summary

Bolted points (midpoints) are forced averages of their two ends. Once every bolt-chain reaches a free hinge (anchor), each bolted point is a blend of the hinges it can walk to — with nonnegative rational recipe cards that sum to \(100\%\). You can draw those blends in 3D (put hinges at a triangle’s corners, bolted points inside) and the halfway laws still hold as vector halfway laws. Bad “two pairs have the same sum” collisions are the same in every dimension: they are linear. Do **not** start measuring ordinary 3D lengths and calling that Sidon. Pictures suggest guesses; only algebra proves.

---

## 1) Setup (from Ass2 / Ass4)

\((H,\mu)\) midpoint-oriented, \(\mu\) injective. Digraph \(D\): arcs \(\mu(e)\to\) endpoints. Anchors \(A=V\setminus\mathrm{im}\,\mu\). Path-to-anchor (AR∘) ⇒ \(\mathrm{rank}(M)=m\), unique harmonic extension of any anchor assignment (Ass2).

Ass4 R.6: unique rational **affine** weights \(\lambda_{v,a}\) with \(\sum_a\lambda_{v,a}=1\) and \(x_v=\sum_a\lambda_{v,a}x_a\) on \(\ker M\). Ass4 left nonnegativity as a CANDIDATE tool.

---

## 2) Convex combination of reachable anchors — `ESTABLISHED`

**Theorem G1.** Assume path-to-anchor. Let \(\lambda_{v,a}\) be the Ass4 barycentric weights. Then for every vertex \(v\):

1. \(\lambda_{v,a}\in\mathbb Q_{\ge 0}\) for all anchors \(a\), and \(\sum_a\lambda_{v,a}=1\);
2. if \(a\) is **not** reachable from \(v\) in \(D\), then \(\lambda_{v,a}=0\);
3. hence every dependent vertex is a convex combination of its reachable anchors.

### 2.1 Proof (max principle / absorption)

Let \(x^{(a)}\) be the unique extension of the Dirac assignment \(\delta_a\) on \(A\). Then \(\lambda_{v,a}=x^{(a)}_v\).

**Nonnegativity.** Fix \(a\). The function \(w=x^{(a)}\) is midpoint-harmonic and \(w|_A=\delta_a\ge 0\). Suppose \(\min w<0\). Let \(S=\{u:w_u=\min w\}\). Pick \(u\in S\). If \(u=\mu(e)\) with ends \(b,c\), then \(2w_u=w_b+w_c\) and maximality of the negative depth forces \(w_b=w_c=w_u\), so \(b,c\in S\). Along a \(D\)-path from \(u\) to an anchor (exists by path-to-anchor) one obtains an anchor in \(S\) with negative value — contradiction. Hence \(w\ge 0\). ∎

**Sum to 1.** \(\sum_a x^{(a)}\) extends the constant-\(1\) assignment on \(A\), hence equals \(\mathbf 1\). ∎

**Reachable support.** Let \(h_v(a)\) be the absorption probability of a simple Markov chain on \(D\): at a midpoint, step to either endpoint with probability \(1/2\); anchors absorbing. Path-to-anchor ⇒ every midpoint class is transient and absorption is certain (no closed midpoint subclass). Then \(h_\bullet(a)\) is midpoint-harmonic with boundary \(\delta_a\), so \(h=x^{(a)}\) by uniqueness. If \(a\) is unreachable from \(v\), then \(h_v(a)=0\). ∎

**Corollary G6.** Ass4’s CANDIDATE convex/Markov packaging is a theorem under AR∘ — not an extra axiom, and not restricted to realizable geometric min/max (Ass6’s stricter interior-\((0,1)\) for \(p=2\) realizable remains Ass6).

### 2.2 Bare injective \(\mu\) is not enough — `REFUTED`

Closed midpoint block on \(\{w,x,y,z\}\) (four edges, each vertex a midpoint) plus a disjoint anchor \(u\): path-to-anchor fails; the block is rank-deficient / underdetermined. Unique barycentric extension does not exist (certificate: `closed_block_no_path`). Matches Ass2 AR.6.

---

## 3) Midpoint equations in barycentric / \(\mathbb R^d\) — `ESTABLISHED`

**Theorem G2.** Place anchors at arbitrary points \(P_a\in\mathbb R^d\) and set
\[
P_v:=\sum_{a\in A}\lambda_{v,a}\,P_a.
\]
Then for every edge \(\{b,\mu,c\}\),
\[
P_\mu=\tfrac12(P_b+P_c)
\]
in \(\mathbb R^d\).

*Proof.* Each coordinate functional is linear, and for each anchor index the scalar weight functions satisfy \(2\lambda_{\mu,a}=\lambda_{b,a}+\lambda_{c,a}\) (rows of \(M\)). ∎

Certificate: all Ass8.4 examples have `midpoint_geom_ok=true` on simplex / line embeddings with exact `Fraction` arithmetic.

---

## 4) Forbidden vector-sum equalities — `ESTABLISHED`

**Theorem G3.** If \(\sigma_{p,q;r,s}=\varepsilon_p+\varepsilon_q-\varepsilon_r-\varepsilon_s\in W\), then in **every** barycentric embedding,
\[
P_p+P_q=P_r+P_s\quad\text{as vectors in }\mathbb R^d.
\]
Equivalently \(\lambda_p+\lambda_q=\lambda_r+\lambda_s\) as weight vectors (Ass4 R.7).

**Example (private-midpoint loose \(C_3\)).** Anchors \(\{a,c,e\}\); midpoints \(b=\tfrac12(a+c)\), \(d=\tfrac12(c+e)\), \(f=\tfrac12(a+e)\). Then \(b+d=c+f\) identically in every dimension ⇒ no weak-Sidon linear projection. Certificate: `private_C3_vector_sum`.

Longer alternating cycles produce higher-sum identities; only 2-sums are weak-Sidon-forbidden. Orientation-specificity from `general-arithmetic-realizability.md` is unchanged.

---

## 5) 1D projections vs higher-dim — `ESTABLISHED` (methodology)

| Carrier | Role for #757 |
|---|---|
| 1D labeling / linear projection \(\varphi:\mathbb R^d\to\mathbb R\) | Midpoints preserved; Sidon, distance counts, \((4,5)\) live here |
| Higher-dim barycentric embedding | Visualization / intuition; same linear algebra |
| Euclidean \(\lVert P_u-P_v\rVert_2\) | **Not** a substitute for 1D differences / pair-sums |

**Theorem G4 (projection).** For any linear \(\varphi:\mathbb R^d\to\mathbb R\), the scalars \(\varphi(P_v)\) satisfy the midpoint equations. Conversely every 1D realization embeds as a barycentric configuration on a line.

**Witness against Euclidean replacement.** Lift a 1D Pasch realization by \(y=x(1-x)\). The \(x\)-projection keeps midpoints; Euclidean midpoints in the lift fail (`no_euclidean_replacement` in the certificate).

**Rule.** Never replace 1D distances with Euclidean lengths when testing Sidon / \((4,5)\).

---

## 6) Ass8.3 Plotly options (store implementation)

`Erdos-757-Research` checkout was **absent**; viz lives under the Project store:

| Path | Role |
|---|---|
| `scripts/plotly_ass8_anchor_viz.py` | CLI viz |
| `scripts/phase11_ass8_geometry_lib.py` | shared exact math |
| `media/ass8-*-{geometric,structural}.html` | offline HTML (plotly.js bundled; Windows-ok) |

**CLI options (Ass8.3):**

```
--mode {structural,geometric}
--example {A_base,O,Pasch,small_p3,private_C3}
--triangles / --no-triangles
--spokes / --no-spokes
--labels / --no-labels
--out PATH.html
```

- **structural:** layered 3D hypergraph (anchors on a top circle; midpoints by digraph depth); bolts as mid→end spokes / triangles.  
- **geometric:** exact barycentric placement (line for \(p=2\); equilateral triangle for \(p=3\); truncated simplex coords for \(p\ge 4\)).

Single-file HTML via `include_plotlyjs=True` (no CDN required).

**Disclaimer (hard):** visual patterns = **`HYPOTHESIS`**, not proofs.

---

## 7) Ass8.4 test cases (certificate)

| Test | Result |
|---|---|
| \(A_{\mathrm{base}},O\), Pasch, \(\{0,2,3,6,10\}\), private \(C_3\): convex + mid-weights + mid-geom + projection matches extension | **pass** |
| Private \(C_3\): forced vector 2-sum \(b+d=c+f\) | **pass** |
| Closed midpoint block: no path-to-anchor ⇒ no unique convex extension | **pass** (refutes bare claim) |
| Pasch lift: 1D midpoints ok; Euclidean midpoints fail | **pass** |
| `ok: true` in JSON cert | **pass** |

---

## 8) What Ass8 does *not* do

1. Does not forbid CE at \(n=20,22\) or finish OL-46/47.  
2. Does not replace Ass2/Ass4 algebra with pictures.  
3. Does not claim Euclidean geometry of the embedding is Sidon-relevant.  
4. Does not add an OPL checkout dependency.

---

## 9) OL-46/47 preservation

| Item | Status |
|---|---|
| Full \(\delta\ge 2\) / multi-pair B | **`INCOMPLETE`** preserved |
| No deg-1 at \(n=11\), \(n=20\) | untouched **`ESTABLISHED`** |
| Ass1–Ass3 / Ass4 / Ass6 | used as input; not reopened |

---

## 10) File outputs

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-geometric-representation.md` | this audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase11-ass8-geometry.json` | Ass8.4 cert |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase11_ass8_geometry.py` | verifier |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/phase11_ass8_geometry_lib.py` | library |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/plotly_ass8_anchor_viz.py` | Plotly CLI |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/media/ass8-*.html` | sample offline plots |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase11-session-report.md` | user-facing append |
