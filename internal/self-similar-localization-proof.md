---
cursor:
  subagentId: "bc-a955f40a-6328-5da9-a107-efed8de483ee"
---

## Cross-layer AP localization for the self-similar \(O+\varphi\) construction

### Statement

Let
\[
O=\{0,49,75,83,98,101,117,119,121,159,269\}\subset\mathbb Z,
\]
and
\[
\varphi(x)=101+\frac{18}{269}\,x.
\]
Write \(L_i:=\varphi^i(O)\) and \(S_K:=\bigcup_{i=0}^K L_i\).

**Theorem (AP-localization).** For every \(K\ge 0\), every 3-term arithmetic progression contained in \(S_K\) lies entirely in a single layer \(L_i\) for some \(0\le i\le K\).

Equivalently: the A.P.-hypergraph \(H(S_K)\) has no edge that uses vertices from two distinct layers, except insofar as the two overlap vertices \(L_i\cap L_{i+1}=\{\varphi^i(101),\varphi^i(119)\}\) may be labeled as belonging to either adjacent layer. Geometrically, every AP-edge is contained in some \(L_i\).

This closes the gap in the sketch of Lemma 2.2 in `internal/self-similar-analysis-draft.md`: that sketch treated only the two-layer union \(O\cup\varphi(O)\) with incomplete denominator bookkeeping, and incorrectly dismissed non-adjacent layers by disjointness alone (an AP may meet three pairwise-disjoint sets).

---

### 0. Preliminaries

**Arithmetic facts.** The integer \(269\) is prime, and \(\gcd(18,269)=1\). Write
\[
r:=\frac{18}{269},\qquad 1-r=\frac{251}{269},\qquad \alpha:=\frac{101}{1-r}=\frac{101\cdot 269}{251}=\frac{27169}{251}.
\]
The point \(\alpha\) is the unique fixed point of \(\varphi\). The closed form for iterates is
\[
\varphi^t(x)=\alpha+r^t(x-\alpha)\qquad(t\ge 0).
\]
Define the integer-valued map
\[
\delta(x):=251\,x-27169,
\]
so that \(x-\alpha=\delta(x)/251\). Explicit values on \(O\):

\[
\begin{array}{c|ccccccccccc}
x&0&49&75&83&98&101&117&119&121&159&269\\ \hline
\delta(x)&-27169&-14870&-8344&-6336&-2571&-1818&2198&2700&3202&12740&40350
\end{array}
\]

**269-adic valuations on \(O\).** Since \(\delta(x)\equiv -18x\pmod{269}\), one has \(269\mid\delta(x)\) if and only if \(269\mid x\). Thus for \(x\in O\),
\[
v_{269}(\delta(x))=
\begin{cases}
1 & \text{if }x\in\{0,269\},\\
0 & \text{otherwise.}
\end{cases}
\]
Explicitly \(\delta(0)=-101\cdot 269\) and \(\delta(269)=150\cdot 269\). In particular \(\delta(x)\ne 0\) for all \(x\in O\) (equivalently \(\alpha\notin O\)).

**Overlap reminder** (from the companion draft, Lemmas 1.2–1.3). Adjacent layers meet in exactly two points,
\[
L_i\cap L_{i+1}=\{\varphi^i(101),\varphi^i(119)\}=\{\varphi^{i+1}(0),\varphi^{i+1}(269)\},
\]
and \(L_i\cap L_j=\emptyset\) whenever \(|i-j|\ge 2\). Overlap points admit two layer labels; all other points of \(S_K\) have a unique layer index.

**Affine invariance.** If \(f(x)=ux+v\) with \(u\ne 0\), then \(\{p,q,s\}\) is a 3-term AP iff \(\{f(p),f(q),f(s)\}\) is. In particular each \(\varphi^{\pm t}\) preserves the AP relation, and \(\varphi^t\) is a hypergraph isomorphism \(H(O)\cong H(L_t)\).

---

### 1. Reduction to a normalized Diophantine problem

