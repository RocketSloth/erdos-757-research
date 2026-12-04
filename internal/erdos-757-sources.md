---
cursor:
  subagentId: "bc-70b9c059-66df-5e2f-8163-22a80602d574"
---

## Erdős Problem #757 / constant \(C_{5b}\): verified source digest (foundational, accessible)

This file records **accessible** primary/secondary sources for Erdős Problem #757 (Sidon subsets inside \((4,5)\)-sets), with **verbatim statements** needed for citations: definitions, theorem/lemma numbers, and the bounds \(c_*\).

### Notation legend used by sources

- For a finite set \(A\subset\mathbb R\): \(A-A:=\{a-a':a,a'\in A\}\).
- A **Sidon set** (as in Ma–Tang) means: all sums \(x+y\) with \(x\le y\) are distinct.
- A **weak Sidon set** means: all sums \(x+y\) with \(x<y\) are distinct.

---

## 1) Erdős Problems: Problem page (#757)

- **Authors**: site maintained by Thomas F. Bloom (as cited by Ma–Tang).
- **Title**: “757 | Erdős Problems”
- **Link**: `https://www.erdosproblems.com/757`
- **Version/date**:
  - Page is live/undated; see **history page** below for dated edits.
  - Accessed (America/Chicago): 2026-12-01.
- **Exact statement we need** (problem statement + current bounds on \(c\)):

> Let \(A\subset \mathbb R\) be a set of size \(n\) such that every subset \(B\subseteq A\) with \(|B|=4\) has \(|B-B|\ge 11\). Find the best constant \(c>0\) such that \(A\) must always contain a Sidon set of size \(\ge cn\).
>
> … Erdős and Sós proved that \(c\ge 1/2\). Gyárfás and Lehel [GyLe95] proved \(\frac{1}{2}+\frac{1}{141\cdot 76}\leq c\leq\frac{3}{5}\). (The example proving the upper bound is the set of the first \(n\) Fibonacci numbers.) Ma and Tang [MaTa26] have improved these bounds to \(\frac{9}{17}\leq c\leq \frac{4}{7}\).

---

## 2) Erdős Problems: forum thread for #757

- **Authors**: forum users; relevant posts by Quanyu Tang, Terence Tao, Thomas Bloom, Yongxi Lin.
- **Title**: “757 Discussion Thread | Erdős Problems”
- **Link**: `https://www.erdosproblems.com/forum/thread/757`
- **Version/date**: timestamps are shown inline on the page (site does not state its timezone).
- **Exact statements we need**:

> (Quanyu Tang, timestamp as displayed) “… we improve the known bounds … obtaining \(\frac{9}{17}\le c \le \frac{4}{7}\).”
>
> (TerenceTao, timestamp as displayed) “This is now constant 5b in the optimization constant database.”
>
> (Thomas Bloom replying to Yongxi Lin, timestamp as displayed) “No (since the problem is invariant under translation, so you can assume without loss of generality that \(A\subset \mathbb R_{>0}\)). In fact you can also assume, without loss of generality, that \(A\subset \mathbb N\).”

---

## 3) Erdős Problems: history page for #757

