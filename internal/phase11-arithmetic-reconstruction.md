---
cursor:
  subagentId: "bc-ff0c70c2-054d-55cf-b7a6-48eacf029cf5"
---

# Phase XI Ass4 — Exact arithmetic reconstruction from anchors

**Auditor:** worker `bc-ff0c70c2-054d-55cf-b7a6-48eacf029cf5`  
**Task:** OL-57 (Ass4)  
**Date:** 2026-12-02 (America/Chicago)

**Independence:** no Open Problems Lab / `Erdos-757-Research` checkout used. Exact `Fraction` / integer arithmetic only. Priors from store Ass1–Ass3 audits and `general-arithmetic-realizability.md`.

**Preserved:** OL-46/47 — full deg-1 ban and multi-pair Conjecture B for \(t\ge 2\) remain **`INCOMPLETE`**.

**Certificate:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase11-ass4-ass6-reconstruction.json`  
**Verifier:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase11_ass4_ass6_reconstruction.py`

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED` · `CANDIDATE`

---

## Headline scoreboard

| # | Claim | Status |
|---|---|---|
| R.1 | Under Ass2 AR: every anchor assignment extends uniquely to \(x\in\ker_{\mathbb Q}(M)\) | **`ESTABLISHED`** |
| R.2 | \(p=2\): unique normalization with anchors at \(0,1\); all realizations are affine transforms of it | **`ESTABLISHED`** |
| R.3 | Normalized coords are rational; reconstruction by exact Gaussian elimination | **`ESTABLISHED`** |
| R.4 | Distinctness / betweenness / weak Sidon / unintended APs / \((4,5)\) decided on the single normalized vector (for \(p=2\)) | **`ESTABLISHED`** |
| R.5 | \(p=2\): for any form \(\varphi\) with \(\varphi(\mathbf 1)=0\), \(\varphi\in W\iff \varphi(x_{\mathrm{norm}})=0\) | **`ESTABLISHED`** |
| R.6 | \(p\ge 3\): every vertex is the unique affine combination of anchors (barycentric weights in \(\mathbb Q\)) | **`ESTABLISHED`** |
| R.7 | Forbidden equalities (collisions, 2-sums, extra APs) are linear conditions on anchor space; identically-zero ⇒ forced | **`ESTABLISHED`** |
| R.8 | Convex-combo / discrete-harmonic / Markov interpretations | **`CANDIDATE` tools** (not assumptions) |
| R.9 | Prefer math elimination over coordinate search | **method** (used below) |
| R.10 | Ass4 alone finishes CE nonexistence at \(n=20,22\) / OL-46/47 | **not claimed**; **`INCOMPLETE`** preserved |

**Bottom line.** Once Ass2’s anchor-rank theorem is in hand, reconstruction is unique rational linear algebra: for two anchors, pin them at \(0,1\) and read off every other coordinate; all Sidon / AP / \((4,5)\) tests collapse to evaluating linear forms on that one vector. For \(p\ge 3\) the same story is barycentric: each vertex has fixed rational weights on the anchors, and forbidden identities are either forced (weights agree) or cut a hyperplane in anchor space. Convexity / Markov language is optional packaging.

---

## 0) Layman’s summary

Think of midpoints as bolts and non-midpoints as free hinges. Ass2 says: fix the hinges, and every bolted point is forced. Ass4 is the “write down the forced numbers” step.

- With **exactly two hinges**, slide and stretch so they sit at \(0\) and \(1\). Every other point lands at a unique rational height \(t_v\in\mathbb Q\). Checking “are the points distinct?”, “is this weak Sidon?”, “any surprise 3-APs?”, “is it \((4,5)\)?” is then a finite exact checklist on those heights — no search over coordinates.
- With **three or more hinges**, each bolted point is a fixed rational blend of the hinge values. Bad equalities either hold for every hinge setting (the configuration is dead on arrival) or only on a thin subset of hinge settings (which you can avoid, or which you use as a cut).

Pictures about convex combinations, harmonic functions, or random walks on the bolt digraph are useful intuitions. They are **not** extra axioms.

---

## 1) Setup (from Ass2 + general realizability)

\((H,\mu)\) midpoint-oriented, \(\mu\) injective, \(m=|E|\), \(n=|V|\), anchors \(A=V\setminus\mathrm{im}\,\mu\), \(p=|A|=n-m\). Matrix \(M\) has rows \(\varepsilon_a+\varepsilon_c-2\varepsilon_{\mu(e)}\). Partial realizations = injective vectors in \(L=\ker_{\mathbb R}(M)\). Write \(W=\mathrm{rowspan}_{\mathbb Q}(M)=L_{\mathbb Q}^\perp\).

**Ass2 AR (input, ESTABLISHED):** if realizable (or abstractly: path-to-anchor), then \(\mathrm{rank}(M)=m\), \(\dim L=p\), and \(\rho:L\to\mathbb R^{A}\), \(w\mapsto w|_{A}\) is a linear isomorphism. Same over \(\mathbb Q\).

---

## 2) Unique extension — `ESTABLISHED`

**Theorem R1.** Under AR, for every \(a\in\mathbb Q^{A}\) there is a unique \(x\in L_{\mathbb Q}\) with \(x|_{A}=a\).

*Proof.* \(\rho\) is a \(\mathbb Q\)-isomorphism \(L_{\mathbb Q}\cong\mathbb Q^{A}\). ∎

**Computational form.** Partition columns of \(M\) into free (non-anchor) and pinned (anchor). Substitute pinned values; the resulting \(m\times(n-p)\) system has full column rank \(n-p=m\) and a unique solution over \(\mathbb Q\) by Gaussian elimination.

---

## 3) Two-anchor normalization — `ESTABLISHED`

Assume \(p=2\), \(A=\{\alpha,\beta\}\), and AR.

**Theorem R2.** There is a unique \(x^{\mathrm{norm}}\in L_{\mathbb Q}\) with \(x^{\mathrm{norm}}_\alpha=0\), \(x^{\mathrm{norm}}_\beta=1\). Every \(x\in L\) is
\[
x = c\,\mathbf 1 + s\,x^{\mathrm{norm}}
\]
for unique \(c\in\mathbb R\), \(s\in\mathbb R\). Injective realizations are exactly those with \(s\neq 0\) and all coordinates of \(x^{\mathrm{norm}}\) distinct.

*Proof.* \(\{\mathbf 1,x^{\mathrm{norm}}\}\) is a basis of the 2-dimensional space \(L\) (constants always lie in \(L\); \(x^{\mathrm{norm}}\) is not constant because \(\rho\) is injective). Affine claim is immediate. ∎

**Corollary R3 (rational reconstruction).** All coordinates of \(x^{\mathrm{norm}}\) lie in \(\mathbb Q\). Clearing denominators yields an integer labeling of the same combinatorial type.

---

## 4) Checklist on \(x^{\mathrm{norm}}\) — `ESTABLISHED`

Still \(p=2\), AR. Let \(t_v:=x^{\mathrm{norm}}_v\).

| Test | Exact criterion on \(t\) |
|---|---|
| Distinctness | all \(t_v\) pairwise distinct |
| Orientation / betweenness | for each edge \(\{a,\mu,c\}\): \(\min(t_a,t_c)<t_\mu<\max(t_a,t_c)\) (automatic if distinct + midpoint eqs) |
| Weak Sidon | all pair-sums \(t_u+t_v\) (\(u<v\) in any fixed order of verts) distinct |
| Unintended AP | \(t_a+t_c=2t_b\) for \(\{a,b,c\}\notin E\) (or wrong midpoint) |
| Linearity of \(H\) | combinatorial on \(E\) (needed for \((4,5)\)) |
| Exact \((4,5)\) | distinct + weak Sidon + linear + no unintended AP (AP-closed) |

**Theorem R4 (single-vector decision).** Under \(p=2\)+AR, each of the linear obstructions of Theorems A–C in `general-arithmetic-realizability.md` holds for **all** of \(L\) iff it holds for \(x^{\mathrm{norm}}\).

*Proof.* Let \(\varphi\in\mathbb Q^{V}\) satisfy \(\varphi(\mathbf 1)=0\) (true of every AP-form \(\varepsilon_a+\varepsilon_c-2\varepsilon_b\) and every 2-sum form \(\varepsilon_p+\varepsilon_q-\varepsilon_r-\varepsilon_s\)). Then \(\varphi\) vanishes on \(L=\mathrm{span}\{\mathbf 1,x^{\mathrm{norm}}\}\) iff \(\varphi(x^{\mathrm{norm}})=0\). But \(\varphi\in W=L^\perp\) iff \(\varphi\) vanishes on \(L\). ∎

**Theorem R5 (packaging).** For \(p=2\): \(\varphi\in W\iff\varphi(x^{\mathrm{norm}})=0\), for every coefficient-sum-zero form \(\varphi\). Certificate: all \(3367\) AP-forms and pair-partition 2-sum forms on Ma–Tang \(A_{\mathrm{base}}\) agree between \(M^\top\lambda=\varphi\) membership and vanishing on \(x^{\mathrm{norm}}\).

---

## 5) Spot checks (exact `Fraction`)

| Instance | \(n\) | \(m\) | \(p\) | Norm distinct | WS | \((4,5)\) | Unintended APs | Affine match |
|---|---:|---:|---:|---|---|---|---:|---|
| Ma–Tang \(A_{\mathrm{base}}\) | 14 | 12 | 2 | yes | yes | yes | 0 | yes |
| Self-similar \(O\) | 11 | 9 | 2 | yes | yes | yes | 0 | yes |
| Pasch \(\{0,4,7,8,9,14\}\) | 6 | 4 | 2 | yes | yes | yes | 0 | yes |

Pasch normalized weights (anchors \(0,14\mapsto 0,1\)):
\[
0,\;\tfrac27,\;\tfrac12,\;\tfrac47,\;\tfrac9{14},\;1.
\]

---

## 6) \(p\ge 3\): barycentric expression — `ESTABLISHED`

**Theorem R6.** Under AR with anchors \(A=\{a_1,\dots,a_p\}\), there exist unique weights \(\lambda_{v,i}\in\mathbb Q\) such that for every \(x\in L_{\mathbb Q}\),
\[
x_v=\sum_{i=1}^p \lambda_{v,i}\,x_{a_i},\qquad\sum_{i=1}^p\lambda_{v,i}=1.
\]
(The second identity is the constant-solution constraint.)

*Proof.* Let \(x^{(i)}\) be the unique extension of the Dirac assignment on anchors (\(\delta_{a_i}\)). Set \(\lambda_{v,i}=x^{(i)}_v\). Affineness of the extension map gives the formula; applying it to \(\mathbf 1\) gives weight-sum \(1\). ∎

**Theorem R7 (forced equalities without search).** A linear form \(\varphi\) with \(\varphi(\mathbf 1)=0\) lies in \(W\) iff \(\varphi(x^{(i)})=0\) for all \(i=1,\dots,p\). In particular:

- collision \(u\sim v\) is forced iff \(\lambda_{u,\bullet}=\lambda_{v,\bullet}\);
- 2-sum \(\{p,q\}=\{r,s\}\) is forced iff the weight vectors satisfy \(\lambda_p+\lambda_q=\lambda_r+\lambda_s\);
- an AP-form is forced iff the corresponding weight identity holds on the whole basis.

Otherwise the condition cuts a proper hyperplane in anchor space \(\mathbb Q^{A}/\langle\mathbf 1\rangle\) (dimension \(p-1\)).

**Example (private-midpoint loose \(C_3\)).** Anchors \(\{a,c,e\}\), midpoints \(b,d,f\):
\[
\begin{align*}
b&=\tfrac12 a+\tfrac12 c,\\
d&=\tfrac12 c+\tfrac12 e,\\
f&=\tfrac12 a+\tfrac12 e.
\end{align*}
\]
Hence \(b+d=c+f\) identically ⇒ forced weak-Sidon failure (Theorem B / E1). No coordinate search.

**Spot check \(p=3\):** \(\{0,2,3,6,10\}\) reconstructs from anchors \(\{0,2,10\}\) with barycentric sum \(1\) and no forced collision.

---

## 7) Convex / harmonic / Markov language — `CANDIDATE` (not assumptions)

| Picture | Content | Status |
|---|---|---|
| Discrete harmonic | Midpoint law \(x_\mu=(x_a+x_c)/2\) is the mean-value property; Ass2 max principle = Dirichlet uniqueness | classical; already used in Ass2 |
| Barycentric / convex combo | Weights \(\lambda_{v,i}\); when anchors are geometric min/max and realization injective, weights of interior verts lie in \((0,1)\) | true for **realizable** \(p=2\) (see Ass6); **not** an abstract axiom |
| Markov / gambler’s ruin | Digraph \(D\) (mid→endpoints): harmonic extension = absorption probabilities into anchors | equivalent packaging of the same linear system; **`CANDIDATE` intuition**, not an extra hypothesis |

Do **not** assume a priori that weights are positive or that anchors are extremes when testing an abstract \((H,\mu)\). Those are consequences of realizability (Ass6).

---

## 8) Method: eliminate by algebra first

Preferred order for killing a candidate oriented system:

1. Check \(\mu\) injective, linearity, path-to-anchor / AR rank.
2. Compute barycentric weights (or \(x^{\mathrm{norm}}\) if \(p=2\)).
3. Test forced collisions / 2-sums / extra APs via weight identities (Theorems R4–R7).
4. Only if none fire, sample a generic anchor assignment (Lemma F / Theorems G–H) to confirm realizability.

Coordinate search over embeddings is a last resort, not the primary sieve.

---

## 9) What Ass4 does *not* do

1. Does not prove nonexistence of CE at \(n=20\) or \(22\) (those are forced \(p=2\) by Ass3, but reconstruction alone does not forbid a \((4,5)\) system with those parameters).
2. Does not ban deg-1 / finish OL-46/47.
3. Does not replace Ass2: reconstruction assumes AR.
4. Does not claim convexity of weights for abstract non-realizable orientations.

---

## 10) OL-46/47 preservation

| Item | Status |
|---|---|
| Full \(\delta\ge 2\) / multi-pair B | **`INCOMPLETE`** preserved |
| No deg-1 at \(n=11\), \(n=20\) | untouched **`ESTABLISHED`** |
| Ass1–Ass3 density / rank / bands | used as input; not reopened |

---

## 11) File outputs

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-arithmetic-reconstruction.md` | this audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-two-anchor-rigidity.md` | Ass6 companion |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase11-ass4-ass6-reconstruction.json` | exact checks |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase11_ass4_ass6_reconstruction.py` | verifier |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase11-session-report.md` | user-facing append |
