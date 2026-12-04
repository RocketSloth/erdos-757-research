---
cursor:
  subagentId: "bc-70b9c059-66df-5e2f-8163-22a80602d574"
---

## Erdős #757 reduction notes (verified links: \((4,5)\)-sets → repeated differences → 3-term APs → A.P.-hypergraph)

This note reconstructs (and cites) the standard reduction framework used by Gyárfás–Lehel and Ma–Tang. Every implication below is marked as **proved** (with a source + lemma/theorem number) or explicitly labeled as **not proved here / only claimed elsewhere**.

Primary extracted source: Ma–Tang, *Largest Sidon subsets in weak Sidon sets*, arXiv:2602.23282 (2026), HTML at `https://ar5iv.labs.arxiv.org/html/2602.23282`.

---

## 0) The two equivalent “local difference” formulations

### 0.1 Erdős Problems formulation (\(|B-B|\ge 11\) for all 4-subsets)

Erdős Problems #757 (`https://www.erdosproblems.com/757`) assumes:

- \(|A|=n\),
- for every \(B\subseteq A\) with \(|B|=4\), \(|B-B|\ge 11\),
- conclude: \(A\) contains a Sidon subset of size \(\ge cn\) for some best constant \(c=c_*\).

### 0.2 Ma–Tang formulation (the \((4,5)\)-set condition)

Ma–Tang define \(A\) to be a \((4,5)\)-set if every 4-tuple of distinct points determines at least five distinct values among the six absolute differences:

> “\(\bigl|\{|x_i-x_j|:1\le i<j\le 4\}\bigr|\ge 5\).” (Ma–Tang, §1.2)

### 0.3 Why these are the same for 4-point sets (proved: direct counting)

Let \(B=\{b_1,b_2,b_3,b_4\}\).

- \(B-B\) contains \(0\), and for each **distinct positive** absolute difference \(d\in\{|b_i-b_j|:i<j\}\), it contains both \(d\) and \(-d\).
- Therefore, if the set of positive absolute differences has size \(k\), then \(|B-B| = 1 + 2k\).

So \(|B-B|\ge 11 \iff 1+2k\ge 11 \iff k\ge 5\), i.e. “at least five distinct absolute differences among the six.” This is exactly the \((4,5)\)-set local condition.

---

## 1) \((4,5)\)-sets force a “no repeated sum of distinct pairs” condition

### 1.1 \((4,5)\)-set \(\Rightarrow\) weak Sidon (proved: Ma–Tang Proposition 2.2)

Ma–Tang prove that \((4,5)\)-sets are automatically weak Sidon by showing that any repeated sum of *distinct* pairs forces **two** repeated differences inside some 4-set, violating the \((4,5)\) condition. The proof extract is in §2.1 (immediately before Lemma 2.3), ending:

> “Suppose … \(a_1+a_4=a_2+a_3\) … then \(a_4-a_3=a_2-a_1\) … and also \(a_4-a_2=a_3-a_1\). Thus at least two distinct values among the six differences are repeated … contradicts the \((4,5)\)-property.” (Ma–Tang, proof concluding Proposition 2.2)

**Status**: proved (Ma–Tang).

---

## 2) Translate “Sidon subset” into “3-term-AP-free subset”

### 2.1 A.P.-hypergraph definition (proved/defined: Ma–Tang Definition 1.7)

For ordered \(A=\{a_1<\cdots<a_n\}\), Ma–Tang define the **A.P.-hypergraph** \(H(A)\) as the 3-uniform hypergraph on vertex set \(A\) whose edges are exactly 3-term arithmetic progressions:

> Edges are triples \(\{a_i,a_j,a_k\}\) that form a 3-term AP. (Ma–Tang, Definition 1.7)

### 2.2 Weak Sidon \(\Rightarrow\) Sidon subsets are exactly AP-free subsets (proved: Ma–Tang Lemma 2.3)

Ma–Tang’s key structural lemma is:

> **Lemma 2.3.** If \(A\) is weak Sidon, then for \(S\subseteq A\),
> \(S\) is Sidon \(\Longleftrightarrow\) \(S\) contains no 3-term AP.
> In particular, \(h(A)=\alpha(H(A))\). (Ma–Tang, Lemma 2.3)

Here \(h(A)\) is the maximum size of a Sidon subset of \(A\), and \(\alpha(H)\) is the independence number of the hypergraph.

**Status**: proved (Ma–Tang).

### 2.3 Consequence: Erdős #757 becomes an extremal hypergraph problem (proved: Ma–Tang + standard identity)

For any hypergraph \(H\) on \(n\) vertices,
\[
\alpha(H)+\tau(H)=n,
\]
where \(\tau(H)\) is the transversal number (minimum vertex set hitting every edge).

Combining with Lemma 2.3 yields, for weak Sidon \(A\):
\[
h(A)=\alpha(H(A)) = |A|-\tau(H(A)).
\]

**Status**: identity is standard; the key bridge \(h(A)=\alpha(H(A))\) is proved in Lemma 2.3.

---

## 3) What the \((4,5)\) condition forces on \(H(A)\)

### 3.1 Linearity (no two AP-edges share 2 vertices) (proved: Ma–Tang Lemma 2.4)

Ma–Tang show:

> **Lemma 2.4.** If \(A\) is a \((4,5)\)-set, then \(H(A)\) is **linear**, i.e. any two distinct edges intersect in at most one vertex. (Ma–Tang, Lemma 2.4)

