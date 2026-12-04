# Separator / boundary-state DP for \(\alpha\) and \(\tau\) (Phase III draft)

This note formalizes the “boundary-state DP” approach for independent sets and transversals in 3-uniform hypergraphs that arise as A.P.-hypergraphs \(H(A)\), and records pitfalls of naive merge inequalities.

**Phase IV focus (priority).** Cut-vertex / 1-separator arguments, with ceiling-accurate bookkeeping for the conjectured bound
\[
\alpha(H(A)) \ \ge\ \left\lceil\frac{5|A|}{9}\right\rceil
\]
for AP-hypergraphs of `(4,5)` sets \(A\).

## 0) Why separators matter

For a 3-uniform hypergraph \(H=(V,E)\):

- \(\alpha(H)\) is the maximum size of an independent set (no edge fully contained).
- \(\tau(H)\) is the minimum size of a transversal/hitting set (meets every edge).
- \(\alpha(H)+\tau(H)=|V|\) always holds.

If we can decompose \(H\) along a small “separator” \(S\subseteq V\), we can compute \(\alpha\) or \(\tau\) by dynamic programming over the \(2^{|S|}\) boundary states.

This is exactly how the self-similar family \(S_K\) is analyzed: it is a chain of identical gadgets glued along a 2-vertex overlap.

## 1) Boundary-state DP template

Suppose \(H\) is obtained by gluing \(H_1\) and \(H_2\) along a shared vertex set \(S\) (so \(V(H)=V_1\cup V_2\) and \(S=V_1\cap V_2\)), and **there are no edges using vertices from both sides except via \(S\)**.

Then:

- For independent sets, a global independent set corresponds to independent sets \(I_1\subseteq V_1\), \(I_2\subseteq V_2\) such that \(I_1\cap S = I_2\cap S\).
- For transversals, similarly with hitting sets.

So define DP tables:

- \(\alpha_i(\sigma)\): maximum size of an independent set in \(H_i\) whose intersection with \(S\) is exactly \(\sigma\subseteq S\).
- \(\tau_i(\sigma)\): minimum size of a transversal in \(H_i\) whose intersection with \(S\) is exactly \(\sigma\).

Then:
\[
\alpha(H)=\max_{\sigma\subseteq S}\left(\alpha_1(\sigma)+\alpha_2(\sigma)-|\sigma|\right),
\]
\[
\tau(H)=\min_{\sigma\subseteq S}\left(\tau_1(\sigma)+\tau_2(\sigma)-|\sigma|\right),
\]
where the \(-|\sigma|\) corrects for double-counting boundary vertices.

### 1.1) What “no cross-edges except via \(S\)” really means

For 3-uniform hypergraphs, the DP above is exact under the strong condition:

- every edge of \(H\) is contained entirely in \(V_1\) or entirely in \(V_2\).

If an edge uses vertices from both sides (even if the third vertex lies in \(S\)), then the two sides are not conditionally independent given \(\sigma\subseteq S\), and one needs a richer boundary state (e.g. which pairs in \(S\) are “dangerous” because completing them would close an edge).

For the self-similar family \(S_K\), the AP-localization theorem supplies exactly this hypothesis: there are **no** AP-edges spanning two different layers.

### 1.2) 2-separators and boundary profiles

For a 2-vertex separator \(S=\{u,v\}\), there are 4 boundary states:
\[
\sigma\in\{\emptyset,\{u\},\{v\},\{u,v\}\}.
\]
In proofs it can be helpful to compress these to a smaller “profile” when symmetries force \(\alpha_i(\{u\})=\alpha_i(\{v\})\), etc., but any such compression must be justified by an automorphism (or by a monotonicity argument).

## 1.3) Cut-vertices: two notions (do not conflate)

In 3-uniform hypergraphs there are two common “1-separator” notions; we will need the stronger one for clean DP gluing.

### (A) Ordinary cut-vertex (2-section connectivity)