Let \(\{p,q,s\}\subset S_K\) be a 3-term AP. Choose labels \(p=\varphi^i(a)\), \(q=\varphi^j(b)\), \(s=\varphi^k(c)\) with \(a,b,c\in O\) and integers \(0\le i\le j\le k\le K\) (if a point lies in an overlap, choose either valid label).

Apply \(\varphi^{-i}\). The image is a 3-term AP in \(S_{K-i}\) with labels
\[
\varphi^0(a),\qquad \varphi^{m}(b),\qquad \varphi^{n}(c),
\]
where \(m:=j-i\ge 0\) and \(n:=k-i\ge m\). So it is enough to prove:

> **Normalized claim.** If \(a,b,c\in O\) and \(0\le m\le n\) are such that the three points
> \[
> P=\alpha+r^0(a-\alpha),\quad
> Q=\alpha+r^{m}(b-\alpha),\quad
> S=\alpha+r^{n}(c-\alpha)
> \]
> form a 3-term AP, then \(\{P,Q,S\}\) is contained in a single layer \(L_t\) for some \(t\in\{0,m,n\}\).

(If \(m=n=0\), all three labels are already in \(L_0\), and we are done.)

Translating by \(-\alpha\) (which preserves APs) and multiplying by \(251\), the three numbers \(\delta(a)\), \(r^{m}\delta(b)\), \(r^{n}\delta(c)\) form a 3-term AP over \(\mathbb R\). Equivalently, one of the three is the average of the other two. This yields exactly three Diophantine cases:

\[
\begin{align}
\textbf{(M1)}\quad & 2\,r^{m}\,\delta(b)=\delta(a)+r^{n}\,\delta(c),\\
\textbf{(M2)}\quad & 2\,\delta(a)=r^{m}\,\delta(b)+r^{n}\,\delta(c),\\
\textbf{(M3)}\quad & 2\,r^{n}\,\delta(c)=\delta(a)+r^{m}\,\delta(b).
\end{align}
\]

Clearing denominators by multiplying through by \(269^{n}\) gives the integer equations

\[
\begin{align}
\textbf{(M1)}\quad & 2\cdot 18^{m}\cdot 269^{n-m}\,\delta(b)=269^{n}\,\delta(a)+18^{n}\,\delta(c),\\
\textbf{(M2)}\quad & 2\cdot 269^{n}\,\delta(a)=18^{m}\cdot 269^{n-m}\,\delta(b)+18^{n}\,\delta(c),\\
\textbf{(M3)}\quad & 2\cdot 18^{n}\,\delta(c)=269^{n}\,\delta(a)+18^{m}\cdot 269^{n-m}\,\delta(b).
\end{align}
\]

---

### 2. Valuation forces \(n-m\in\{0,1\}\) and \(n\le 1\) or \(m=n=1\)

Throughout, \(v:=v_{269}\).

#### 2.1. Case (M1)

Rewrite (M1) as
\[
269^{n-m}\bigl(2\cdot 18^{m}\,\delta(b)-269^{m}\,\delta(a)\bigr)=18^{n}\,\delta(c).
\]
The right-hand side has valuation \(v(\delta(c))\in\{0,1\}\) (and is nonzero). The left-hand side has valuation at least \(n-m\). Therefore
\[
n-m\le v(\delta(c))\le 1,
\]
so \(n-m\in\{0,1\}\). Moreover, if \(n-m=1\) then necessarily \(v(\delta(c))=1\), i.e. \(c\in\{0,269\}\).

**Subcase \(n=m\).** The equation collapses to
\[
269^{m}\,\delta(a)=18^{m}\bigl(2\delta(b)-\delta(c)\bigr).
\]
Hence \(m\le v\bigl(2\delta(b)-\delta(c)\bigr)\). Direct evaluation over the finite set \(O\times O\) shows
\[
\max_{b,c\in O}\,v\bigl(2\delta(b)-\delta(c)\bigr)=1
\]
(the pairs attaining valuation \(1\) are \((b,c)\in\{(0,0),(0,269),(49,98),(159,49),(269,0),(269,269)\}\); none give valuation \(\ge 2\), and \(2\delta(b)-\delta(c)=0\) never occurs with a solution for \(a\in O\)). Consequently \(m\le 1\). Combined with the standing assumption that we are past the trivial same-layer case, the only remaining possibility in this subcase is
\[
(m,n)=(1,1).
\]