Mechanism (as in their proof): if two 3-term APs share two vertices, then the union is a 4-point configuration with too many repeated distances (at most four distinct), contradicting \((4,5)\).

**Status**: proved (Ma–Tang).

### 3.2 Distinct midpoints \(\Rightarrow\) edge-count bound \(m\le n-2\) (proved: Ma–Tang Lemma 2.5)

Ma–Tang prove a midpoint map \(\mu:E(H(A))\to A\) that sends an AP-edge \(\{x-d,x,x+d\}\) to its midpoint \(x\) is injective for weak Sidon sets, and midpoints cannot be the minimum or maximum element. Therefore:

> **Lemma 2.5.** If \(A\) is weak Sidon and \(|A|\ge 2\), then \(m_H\le n_H-2\) for \(H=H(A)\). (Ma–Tang, Lemma 2.5)

**Status**: proved (Ma–Tang).

### 3.3 The \(F_7\)-free condition (proved elsewhere; imported as a lemma)

Ma–Tang import:

> **Lemma 5.2 ([5]).** If \(A\) is a \((4,5)\)-set, then \(H(A)\) contains no subhypergraph isomorphic to \(F_7\). (Ma–Tang, Lemma 5.2, credited to Gyárfás–Lehel [5, Proposition 2.6])

**Status**: treated as proved in the cited literature; Ma–Tang quote it as a lemma. (The GL95 full text was not accessed in this run; see `erdos-757-sources.md`.)

---

## 4) Lower bound \(c_*\ge 9/17\) via transversal inequalities

### 4.1 The Henning–Yeo inequality used (proved: HY21; quoted by Ma–Tang as Theorem 5.3)

Ma–Tang apply the following transversal bound:

> **Theorem 5.3 ([6]).** If \(H\) is 3-uniform, linear, and \(F_7\)-free, then \(17\tau(H)\le 5n_H+3m_H\). (Ma–Tang, Theorem 5.3; Henning–Yeo 2021)

An accessible abstract statement of the same inequality appears at:
`https://portal.findresearcher.sdu.dk/en/publications/affine-planes-and-transversals-in-3-uniform-linear-hypergraphs/`.

### 4.2 The bound \(9/17\) (proved: Ma–Tang, Theorem 1.6 lower bound)

For a \((4,5)\)-set \(A\), let \(H=H(A)\). Ma–Tang’s chain is:

- by Lemma 2.3: \(h(A)=\alpha(H)=n-\tau(H)\);
- by Lemmas 2.4 and 5.2: \(H\) is linear and \(F_7\)-free (and always 3-uniform by definition);
- apply Theorem 5.3: \(17\tau(H)\le 5n+3m\);
- by Lemma 2.5: \(m\le n-2\), hence \(17\tau(H)\le 5n+3(n-2)\le 8n\);
- so \(\tau(H)\le \frac{8}{17}n\), hence \(h(A)=n-\tau(H)\ge \frac{9}{17}n\).

This is written verbatim in Ma–Tang’s proof of the lower bound in Theorem 1.6 (§5.2).

**Status**: proved (Ma–Tang), conditional only on the cited HY21 theorem and GL95 lemma.

---

## 5) Upper bounds on \(c_*\): “one counterexample gives an upper bound”

### 5.1 Why a single construction gives an upper bound (proved: Ma–Tang Theorem 1.5)

Ma–Tang prove:

> \(c_*=\inf_{n\ge 1} f(n)/n\). (Ma–Tang, Theorem 1.5)

So to prove \(c_*\le r\), it suffices to exhibit *one* \((4,5)\)-set \(A\) with \(h(A)/|A|\le r\).

### 5.2 The \(4/7\) construction (proved: Ma–Tang Lemma 5.1 + Theorem 1.5)

Ma–Tang give an explicit 14-point integer \((4,5)\)-set \(A_{\text{base}}\) with \(h(A_{\text{base}})=8\) (Lemma 5.1), yielding \(c_*\le 8/14=4/7\) (proof in §5.1).

**Status**: proved (Ma–Tang; computational verification script included in Appendix A).

### 5.3 The self-similar \(5/9\) claim (not proved in Ma–Tang; recorded elsewhere with caveats)

Not in Ma–Tang. Two accessible places record a claimed improvement \(c_*\le 5/9\):

- Tao optimization constants page for \(C_{5b}\): `https://teorth.github.io/optimizationproblems/constants/5b.html` lists \(5/9\) with an asterisk (marked status) and attributes it to [EPD26],[OPL26].
- The blog-style write-up at `https://erdosproblemaday.com/day/757-reader-five-ninths-refereed` states an explicit self-similar family \(S_K\) with \(|S_K|=11+9K\) and maximum Sidon subset size \(7+5K\), giving limit \(5/9\).

**Status in this run**:

- The construction and its claimed properties were **not independently rechecked here**; they are recorded as claims from the above sources.
- The optimization-constants page indicates (in its own words) that some bounds are not certified and may be revised; the \(5/9\) row is starred on that page.

---

## 6) What remains open / conjectural

- The exact value of \(c_*\) (a.k.a. \(C_{5b}\)) is **not determined** by the sources above. The best “mainline” published bounds extracted from Ma–Tang are:
  \[
  \frac{9}{17}\le c_*\le \frac{4}{7}.
  \]
- If the self-similar construction is correct, it would improve the upper bound to \(c_*\le 5/9\), but that is **not part of Ma–Tang** and appears as a starred entry on the constants page; treat it as provisional unless one accepts the cited verification pipeline.
