---
cursor:
  subagentId: "bc-d8bebd6e-598a-53ca-9d5f-41f551b45ae7"
---

## Setup (definitions + the “minimal counterexample” hypothesis)

Let \(A\subset\mathbb R\) be a \((4,5)\)-set of size \(|A|=n\). Let \(H(A)\) be the A.P.-hypergraph on vertex set \(A\) whose edges are the 3-term arithmetic progressions in \(A\). For weak Sidon \(A\) (in particular for \((4,5)\)-sets), Ma–Tang show
\[
h(A)=\alpha(H(A)),
\]
where \(h(A)\) is the maximum size of a Sidon subset of \(A\), equivalently the maximum size of a 3-term-AP-free subset, and \(\alpha(\cdot)\) is the independence number of a 3-uniform hypergraph.

### The conjectured \(5/9\) lower bound (working formulation)

Write
\[
g(n)\;:=\;\left\lceil \frac{5n}{9}\right\rceil.
\]
The “\(5/9\) conjecture” is taken here as the pointwise statement:
\[
\textbf{(C\(_{5/9}\))}\qquad \forall\,(4,5)\text{-sets }A \text{ with }|A|=n,\quad \alpha(H(A))\ge g(n).
\]

### Minimal counterexample

Assume for contradiction that \(\textbf{(C\(_{5/9}\))}\) is false, and fix a counterexample \(A\) with \(|A|=n\) **minimal** (among all counterexamples, minimize \(|A|\)). Let \(H:=H(A)\).