Let \(G(H)\) be the 2-section graph of \(H\): vertices \(V\), and an edge \(xy\) in \(G(H)\) iff some hyperedge \(e\in E\) contains both \(x\) and \(y\).

A vertex \(v\in V\) is an **ordinary cut-vertex** if \(G(H)-v\) is disconnected.

This implies: every hyperedge \(e\) not containing \(v\) lies entirely within a single component of \(H-v\) (because \(e\) would connect those vertices in the 2-section).  
However, it still allows “cross-edges through \(v\)”: hyperedges of the form \(\{v,a,b\}\) where \(a,b\) are in different components of \(H-v\).

### (B) Edge-supported 1-separator decomposition (what DP wants)

We say \(H\) admits an **edge-supported decomposition over a 1-separator \(v\)** if there exists a partition
\[
V\setminus\{v\} \;=\; P_1 \,\dot\cup\, P_2 \,\dot\cup\,\cdots\,\dot\cup\, P_k,\qquad k\ge 2,
\]
such that **every** hyperedge \(e\in E\) is contained in \(\{v\}\cup P_i\) for some \(i\).

Equivalently: there are no hyperedges meeting two different parts \(P_i,P_j\) (even if they also contain \(v\)).

This is strictly stronger than “\(v\) is an ordinary cut-vertex”.

## 1.4) 1-separator DP theorem (formal statement)

Let \(H=(V,E)\) be 3-uniform and suppose \(H\) admits an edge-supported decomposition over \(v\) into induced “pieces”
\[
V_i \;:=\; P_i\cup\{v\},\qquad H_i:=H[V_i]\quad(i=1,\dots,k).
\]
So \(V=\bigcup_i V_i\), \(V_i\cap V_j=\{v\}\) for \(i\ne j\), and every edge of \(H\) lies in exactly one \(H_i\).

Define boundary-conditioned independence numbers:
\[
\alpha_i^{\text{out}} := \alpha(H_i - v),\qquad
\alpha_i^{\text{in}} := \max\{|I|: I\subseteq V_i,\ I\text{ independent in }H_i,\ v\in I\}.
\]
(So \(\alpha_i^{\text{in}}\) counts \(v\) itself.)

### Theorem 1 (exact gluing formula for \(\alpha\) under an edge-supported 1-separator)

Under the hypotheses above,
\[
\alpha(H)\;=\;\max\Bigl\{\ \sum_{i=1}^k \alpha_i^{\text{out}},\ \ 1 + \sum_{i=1}^k(\alpha_i^{\text{in}}-1)\ \Bigr\}.
\]

*Proof (sketch, routine but important).*  
If an independent set \(I\subseteq V\) omits \(v\), then \(I\cap V_i\) is an independent set of \(H_i-v\), so \(|I|\le\sum_i \alpha_i^{\text{out}}\). Conversely, choosing maximizers \(I_i\subseteq V_i\setminus\{v\}\) and taking their disjoint union yields an independent set of \(H\) (no cross-edges), achieving \(\sum_i\alpha_i^{\text{out}}\).

If \(I\) includes \(v\), then for each \(i\), \(I\cap V_i\) is an independent set of \(H_i\) containing \(v\), so \(|I\cap V_i|\le \alpha_i^{\text{in}}\). Summing over \(i\) counts \(v\) exactly \(k\) times, so \(|I| \le 1+\sum_i(\alpha_i^{\text{in}}-1)\). Conversely, choose maximizers in each piece containing \(v\) and glue them: their union is independent (again no cross-edges) and has size \(1+\sum_i(\alpha_i^{\text{in}}-1)\). ∎

### Theorem 1' (dual formula for \(\tau\))

Define \(\tau_i^{\text{out}} := \tau(H_i - v)\) and \(\tau_i^{\text{in}} := \min\{|T|: T\subseteq V_i,\ T\text{ hits all edges of }H_i,\ v\in T\}\).
Then
\[
\tau(H)\;=\;\min\Bigl\{\ \sum_{i=1}^k \tau_i^{\text{out}},\ \ 1 + \sum_{i=1}^k(\tau_i^{\text{in}}-1)\ \Bigr\}.
\]