**Subcase \(n=m+1\).** Then \(c\in\{0,269\}\). Write \(\delta(c)=269\cdot d_c\) with \(d_0=-101\) and \(d_{269}=150\). Substituting and cancelling one factor of \(269\) yields
\[
269^{m}\,\delta(a)=18^{m}\bigl(2\delta(b)-18\,d_c\bigr).
\]
For every \(b\in O\) and both choices of \(c\), one has \(v\bigl(2\delta(b)-18\,d_c\bigr)=0\). The right-hand side therefore has valuation \(0\), while the left-hand side has valuation \(m+v(\delta(a))\ge m\). This forces \(m=0\), i.e.
\[
(m,n)=(0,1).
\]
(In particular there are **no** solutions of (M1) with \(n=m+1\) and \(m\ge 1\).)

#### 2.2. Case (M2)

Rewrite (M2) as
\[
269^{n-m}\bigl(2\cdot 269^{m}\,\delta(a)-18^{m}\,\delta(b)\bigr)=18^{n}\,\delta(c).
\]
The same valuation comparison gives \(n-m\le v(\delta(c))\le 1\).

**Subcase \(n=m\).** Then
\[
2\cdot 269^{m}\,\delta(a)=18^{m}\bigl(\delta(b)+\delta(c)\bigr),
\]
so \(m\le v\bigl(\delta(b)+\delta(c)\bigr)\). Over \(O\times O\),
\[
\max_{b,c\in O}\,v\bigl(\delta(b)+\delta(c)\bigr)=1,
\]
attained only at pairs in \(\{0,269\}^2\). Thus again \(m\le 1\), and the only nontrivial possibility is \((m,n)=(1,1)\).

**Subcase \(n=m+1\).** Then \(c\in\{0,269\}\) and
\[
2\cdot 269^{m}\,\delta(a)=18^{m}\bigl(\delta(b)+18\,d_c\bigr).
\]
For all \(b\in O\) one has \(v\bigl(\delta(b)+18\,d_c\bigr)=0\), so the right-hand side has valuation \(0\) while the left has valuation \(\ge m\). Hence \(m=0\), i.e. only \((m,n)=(0,1)\).

#### 2.3. Case (M3)

Rewrite (M3) as
\[
18^{m}\bigl(2\cdot 18^{n-m}\,\delta(c)-269^{n-m}\,\delta(b)\bigr)=269^{n}\,\delta(a).
\]
The right-hand side has valuation \(n+v(\delta(a))\ge n\). On the left, \(18^{m}\) is coprime to \(269\).

- If \(n-m\ge 2\), then \(v\bigl(269^{n-m}\delta(b)\bigr)\ge n-m\ge 2>1\ge v\bigl(2\cdot 18^{n-m}\delta(c)\bigr)\), so the difference in parentheses has valuation \(v(\delta(c))\le 1\). The left-hand side then has valuation \(\le 1\), contradicting \(\ge n\ge n-m\ge 2\).
- If \(n-m=1\), the same comparison forces \(v(\delta(c))=1\) (else the parenthesis has valuation \(0\), while the right side needs valuation \(\ge n=m+1\ge 1\)), so \(c\in\{0,269\}\). Substituting \(\delta(c)=269\,d_c\) and cancelling one \(269\) gives
  \[
  269^{m}\,\delta(a)=18^{m}\bigl(36\,d_c-\delta(b)\bigr).
  \]
  For all \(b\in O\) and both \(c\in\{0,269\}\), one has \(v(36\,d_c-\delta(b))=0\), forcing \(m=0\). Thus only \((m,n)=(0,1)\).
- If \(n=m\), then
  \[
  269^{m}\,\delta(a)=18^{m}\bigl(2\delta(c)-\delta(b)\bigr),
  \]
  which is identical in form to the \(n=m\) subcase of (M1) (with \(b\leftrightarrow c\)). The same bound \(m\le 1\) applies, leaving only \((m,n)=(1,1)\) as a nontrivial possibility.