Then:
- \(A\) is a \((4,5)\)-set, hence any subset \(A'\subseteq A\) is also a \((4,5)\)-set.
- By counterexample: \(\alpha(H)\le g(n)-1\).
- By minimality: for every \(A'\subset A\) with \(|A'|=m<n\), we have \(\alpha(H(A'))\ge g(m)\).

All reductions below use only these facts plus basic ceiling arithmetic. (Linearity/\(F_7\)-freeness of \(H(A)\) is not needed unless explicitly stated.)

---

## Ceiling arithmetic facts (used repeatedly)

For real \(x,y\):
- \(\lceil x\rceil \ge x\).
- \(\lceil x\rceil + \lceil y\rceil \ge \lceil x+y\rceil\).
- \(\lceil x+y\rceil \le \lceil x\rceil + \lceil y\rceil\).

For \(g(n)=\lceil 5n/9\rceil\), write \(n=9q+r\) with \(0\le r\le 8\). Then
\[
g(n)=5q+c(r),\qquad c(r):=\left\lceil\frac{5r}{9}\right\rceil,
\]
and explicitly
\[
\begin{array}{c|ccccccccc}
r & 0&1&2&3&4&5&6&7&8\\ \hline
c(r) & 0&1&2&2&3&3&4&4&5
\end{array}
\]

---

## Lemma 1 (rigorous): minimal \(n\) satisfies \(n\bmod 9\in\{1,2,4,6,8\}\)

### Theorem (mod-9 restriction for minimal counterexample size)

Under the minimal counterexample setup above, the minimal size \(n=|A|\) must satisfy
\[
n\bmod 9\in\{1,2,4,6,8\}.
\]
Equivalently, \(g(n)=g(n-1)+1\).

### Proof (careful, via ceiling jump)

Fix any vertex \(v\in A\), and set \(A':=A\setminus\{v\}\), so \(|A'|=n-1\). Then \(A'\) is a \((4,5)\)-set, hence by minimality
\[
\alpha(H(A'))\ge g(n-1).
\]
Also any independent set in \(H(A')\) is still independent in \(H(A)\) (we only add the vertex \(v\) and any edges incident to it), so
\[
\alpha(H(A))\;\ge\;\alpha(H(A'))\;\ge\; g(n-1).
\]
Since \(A\) is a counterexample, \(\alpha(H(A))\le g(n)-1\). Therefore
\[
g(n-1)\;\le\; g(n)-1,
\]
which forces \(g(n)\ge g(n-1)+1\).

On the other hand, \(g(n)\le g(n-1)+1\) always holds because
\[
g(n)=\left\lceil \frac{5(n-1)}{9}+\frac{5}{9}\right\rceil \le \left\lceil \frac{5(n-1)}{9}\right\rceil + \left\lceil \frac{5}{9}\right\rceil = g(n-1)+1.
\]
Hence \(g(n)=g(n-1)+1\).

Now write \(n=9q+r\) with \(0\le r\le 8\). If \(r\neq 0\), then \(n-1=9q+(r-1)\) and the jump condition becomes \(c(r)=c(r-1)+1\). If \(r=0\), then \(n-1=9(q-1)+8\), and the jump condition becomes \(c(0)=c(8)-4\), which also matches the tabulated values.

Inspecting the table for \(c(r)\), we see \(c(r)-c(r-1)=1\) exactly when \(r\in\{1,2,4,6,8\}\) (and \(0\) when \(r\in\{3,5,7\}\), while the \(r=0\) case also yields no jump). Thus \(r=n\bmod 9\) lies in \(\{1,2,4,6,8\}\), as claimed. ∎

---

## Lemma 2: no isolated vertex in \(H(A)\)

### Theorem

In the minimal counterexample setup, \(H(A)\) has **no isolated vertex** (a vertex contained in no hyperedge).

### Proof

Suppose \(v\in V(H)\) is isolated. Then every independent set in \(H-v\) remains independent in \(H\), and we can always add \(v\), so
\[
\alpha(H)=\alpha(H-v)+1.
\]
By minimality, \(H-v=H(A\setminus\{v\})\) satisfies \(\alpha(H-v)\ge g(n-1)\). Therefore
\[
\alpha(H)\ge g(n-1)+1.
\]
By Lemma 1, \(g(n)=g(n-1)+1\), hence \(\alpha(H)\ge g(n)\), contradicting that \(A\) is a counterexample (\(\alpha(H)\le g(n)-1\)). ∎

---

## Lemma 3: \(H(A)\) is connected (no disconnected components)

### Theorem

In the minimal counterexample setup, \(H(A)\) is **connected** as a hypergraph (i.e., cannot be written as a disjoint union of two nonempty induced subhypergraphs with no edges between them).

### Proof

Suppose \(H\) has vertex-disjoint connected components \(H_1,\dots,H_t\) with \(t\ge 2\), vertex sets \(V_i\), and \(|V_i|=n_i\) so that \(\sum_i n_i=n\). Each \(A_i:=V_i\subset A\) is a \((4,5)\)-set, hence by minimality
\[
\alpha(H_i)=\alpha(H(A_i))\ge g(n_i)\quad\text{for all }i.
\]
Independence number is additive over components, so
\[
\alpha(H)=\sum_{i=1}^t \alpha(H_i)\;\ge\;\sum_{i=1}^t g(n_i).
\]
Using \(\lceil x\rceil+\lceil y\rceil\ge \lceil x+y\rceil\) repeatedly,
\[
\sum_{i=1}^t g(n_i)=\sum_{i=1}^t \left\lceil \frac{5n_i}{9}\right\rceil \;\ge\; \left\lceil \frac{5\sum_i n_i}{9}\right\rceil=\left\lceil \frac{5n}{9}\right\rceil=g(n).
\]
So \(\alpha(H)\ge g(n)\), contradicting that \(A\) is a counterexample. ∎

---

## Lemma 4: no isolated 3-vertex edge component

### Theorem

In the minimal counterexample setup, \(H(A)\) has no connected component consisting of exactly one edge on three vertices (an “isolated edge component”).

### Proof

Assume \(H\) has a component \(C\) with \(V(C)=\{x,y,z\}\) and \(E(C)=\{\{x,y,z\}\}\). Then \(\alpha(C)=2\) (any two vertices are independent; all three are not).

Let \(H':=H-V(C)\) be the induced subhypergraph on the remaining \(n-3\) vertices. Then \(\alpha(H)=\alpha(H')+\alpha(C)=\alpha(H')+2\).

By minimality, \(H'=H(A\setminus V(C))\) satisfies \(\alpha(H')\ge g(n-3)\), hence
\[
\alpha(H)\ge g(n-3)+2.
\]
Finally, by ceiling subadditivity,
\[
g(n)=\left\lceil \frac{5(n-3)}{9}+\frac{15}{9}\right\rceil
\le \left\lceil \frac{5(n-3)}{9}\right\rceil+\left\lceil \frac{15}{9}\right\rceil
=g(n-3)+2.
\]
Thus \(\alpha(H)\ge g(n)\), contradicting that \(A\) is a counterexample. ∎

---

## Lemma 5: a “two-leaf pendant edge” is forbidden (bridge-like attachment)

### Definition (pendant pair at a vertex)

Say an edge \(e=\{v,x,y\}\) is a **two-leaf pendant edge** if \(\deg(x)=\deg(y)=1\) (so \(x\) and \(y\) occur in no edges other than \(e\)); \(v\) may have arbitrary degree.

### Theorem

In the minimal counterexample setup, \(H(A)\) contains no two-leaf pendant edge.

### Proof

Suppose \(e=\{v,x,y\}\) is such an edge with \(\deg(x)=\deg(y)=1\). Consider the induced subhypergraph
\[
H':=H-\{v,x,y\},
\]
on \(n-3\) vertices. Let \(I'\) be a maximum independent set in \(H'\). Then \(I'\cup\{x,y\}\) is independent in \(H\): the only edge involving \(x\) or \(y\) is \(e\), and we are not taking \(v\). Hence
\[
\alpha(H)\ge \alpha(H')+2.
\]
By minimality, \(\alpha(H')\ge g(n-3)\), so \(\alpha(H)\ge g(n-3)+2\). As in Lemma 4, \(g(n)\le g(n-3)+2\), hence \(\alpha(H)\ge g(n)\), contradiction. ∎

---

## Lemma 6: degree-1 vertices are forbidden except possibly when \(n\equiv 2\pmod 9\)

### Theorem (conditional on \(n\bmod 9\))

In the minimal counterexample setup, if \(n\not\equiv 2\pmod 9\), then \(H(A)\) has minimum degree at least \(2\); equivalently, **no vertex has degree 1**.

When \(n\equiv 2\pmod 9\), the same reduction only yields \(\alpha(H)\ge g(n)-1\), so it does not by itself rule out degree-1 vertices.

### Proof (reduction by deleting the other two vertices of the unique incident edge)

Let \(x\in V(H)\) have \(\deg(x)=1\), and let its unique incident edge be \(e=\{x,y,z\}\).

Consider the induced subhypergraph \(H':=H-\{y,z\}\) on \(n-2\) vertices. In \(H'\), the vertex \(x\) is isolated (its only edge used \(y,z\)), so for any independent set \(I'\subseteq V(H')\setminus\{x\}\), the set \(I'\cup\{x\}\) is independent in \(H\). In particular, taking a maximum independent set of \(H'\),
\[
\alpha(H)\ge \alpha(H')+1.
\]
By minimality, \(\alpha(H')=\alpha(H(A\setminus\{y,z\}))\ge g(n-2)\), so
\[
\alpha(H)\ge g(n-2)+1. \qquad (\star)
\]

Now compare \(g(n)\) and \(g(n-2)\).
Writing \(n=9q+r\) and using the table for \(c(r)\), one checks:
- If \(r\neq 2\), then \(g(n)=g(n-2)+1\).
- If \(r=2\), i.e. \(n\equiv 2\pmod 9\), then \(g(n)=g(n-2)+2\).

Therefore:
- If \(n\not\equiv 2\pmod 9\), then \((\star)\) gives \(\alpha(H)\ge g(n)\), contradicting counterexample.
- If \(n\equiv 2\pmod 9\), then \((\star)\) gives only \(\alpha(H)\ge g(n)-1\), consistent with the counterexample inequality \(\alpha(H)\le g(n)-1\).
∎

### Obstacle note (why the \(n\equiv 2\pmod 9\) case is genuinely different at this level)

When \(n\equiv 2\pmod 9\), the ceiling jump over two steps is \(g(n)-g(n-2)=2\). The “delete two vertices and add back the leaf” move inherently recovers only \(+1\) in the independent set, so it cannot force a contradiction without additional structure (e.g., some forced extra slack from the local geometry of \(H(A)\), or a stronger reduction that recovers \(+2\) while deleting only 2 vertices).

Concrete arithmetic counterexample to the hoped-for rounding identity \(g(n)=g(n-2)+1\): take \(n=11\), then
\[
g(11)=\left\lceil \frac{55}{9}\right\rceil=7,\qquad g(9)=\left\lceil \frac{45}{9}\right\rceil=5,
\]
so \(g(11)=g(9)+2\), not \(+1\).

---

## Lemma 7 (proposed): constraints on cut-vertex decompositions (and why “no cut vertex” doesn’t follow just from minimality)

This section treats “cut vertex / bridge-like attachment” in the sense of vertex-connectivity of the hypergraph.

### Definition (cut vertex)

A vertex \(v\in V(H)\) is a **cut vertex** if the hypergraph \(H-v\) has at least two connected components.

### Lemma 7A (rigorous): any cut-vertex split must be ceiling-tight

Assume \(v\) is a cut vertex and \(H-v\) has components with vertex sets \(C_1,\dots,C_t\) (so \(t\ge 2\)), and sizes \(|C_i|=n_i\) with \(\sum_i n_i=n-1\).

Then
\[
\alpha(H)\;\ge\;\sum_{i=1}^t g(n_i)\;\ge\; g(n-1).
\]
Since Lemma 1 gives \(g(n)=g(n-1)+1\), the only way \(A\) can remain a counterexample (\(\alpha(H)\le g(n)-1=g(n-1)\)) is if **both** inequalities are tight:
\[
\alpha(H)=g(n-1)\qquad\text{and}\qquad \sum_{i=1}^t g(n_i)=g(n-1).
\]

#### Proof

Take an independent set in each component \(H[C_i]\); since there are no edges meeting two different \(C_i\)’s (in \(H-v\), hence also in \(H\) when we avoid \(v\)), the union is an independent set in \(H\) that avoids \(v\). Thus
\[
\alpha(H)\ge \sum_i \alpha(H[C_i]).
\]
By minimality, for each \(i\) the induced subhypergraph \(H[C_i]=H(A\cap C_i)\) satisfies \(\alpha(H[C_i])\ge g(n_i)\). Hence \(\alpha(H)\ge \sum_i g(n_i)\).

Finally, \(\sum_i g(n_i)=\sum_i \lceil 5n_i/9\rceil \ge \lceil 5\sum_i n_i/9\rceil = g(n-1)\).
∎

### Lemma 7B (useful specialization): two-block cut vertex forces an explicit mod-9 compatibility

In the special case \(t=2\) (so \(H-v\) splits into exactly two components of sizes \(a,b\) with \(a+b=n-1\)), Lemma 7A implies that a minimal counterexample can only have such a cut vertex if
\[
g(a)+g(b)=g(a+b)=g(n-1).
\]
Writing \(a\equiv r_1\pmod 9\), \(b\equiv r_2\pmod 9\) with \(0\le r_1,r_2\le 8\), and using \(g(m)=5\lfloor m/9\rfloor + c(m\bmod 9)\), this is equivalent to the **residue-pair constraint**
\[
c(r_1)+c(r_2)=5\cdot \mathbf 1_{r_1+r_2\ge 9} + c\bigl((r_1+r_2)\bmod 9\bigr),
\]
where \(c(\cdot)\) is the table above.

One can list all residue pairs \((r_1,r_2)\) with \(0\le r_1\le r_2\le 8\) that satisfy this ceiling-tightness; they are:
- **carry 0 ( \(r_1+r_2\le 8\) )**:
  - \((0,s)\) for any \(s\in\{0,1,2,3,4,5,6,7,8\}\),
  - \((1,1)\),
  - \((1,3)\),
  - \((1,7)\),
  - \((1,5)\),
  - \((3,3)\),
  - \((3,5)\).
- **carry 1 ( \(r_1+r_2\ge 9\) )**:
  - \((3,7)\),
  - \((5,5)\),
  - \((3,8)\),
  - \((4,7)\),
  - \((5,6)\),
  - \((5,7)\),
  - \((5,8)\),
  - \((6,7)\),
  - \((7,7)\),
  - \((7,8)\).

So: unless the two sides’ sizes fall into one of these mod-9 patterns, the mere existence of a cut vertex already contradicts minimality (because it would give \(\alpha(H)\ge g(n)\)).

### Why “cut vertices are forbidden” does not drop out automatically

Lemma 7A only shows that cut vertices force a ceiling-tight decomposition; it does **not** on its own forbid cut vertices, because the ceiling slack can be \(0\) for many residue splits (Lemma 7B).

Concrete obstacle example (pure rounding): take \(a=9\), \(b=1\), so \(n-1=a+b=10\). Then
\[
g(9)+g(1)=5+1=6=g(10).
\]
So even if \(H-v\) splits into sizes \(9\) and \(1\), the lower bound from “take independent sets on each side and union them” only forces \(\alpha(H)\ge g(n-1)\), not \(\ge g(n-1)+1=g(n)\). Any attempt to prove “no cut vertex” needs extra input beyond minimality + ceiling subadditivity (e.g., a structural lemma forcing additional slack, or a way to consistently realize the extra \(+1\) by sometimes using \(v\)).

---

## Questions for Rocket Sloth (targeted discussion prompts)

1. What is the **exact** conjectured statement in OPL’s notes: is it \(\alpha(H(A))\ge \lceil 5n/9\rceil\) as written here, or is there an additive constant/offset (e.g. \(\lceil (5n+c)/9\rceil\)) coming from base cases?
2. For the “degree-1 vertex” gap at \(n\equiv 2\pmod 9\): is there a known **AP-geometry** trick in \(H(A)\) (midpoints, order structure on \(A\), or linearity/\(F_7\)-free) that lets you delete \(2\) vertices but recover \(+2\) independent vertices?
3. Do we want “bridge-like attachment” lemmas stated purely for **arbitrary 3-uniform hypergraphs**, or restricted to the **Ma–Tang class** (linear, \(F_7\)-free, plus the midpoint bound \(m\le n-2\))?
4. In the cut-vertex situation, can we exploit the **ordered nature of \(A\subset\mathbb R\)** to show that at least one side of the split admits an independent set that can be chosen to be “compatible with including the cut vertex,” giving the missing \(+1\)?
5. Is there a preferred notion of “connectedness” for \(H(A)\) in the project (Berge-connected / 2-section graph connected / incidence graph connected)? The reductions above use the standard vertex-edge walk notion; if OPL uses another, we should restate Lemmas 3 and 7 accordingly.