## 1.5) Ceiling bookkeeping for a cut-vertex reduction (where rounding bites)

Let \(n:=|V|\) and \(n_i:=|V_i|=|P_i|+1\). Then
\[
n = 1 + \sum_{i=1}^k (n_i-1).
\]

Fix the pointwise target function
\[
g(t):=\left\lceil \frac{5t}{9}\right\rceil.
\]
Because \(\alpha(H)\in\mathbb Z\), the pointwise inequality \(\alpha(H)\ge 5|V(H)|/9\) is equivalent to \(\alpha(H)\ge g(|V(H)|)\).

Throughout this section we assume a **minimal counterexample** setup: \(H=H(A)\) for some `(4,5)` set \(A\) with \(|A|=n\), such that \(\alpha(H)\le g(n)-1\) but every proper induced AP-subhypergraph \(H(A')\) (for a proper nonempty subset \(A'\subsetneq A\)) satisfies \(\alpha(H(A'))\ge g(|A'|)\).

### Lemma 2 (sum of ceilings vs ceiling of sums)

For any reals \(x_i\),
\[
\sum_i \lceil x_i\rceil \ \ge\ \left\lceil \sum_i x_i\right\rceil.
\]
In particular,
\[
\sum_i \left\lceil\frac{5(n_i-1)}{9}\right\rceil
\ \ge\
\left\lceil\frac{5(n-1)}{9}\right\rceil.
\]

### Rounding gap for adding the separator vertex

We need to compare \(\lceil 5(n-1)/9\rceil\) with \(\lceil 5n/9\rceil\).
Write \(n=9q+r\) with \(r\in\{0,\dots,8\}\). Then:
\[
\left\lceil\frac{5n}{9}\right\rceil
= 5q + \left\lceil\frac{5r}{9}\right\rceil,\qquad
\left\lceil\frac{5(n-1)}{9}\right\rceil
= 5q + \left\lceil\frac{5(r-1)}{9}\right\rceil
\]
(interpreting \(r-1\) mod 9 with the corresponding \(q\) adjustment).
Therefore
\[
\left\lceil\frac{5n}{9}\right\rceil - \left\lceil\frac{5(n-1)}{9}\right\rceil
\in\{0,1\}.
\]
So deleting a vertex can drop the ceiling bound by **at most 1**.

### Reduction Lemma 3 (no edge-supported 1-separator in a minimal counterexample) — AUDITED

Assume \(H\) admits an **edge-supported 1-separator decomposition** over a vertex \(v\) with blocks \(B_1,\dots,B_k\) (\(k\ge 2\)) as in §1.3(B). Let \(m_i:=|B_i|\) and \(H_i:=H[B_i\cup\{v\}]\).

Define boundary numbers (audit notation):
\[
a_i := \alpha(H_i-v)=\alpha(H[B_i]),\qquad
b_i := \max\{|I\cap B_i|:\ I\text{ independent in }H_i,\ v\in I\}.
\]
Then \(0\le b_i\le a_i\) and
\[
\alpha(H)=\max\Bigl(\sum_i a_i,\ 1+\sum_i b_i\Bigr).
\]

**Key inductive bounds from minimality.**

- Since \(B_i\) is a proper subset of \(A\), we have
  \[
  a_i=\alpha(H(B_i))\ge g(m_i).
  \]
- If \(b_i<a_i\), then \(\alpha(H_i)=a_i\) (since \(\alpha(H_i)=\max(a_i,1+b_i)\) and \(1+b_i\le a_i\)). Minimality applied to the strictly smaller set \(B_i\cup\{v\}\) gives
  \[
  a_i=\alpha(H_i)\ge g(m_i+1).
  \]
  This is the **critical upgrade**: in the regime \(b_i<a_i\), one must use \(g(m_i+1)\), not merely \(g(m_i)\).

**Conclusion.** In all three cases (all \(b_i=a_i\); all \(b_i<a_i\); mixed) one derives \(\alpha(H)\ge g(n)\), contradicting minimal counterexample status. Therefore a size-minimal counterexample admits **no** edge-supported 1-separator decomposition.

**Important non-claim.** This does **not** rule out an *ordinary* cut vertex (Berge / 2-section) since crossing edges \(\{v,x,y\}\) with \(x,y\) in different components of \(H-v\) destroy the piecewise calculus.

**Audit reference.** `verification/audits/cut-vertex-separator-audit.md` (§2 Steps C–F, and the “critical repair” note in Step D).

## 2) A warning: naive merge inequalities can be wrong

If one ignores boundary compatibility, it’s tempting to assert bounds like:

- “\(\alpha(H)\ge \alpha(H_1)+\alpha(H_2)-|S|\)” (always choose optimal independent sets in each side and merge).

This is **not valid** in general because the optimal independent sets on each side might require different boundary states.

### Toy counterexample (boundary incompatibility)

Let \(S=\{s\}\) be a single shared vertex.

- In \(H_1\), suppose the unique maximum independent set forces \(s\in I_1\).
- In \(H_2\), suppose the unique maximum independent set forces \(s\notin I_2\).

Then \(\alpha(H_1)=a\), \(\alpha(H_2)=b\), but \(\alpha(H)\) may be strictly less than \(a+b-1\), because no merged independent set can simultaneously realize both optima.

In real A.P.-hypergraphs, this happens frequently: endpoint/midpoint roles force certain vertices in/out locally, and gluing forces a consistent choice.

### Self-similar family as a positive example (DP is necessary, not optional)

For the self-similar construction \(S_K\), each new gadget copy admits “local” independent-set increments of 5 or 6 depending on the 2-bit boundary state. The global optimum is governed by a 4-state DP; a naive “always take the 6” strategy fails because the boundary state needed for 6 cannot persist across steps.

See:
- `theory/known_results/self_similar_analysis.md`

## 3) Minimal-counterexample separators (rounding constraints)

In a minimal counterexample argument for
\[
\alpha(H(A))\ge \left\lceil\frac{5n}{9}\right\rceil,
\]
separator decompositions often lose a rounding unit. The reduction-table tool records the exact ceiling arithmetic needed to control this loss:

- `data/reduction_table.json` (generated by `computational/experiments/reduction_table.py`)

The store draft contains useful “cut-vertex” rounding-tightness observations:

- **Draft input**: `/cursor/stores/self/internal/minimal-counterexample-lemmas-draft.md` (see Lemma 7A/7B there).

## 4) What to do next (Phase III)

- Develop a library of **local separator lemmas** that guarantee *strict* slack in the ceiling bound, ruling out cut vertices / 2-separators in a minimal counterexample except in very specific mod‑9 cases.
- Translate those local lemmas into a boundary-state DP similar to the self-similar gadget chain, but now as a proof tool (showing any separator forces enough slack to beat \(\lceil 5n/9\rceil-1\)).

## 5) Starting 2-separator boundary inequalities (Phase IV draft)

Let \(S=\{u,v\}\). A **2-separator gluing** is the edge-supported decomposition version of “remove two vertices and the hypergraph splits,” i.e.:

- \(V(H)\setminus S = B_1\sqcup\cdots\sqcup B_k\) with \(k\ge 2\), \(B_i\neq\emptyset\),
- every hyperedge of \(H\) is contained in \(B_i\cup S\) for some \(i\).

Write \(H_i := H[B_i\cup S]\) and \(m_i:=|B_i|\), so
\[
|V(H)| = n = 2+\sum_{i=1}^k m_i,\qquad |V(H_i)| = m_i+2<n.
\]

### 5.1) Exact 4-state DP gluing formulas (edge-supported 2-separator)

There are exactly 4 boundary states \(\sigma\subseteq S\):
\[
00:=\emptyset,\quad 10:=\{u\},\quad 01:=\{v\},\quad 11:=\{u,v\}.
\]

Define, for each piece \(H_i\), the boundary-conditioned values:
\[
\alpha_i(\sigma):=\max\{|I|:\ I\subseteq V(H_i)\text{ independent in }H_i,\ I\cap S=\sigma\},
\]
\[
\tau_i(\sigma):=\min\{|T|:\ T\subseteq V(H_i)\text{ hits all edges of }H_i,\ T\cap S=\sigma\}.
\]

Because there are no cross-piece edges, gluing is exact:

- **Independence gluing (exact)**:
  \[
  \alpha(H)=\max_{\sigma\subseteq S}\left(\sum_{i=1}^k \alpha_i(\sigma) - (k-1)|\sigma|\right).
  \]
  (Subtract \((k-1)|\sigma|\) to correct the \(k\)-fold overcount of the shared boundary vertices.)

- **Transversal gluing (exact)**:
  \[
  \tau(H)=\min_{\sigma\subseteq S}\left(\sum_{i=1}^k \tau_i(\sigma) - (k-1)|\sigma|\right).
  \]

### Connection to the self-similar hinge \(\{101,119\}\)

In the self-similar chain, the overlap \(S=\{101,119\}\) is exactly a 2-separator between consecutive gadget copies. The computed 4×4 transition table in `theory/known_results/self_similar_analysis.md` is precisely the \(\alpha_i(\sigma)\) data for that hinge (with a slight “new vertices” normalization).

### 5.2) Minimality + ceiling arithmetic: what profiles can be tight?

Let \(g(t):=\lceil 5t/9\rceil\). In a size-minimal counterexample, \(\alpha(H)\le g(n)-1\), while every proper induced AP-subhypergraph satisfies \(\alpha\ge g(\cdot)\).

For a 2-separator gluing over \(S=\{u,v\}\), let \(H-S\) denote the induced subhypergraph on \(V\setminus S\). Since the class is hereditary and \(|V\setminus S|=n-2\), minimality gives
\[
\alpha(H-S)\ge g(n-2).
\]
Under the edge-supported hypothesis, \(H-S\) is the disjoint union of the pieces \(H[B_i]\), so
\[
\alpha(H-S)=\sum_{i=1}^k \alpha_i(00)\ \ge\ g(n-2).
\]
Thus the boundary state \(00\) already guarantees \(\alpha(H)\ge g(n-2)\).

The reduction table `data/reduction_table.json` for \(r=2\) says the minimal \(t=t(r=2,n\bmod 9)\) with
\[
g(n-2)+t\ge g(n)
\]
is:

- \(t=2\) when \(n\equiv 2\pmod 9\),
- \(t=1\) for every other residue class.

So in a minimal counterexample with an edge-supported 2-separator:

- if \(n\not\equiv 2\pmod 9\), then \(g(n-2)=g(n)-1\), hence
  \[
  \alpha(H)\ge g(n-2)=g(n)-1,
  \]
  and since \(\alpha(H)\le g(n)-1\), we must have **equality**:
  \[
  \alpha(H)=\sum_i\alpha_i(00)=g(n)-1.
  \]
  In particular, **the global maximizing DP state can be chosen as \(00\)** (it may tie with others, but none may exceed it).

- if \(n\equiv 2\pmod 9\), then \(g(n-2)=g(n)-2\). The state \(00\) only guarantees \(\alpha(H)\ge g(n)-2\). A counterexample could still have \(\alpha(H)=g(n)-1\) by gaining **exactly one** unit from a boundary state involving \(u\) and/or \(v\) (i.e. \(10\), \(01\), or \(11\)), but it still cannot reach \(g(n)\).

This is a **profile filter**: it does not prove such 2-separators exist in a counterexample, but it tells us what “tightness patterns” must occur if they do.

### 5.3) Explicit comparison: self-similar hinge vs minimal-counterexample 2-separator profiles

For the self-similar chain \(S_K\), the hinge \(S=\{101,119\}\) comes with a computed 4×4 transition table on the 11-point gadget \(O\) (reproduced by `scripts/verify_gadget_dp_table.py`, see `data/certificates/gadget-dp-table-certificate-*.json`).

The key qualitative point for tightness:

- In the self-similar extremal family, the **optimal DP path uses a nonzero boundary state** at the hinge to achieve the \(+5\) per gadget increment (e.g. the base layer achieves \(\alpha=7\) only for outgoing states \(01,10,11\), and subsequent layers’ best “new-vertex” increments are \(5\) precisely in nonzero incoming states).

Contrast: in a minimal counterexample with an edge-supported 2-separator and \(n\not\equiv 2\pmod 9\), the arithmetic above forces that state \(00\) already achieves \(\alpha=g(n)-1\). So the **hard profile** is “\(00\)-tight”: the optimum can avoid *both* separator vertices without losing size.

### 5.4) A concrete (4,5) example with an edge-supported 2-separator (not self-similar-like)

To avoid overclaiming, here is an explicit small `(4,5)` example where an edge-supported 2-separator exists, but the structure is not the self-similar gadget chain.

Let
\[
A=\{136,200,243,246,249,286,596,1056\}
\]
(a subset of the Ma–Tang 14-point base set, hence `(4,5)`).
Its AP-edges are:
\[
\{136,596,1056\},\ \{200,243,286\},\ \{243,246,249\}.
\]
Take separator \(S=\{u,v\}=\{136,200\}\) and blocks
\[
B_1=\{243,246,249,286\},\quad B_2=\{596,1056\}.
\]
Then every edge lies in \(B_1\cup S\) or \(B_2\cup S\), so this is an edge-supported 2-separator gluing with \(k=2\).

Boundary-conditioned values (by exhaustive computation on each piece) are:

- for \(H_1=H[B_1\cup S]\) (6 vertices, edges \(\{200,243,286\}\), \(\{243,246,249\}\)):
  \[
  \alpha_1(00)=3,\ \alpha_1(10)=4,\ \alpha_1(01)=4,\ \alpha_1(11)=5;
  \]
- for \(H_2=H[B_2\cup S]\) (4 vertices, edge \(\{136,596,1056\}\)):
  \[
  \alpha_2(00)=2,\ \alpha_2(10)=2,\ \alpha_2(01)=3,\ \alpha_2(11)=3.
  \]

The gluing formula gives global values by state:
\[
\alpha_{00}=5,\ \alpha_{10}=5,\ \alpha_{01}=6,\ \alpha_{11}=6,
\]
so \(\alpha(H(A))=6\) (here \(g(8)=5\), so this example is not tight; it is only meant to demonstrate a genuinely different 2-separator profile).

### What’s missing (OPEN)

For a general minimal-counterexample proof one would like inequalities of the form:

- if a 2-separator splits off a subpiece of size \(m\), then (depending on the boundary state \(\sigma\)) that piece contributes at least \(\lceil 5m/9\rceil + \text{(state-dependent slack)}\).

The key difficulty is to control the ceiling loss uniformly over the 4 states \(\sigma\subseteq\{u,v\}\), and to show that at least one state yields enough slack to contradict minimality.

Developing those state-by-state slack lemmas (and identifying the few residue classes where slack can vanish) is the Phase IV goal.

### Caution: do not overclaim about 2-separators

Any blanket statement like “a minimal counterexample has no 2-separator” is **not** credible: the self-similar extremal family itself is built from a 2-vertex hinge and attains the \(5/9\) density line. The realistic target is to classify which hinge types / boundary-state patterns are compatible with tightness, and rule out only the *bad* patterns by showing they force slack in every feasible boundary state.

### Pointer (Phase V): slack/deficit viewpoint

For a more quantitative “slack budget” approach (including the mod‑9 slack table \(s(m)=9\lceil 5m/9\rceil-5m\), candidate theorems T1–T3, and targeted profile examples), see:

- `theory/lemmas/two_separator_slack.md`