- **Authors**: Erdős Problems site.
- **Title**: “Erdős Problems” (history view for #757)
- **Link**: `https://www.erdosproblems.com/history/757`
- **Version/date**: includes dated snapshots.
- **Exact statements we need** (evidence for when bounds text was edited):

> Snapshot labeled “2026-04-10 11:20:53” shows an edit correcting the imprecision around Gyárfás–Lehel bounds and includes Ma–Tang bounds \(\frac{9}{17}\le c\le \frac47\).

---

## 4) Ma–Tang (2026) preprint (arXiv:2602.23282)

- **Authors**: Jie Ma; Quanyu Tang.
- **Title**: “Largest Sidon subsets in weak Sidon sets”
- **arXiv landing page**: `https://arxiv.org/abs/2602.23282`
- **HTML (ar5iv) used for extraction**: `https://ar5iv.labs.arxiv.org/html/2602.23282`
- **BibTeX (year)**: `https://arxiv.org/bibtex/2602.23282`
- **Version/date (from arXiv submission history, via the arXiv HTML page)**:
  - “Submitted on **26 Feb 2026** (v1), last revised **6 Mar 2026** (this version, v2)” as displayed on `https://arxiv.org/abs/2602.23282`.
- **Exact definitions / statements we need** (all below are verbatim extracts from the HTML of the paper):

### 4.1 Core definitions (Sidon, weak Sidon, \((4,5)\)-set)

> “A finite set \(S\subset\mathbb R\) is called a **Sidon set** if all sums \(x+y\) with \(x,y\in S\) and \(x\le y\) are distinct, and a **weak Sidon set** if all sums \(x+y\) with \(x,y\in S\) and \(x<y\) are distinct.”
>
> “A finite set \(A\subset\mathbb R\) is called a \((4,5)\)-set if for every choice of four distinct elements \(x_1,x_2,x_3,x_4\in A\), one has
> \[
> \Bigl|\{|x_i-x_j|:1\le i<j\le 4\}\Bigr|\ge 5.
> \]”

### 4.2 Erdős #757 formalization in the paper (\(f(n)\), \(c_*\))

> “For convenience, for each positive integer \(n\), define
> \[
> f(n):=\min\{h(A):A\subset\mathbb R,\ |A|=n,\ A\text{ is a }(4,5)\text{-set}\}.
> \]”
>
> **Theorem 1.5.** “The limit \(\lim_{n\to\infty}\frac{f(n)}{n}\) exists and satisfies \(c_*=\lim_{n\to\infty}\frac{f(n)}{n}=\inf_{n\ge 1}\frac{f(n)}{n}\).”
>
> **Theorem 1.6.** “It holds that \(\frac{9}{17}\le c_*\le \frac47\).”

### 4.3 A.P.-hypergraph definition (connects 3-term APs to a 3-uniform hypergraph)

> **Definition 1.7 (A.P.-hypergraph).** “Let \(A=\{a_1,\dots,a_n\}\subset\mathbb R\) be a finite set, indexed so that \(a_1<\cdots<a_n\). The A.P.-hypergraph of \(A\) is the \(3\)-uniform hypergraph \(H(A)=(V,E)\) on vertex set \(A\) whose edges are precisely the triples \(\{a_i,a_j,a_k\}\) for which \(a_i,a_j,a_k\) form a \(3\)-term arithmetic progression, where \(1\le i<j<k\le n\).”

### 4.4 The key reduction lemmas (Sidon subsets ↔ AP-free ↔ independent sets; linearity; edge-count bound)

> **Lemma 2.3.** (Weak Sidon) For \(S\subseteq A\): “\(S\) is Sidon” \(\Leftrightarrow\) “\(S\) contains no \(3\)-term arithmetic progression.” In particular, “\(h(A)=\alpha(H)\)” for \(H=H(A)\).
>
> **Lemma 2.4.** “If \(A\) is a \((4,5)\)-set, then its A.P.-hypergraph \(H(A)\) is **linear**.”
>
> **Lemma 2.5.** “Let \(A\) be a weak Sidon set with \(|A|\ge 2\), and let \(H=H(A)\). Then \(m_H\le n_H-2\).”

### 4.5 The “\(F_7\)-free” input credited to Gyárfás–Lehel

> **Lemma 5.2 ([5]).** “If \(A\) is a \((4,5)\)-set, then \(H(A)\) contains no subhypergraph isomorphic to \(F_7\).”
>
> (Context from §5.2) “For a \((4,5)\)-set \(A\), Gyárfás and Lehel [5, Proposition 2.6] showed that \(H(A)\) avoids the \(7\)-vertex configuration \(F_7\) shown in Figure 1.”

### 4.6 The Henning–Yeo transversal bound as used in Ma–Tang (quoted as Theorem 5.3)

> **Theorem 5.3 ([6]).** “Let \(H\) be a \(3\)-uniform linear hypergraph that contains no subhypergraph isomorphic to \(F_7\). Then \(17\tau(H)\le 5n_H+3m_H\).”

### 4.7 The explicit \((4,5)\)-set construction giving \(c_*\le 4/7\)

> **Lemma 5.1.** “\(A_{\mathrm{base}}=\{0,136,200,243,246,249,272,286,298,323,400,528,596,1056\}\subset\mathbb Z\)” is a \((4,5)\)-set and \(h(A_{\mathrm{base}})=8\) (verified by exhaustive search).
>
> Using Theorem 1.5: \(c_*\le f(14)/14\le 8/14=4/7\).

---

## 5) Gyárfás–Lehel (1995) (bibliographic + what is accessible)

- **Authors**: András Gyárfás; Jenő Lehel.
- **Title**: “Linear sets with five distinct differences among any four elements”
- **Venue**: *Journal of Combinatorial Theory, Series B* 64 (1995), 108–118.
- **Accessible bibliographic sources**:
  - SZTAKI repository record: `https://eprints.sztaki.hu/916/`
  - Gyárfás publication list (1990–1999): `https://www.renyi.hu/~gyarfas/index_files/publications_1990_1999.htm`
  - Erdős Problems LaTeX reference block: `https://www.erdosproblems.com/latex/757`
- **Version/date**:
  - Year 1995 (venue record above).
  - Full text was **not** accessible from SZTAKI (“Full text not available from this repository.”).
- **Exact statements we can cite without seeing the full paper**:
  - From Erdős Problems and Ma–Tang: GL95 yields \(\left(\tfrac12+\tfrac{1}{141\cdot 76}\right)n \le f(n)\le \tfrac35 n + 1\), hence \(\tfrac12+\tfrac{1}{141\cdot 76}\le c_*\le \tfrac35\).
  - From Ma–Tang: GL95 contains (at least) “Theorem 3.2” (used in the reduction framework) and “Proposition 2.6” (used for \(F_7\)-freeness), but the paper itself was not accessed here.

---

## 6) Henning–Yeo (2021) transversal bound for 3-uniform linear hypergraphs

- **Authors**: Michael A. Henning; Anders Yeo.
- **Title**: “Affine Planes and Transversals in 3-Uniform Linear Hypergraphs”
- **Venue**: *Graphs and Combinatorics* 37(3) (2021), 867–890.
- **DOI**: `https://doi.org/10.1007/s00373-021-02285-x`
- **Accessible statement of the key inequality**:
  - From Ma–Tang Theorem 5.3: \(17\tau(H)\le 5n_H+3m_H\) for 3-uniform linear \(F_7\)-free hypergraphs.
  - From SDU publication portal abstract (open): `https://portal.findresearcher.sdu.dk/en/publications/affine-planes-and-transversals-in-3-uniform-linear-hypergraphs/`:

> “… if \(H\) does not contain a subhypergraph isomorphic to the affine plane \(AG(2,3)\) of order 3 with two vertices deleted, then \(17\tau(H)\le 5n_H+3m_H\).”

---

## 7) Terence Tao’s Optimization Constants repository: constant \(C_{5b}\)

- **Author/maintainer**: Terence Tao (project introduction; constant pages are contributed/maintained in the repository).
- **Title**: “Sidon set density inside (4,5) sets” (constant \(C_{5b}\))
- **Link**: `https://teorth.github.io/optimizationproblems/constants/5b.html`
- **Version/date**: page is live/undated; includes “Recent progress” stream on the main landing page `https://teorth.github.io/optimizationproblems/`. Accessed (America/Chicago): 2026-12-01.
- **Exact definition we need**:

> “\(C_{5b}\) is the largest constant such that every \((4,5)\)-set of size \(n\) … contains a Sidon set of cardinality \(C_{5b}n\).”

- **Exact bounds table entries we need** (as recorded on the constant page):
  - Upper bounds: \(3/5\) [GL95], \(4/7\) [MT26], and an **asterisked** \(5/9\) from [EPD26],[OPL26] (see next source).
  - Lower bounds: \(1/2\), \(1/2+1/(141\cdot 76)\) [GL95], \(9/17\) [MT26], and an **asterisked** \(9001/17000\) [OPL26].

---

## 8) Self-similar upper-bound construction claimed to give \(c_*\le 5/9\)

- **Authorship**: “Anonymous reader submission (ref. 7bkzb8)” (as stated on the page); write-up and checks by the erdosproblemaday.com maintainer(s).
- **Title**: “Erdős #757: … self-similar set lowers the upper bound … from 4/7 to 5/9 — refereed …”
- **Link**: `https://erdosproblemaday.com/day/757-reader-five-ninths-refereed`
- **Version/date**: page text states “19 October” in the narrative; no explicit publication metadata beyond that. Accessed (America/Chicago): 2026-12-01.
- **Exact statement of the construction and claimed bound** (verbatim excerpt):

> “Let \(O=\{0,49,75,83,98,101,117,119,121,159,269\}\) and \(\varphi(x)=101+\frac{18x}{269}\), so \(\varphi(0)=101\) and \(\varphi(269)=119\) are both in \(O\). Then \(S_K=O\cup \varphi(O)\cup\cdots\cup \varphi^K(O)\) is a \((4,5)\)-set with \(11+9K\) points whose largest Sidon subset has \(7+5K\) points, so \(c\le \lim (7+5K)/(11+9K)=5/9\).”

- **How this appears in Tao’s constants page**:
  - On `5b.html`, this upper bound is recorded as \(5/9\) with an asterisk and attributed to [EPD26],[OPL26] (Lean-checked according to that page).

---

## Missing / blocked references (not accessible in full here)

- **GL95 full text**: Gyárfás–Lehel (1995) is identifiable bibliographically, but the **full article text** was not accessible via the open SZTAKI repository record; DOI pages may be paywalled.
- **HY21 full text**: Henning–Yeo (2021) is identifiable and its key inequality is visible in an open abstract, but the **full article text** may be paywalled (not extracted here).