#### 2.4. Conclusion of the valuation step

For every midpoint case, the only pairs \((m,n)\ne(0,0)\) that can occur are
\[
(m,n)\in\bigl\{(0,1),\,(1,1)\bigr\}.
\]
In particular:

- no AP can meet three layers whose index span is \(\ge 2\) after normalization;
- no AP can place two points in layer \(0\) and one point in layer \(n\ge 2\);
- no AP can place one point in layer \(0\) and two points in layer \(m\ge 2\).

All that remains is a finite check of the two surviving pairs against the \(11\)-element set \(O\).

---

### 3. Finite check of the reduced cases \((m,n)\in\{(0,1),(1,1)\}\)

The checks below are exhaustive over \(a,b,c\in O\) (at most \(3\cdot 11^3=3993\) midpoint/equation tests per pair \((m,n)\); in practice the valuation constraints shrink this further). Every solution is recorded and classified geometrically.

#### 3.1. The pair \((m,n)=(0,1)\)

Layers involved: \(L_0\) and \(L_1\). Valuation forces \(c\in\{0,269\}\).

**Nondegenerate solutions** (three distinct geometric points), up to swapping the roles among (M1)–(M3):

| Equation data | Geometric triple | Contained in |
|---|---|---|
| (M1) \(a=49,b=75,c=0\) | \(\{49,75,101\}\) | \(L_0=O\) |
| (M2) \(a=75,b=49,c=0\) | same | \(L_0\) |
| (M1) \(a=83,b=101,c=269\) | \(\{83,101,119\}\) | \(L_0\) |
| (M2)/(M3) variants with \(\{83,101,119\}\) | same | \(L_0\) |
| (M3) \(a=117,b=121,c=269\) | \(\{117,119,121\}\) | \(L_0\) |
| (M3) \(a=121,b=117,c=269\) | same | \(L_0\) |

Each of these triples is a 3-term AP already inside \(O\) (matching the known edge list of \(H(O)\)). The higher-layer label appears only because \(101=\varphi(0)\) and \(119=\varphi(269)\) are overlap points; the third vertex (\(49\), \(75\), \(83\), \(117\), or \(121\)) lies in \(L_0\setminus L_1\), so the whole triple sits in \(L_0\).

**Degenerate solutions** are the constant triples \(\{101\}\) and \(\{119\}\) (overlap points written with two labels). These are not 3-term APs in the hypergraph sense (edges require three distinct vertices).

No solution of (M1)–(M3) at \((m,n)=(0,1)\) produces a triple that fails to lie in a single layer.

#### 3.2. The pair \((m,n)=(1,1)\)

Layers involved: one point labeled in \(L_0\) and two in \(L_1\). The governing equations are
\[
\begin{align}
\textbf{(M1)}\quad & 269\,\delta(a)=18\bigl(2\delta(b)-\delta(c)\bigr),\\
\textbf{(M2)}\quad & 2\cdot 269\,\delta(a)=18\bigl(\delta(b)+\delta(c)\bigr),\\
\textbf{(M3)}\quad & 269\,\delta(a)=18\bigl(2\delta(c)-\delta(b)\bigr).
\end{align}
\]

**Nondegenerate solutions:**

| Equation data | Geometric triple | Contained in |
|---|---|---|
| (M1) \(a=101,b=49,c=98\) | \(\bigl\{101,\varphi(49),\varphi(98)\bigr\}=\varphi(\{0,49,98\})\) | \(L_1\) |
| (M3) \(a=101,b=98,c=49\) | same | \(L_1\) |
| (M1) \(a=119,b=159,c=49\) | \(\bigl\{119,\varphi(159),\varphi(49)\bigr\}=\varphi(\{269,159,49\})\) | \(L_1\) |
| (M3) \(a=119,b=49,c=159\) | same | \(L_1\) |
| (M1) \(a=83,b=0,c=269\) | \(\{83,101,119\}\) | \(L_0\) |
| (M3) \(a=83,b=269,c=0\) | same | \(L_0\) |

Interpretation:

- The first two families are the images under \(\varphi\) of the APs \(\{0,49,98\}\) and \(\{49,159,269\}\) in \(O\). The label \(a\in\{101,119\}\) is the overlap presentation of \(\varphi(0)\) or \(\varphi(269)\); all three geometric points lie in \(L_1\).
- The third family is again the AP \(\{83,101,119\}\subset O=L_0\), with \(101=\varphi(0)\) and \(119=\varphi(269)\) written as layer-\(1\) labels.

**Degenerate solutions** are again the constants \(\{101\}\) and \(\{119\}\).

Equation (M2) at \((1,1)\) produces only the degenerate solutions (no distinct triple).

No solution at \((m,n)=(1,1)\) produces a genuinely cross-layer distinct AP.

#### 3.3. Why this finite check covers every \(K\)

The valuation step of §2 is uniform in \(n\) and \(m\): for every \(K\), every normalized cross-layer labeling with span \(n\ge 1\) is forced into \(\{(0,1),(1,1)\}\). Those two pairs involve only the layers \(L_0\) and \(L_1\) after normalization, hence only the fixed \(11\)-element set \(O\). No further \(K\)-dependent search is required, and replacing the argument by “check \(S_K\) for many \(K\)” would not be a substitute.

---

### 4. Assembly

Let \(\{p,q,s\}\subset S_K\) be any 3-term AP. Normalize so the minimal layer index is \(0\), obtaining parameters \((m,n)\) and base points \(a,b,c\in O\).

- If \(m=n=0\), the triple lies in \(L_0\).
- If \((m,n)\ne(0,0)\), then §2 forces \((m,n)\in\{(0,1),(1,1)\}\), and §3 shows every solution triple is geometrically contained in \(L_0\) or in \(L_1\).

Pushing forward by the normalizing map \(\varphi^{i}\) places the original triple in a single layer \(L_i\) or \(L_{i+1}\). This proves the Theorem for every \(K\ge 0\).

---

### 5. Consequence for the gadget decomposition

Combined with affine invariance, the Theorem yields:

> \(H(S_K)\) is the chain of \(K+1\) copies of the fixed \(11\)-vertex hypergraph \(H(O)\), where consecutive copies are glued by identifying the exit terminals \((101,119)\) of copy \(i\) with the entry terminals \((0,269)\) of copy \(i+1\), and **no additional edges** are created by the gluing.

This is precisely the structural input needed for the 2-boundary-state DP recurrence in `internal/self-similar-analysis-draft.md` (Section 3 onward). The present note supplies the missing cross-layer half of that input; it does not re-derive the local DP tables on \(O\), nor the weak-Sidon/\((4,5)\) verification for \(S_K\).

---

### 6. Checklist of what was proved vs. what remains external

| Claim | Status in this note |
|---|---|
| Overlap \(L_i\cap L_{i+1}\) has size \(2\); non-adjacent layers disjoint | Used as prior input (proved in the companion draft by the same \(269\)-divisibility) |
| Affine invariance of 3-APs | Proved (§0) |
| Valuation reduction to \((m,n)\in\{(0,1),(1,1)\}\) | Proved (§2), exact arithmetic |
| Finite classification of those two cases | Proved (§3), exhaustive on \(O\) |
| Every AP of \(S_K\) lies in one layer | Proved (§4) |
| Local edge list / DP tables of \(H(O)\) | Not reproved here |
| Each \(S_K\) is a \((4,5)\)-set / weak Sidon | Not addressed here |

---

### 7. Note on the obstruction that does *not* occur

A natural worry is that deep iterates \(\varphi^{n}(O)\) for large \(n\) could align with earlier layers to form a fresh AP (e.g. one point in \(L_0\), one in \(L_1\), one in \(L_n\)). The valuation identity
\[
269^{n-m}\mid 18^{n}\,\delta(c)
\]
(and its siblings) rules this out uniformly: the only admissible spans are \(n\le 1\) after normalization. There is therefore no “large-\(K\) surprise” and no need to obstruct the construction — localization holds for the given \(O\) and \(\varphi\).
