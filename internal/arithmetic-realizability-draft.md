---
cursor:
  subagentId: "bc-03f0d4c9-8516-51c7-bb9a-5091ae741d63"
---

## Arithmetic realizability constraints for \(H(A)\) from real-valued \((4,5)\)-sets

### Setup and what “realizable” should mean here

Let \(A\subset\mathbb R\) be a \((4,5)\)-set (equivalently every 4-subset has \(\ge 5\) distinct absolute differences). By Ma–Tang:

- \((4,5)\)-set \(\Rightarrow\) **weak Sidon**: all sums \(x+y\) with \(x<y\) are distinct.
- Define the **A.P.-hypergraph** \(H(A)\): vertex set \(A\); 3-uniform edges are 3-term AP triples.
- \(H(A)\) is **linear** (any two edges intersect in \(\le 1\) vertex).
- The **midpoint map is injective** in the weak Sidon setting: if \(\{u,m,w\}\in E(H(A))\) and \(m\) is the midpoint, then no other edge has midpoint \(m\). In particular \(m\le n-2\).

For arithmetic constraints it’s useful to work with the **midpoint-oriented** version:

- For each edge \(e=\{u,v,w\}\) in \(H(A)\), define \(\mu(e)\) to be the unique midpoint (the median in the coordinate order). Then the edge gives a linear equation
  \[
  x_u+x_w-2x_{\mu(e)}=0,
  \]
  where \(x_\bullet\) are the real coordinates of vertices.

So a “candidate AP-hypergraph” is more naturally a pair \((H,\mu)\) where \(H\) is 3-uniform and \(\mu:E(H)\to V(H)\) is an injective map with \(\mu(e)\in e\) (a system of distinct representatives for edges), and realizability means: there exists an injective labeling \(x:V(H)\to\mathbb R\) such that for every \(e=\{u,v,w\}\),
the vertex \(\mu(e)\) is the midpoint of the other two.

This note records **necessary conditions** on \((H,\mu)\) that come from arithmetic + weak Sidon, not just from linearity / \(F_7\)-freeness.

---

## Linear-algebra viewpoint (fast test for forced relations)

Given \((H,\mu)\), form one equation per edge \(e=\{a,\mu(e),c\}\):
\[
x_a+x_c-2x_{\mu(e)}=0.
\]
Let \(M\) be the \(|E|\times |V|\) matrix over \(\mathbb Z\) with a row having coefficients \(+1,+1,-2\) on \((a,c,\mu(e))\).

Then:

- **All arithmetic consequences among the vertices** that must hold in any realization are exactly the \(\mathbb Z\)-linear combinations of the rows of \(M\).
- In particular, if the row-span implies an equality of **two distinct-pair sums**
  \[
  x_p+x_q=x_r+x_s \quad \text{with } \{p,q\}\ne\{r,s\} \text{ and all four vertices distinct,}
  \]
  then \((H,\mu)\) is **not realizable** inside any weak Sidon set (hence not from any \((4,5)\)-set).

This gives a clean way to generate “arithmetic forbidden configurations”: look for small edge-sets whose midpoint equations force a repeated 2-sum.

---

## Candidate forbidden configurations (midpoint-oriented)

Below “forbidden” means: cannot occur as a midpoint-oriented subconfiguration of \(H(A)\) for any weak Sidon / \((4,5)\)-set \(A\).

### Forbidden configuration #1: midpoint-oriented loose 3-cycle (linear 3-cycle)

**Vertices**: \(a,b,c,d,e,f\) all distinct.

**Edges**:
- \(e_1=\{a,b,c\}\) with midpoint \(\mu(e_1)=b\) (so \(x_a+x_c=2x_b\))
- \(e_2=\{c,d,e\}\) with midpoint \(\mu(e_2)=d\) (so \(x_c+x_e=2x_d\))
- \(e_3=\{e,f,a\}\) with midpoint \(\mu(e_3)=f\) (so \(x_e+x_a=2x_f\))

This is the usual **linear 3-cycle** (“loose triangle”): consecutive edges intersect in exactly one vertex (\(c,e,a\)), and otherwise are disjoint.

**Why it is forbidden (sketch proof)**:

Add the first two midpoint equations and subtract the third:
\[
(x_a+x_c-2x_b)+(x_c+x_e-2x_d)-(x_e+x_a-2x_f)=0.
\]
All \(x_a,x_e\) cancel, leaving
\[
2x_c-2x_b-2x_d+2x_f=0\quad\Rightarrow\quad x_b+x_d=x_c+x_f.
\]
The four vertices \(b,d,c,f\) are distinct, so this is a **repeated sum of two distinct pairs**, contradicting the weak Sidon property.

So no \((4,5)\)-set can contain this midpoint-oriented linear 3-cycle in its AP-hypergraph.

**Notes**:
- This obstruction is genuinely arithmetic: a generic 3-uniform linear hypergraph can have such 3-cycles.
- If one drops weak Sidon, the configuration is realizable (it is just three midpoint equations; the obstruction is precisely the forced repeated 2-sum).

---

### Forbidden configuration #2: midpoint-oriented loose 4-cycle (linear 4-cycle)

**Vertices**: \(a,b,c,d,e,f,g,h\) all distinct.

**Edges** (a linear 4-cycle):
- \(e_1=\{a,b,c\}\) with midpoint \(b\): \(x_a+x_c=2x_b\)
- \(e_2=\{c,d,e\}\) with midpoint \(d\): \(x_c+x_e=2x_d\)
- \(e_3=\{e,f,g\}\) with midpoint \(f\): \(x_e+x_g=2x_f\)
- \(e_4=\{g,h,a\}\) with midpoint \(h\): \(x_g+x_a=2x_h\)

Edges intersect consecutively in one vertex (\(c,e,g,a\)) and are otherwise disjoint.

**Why it is forbidden (sketch proof)**:

Take the alternating sum of equations:
\[
(x_a+x_c-2x_b) + (x_e+x_g-2x_f) - (x_c+x_e-2x_d) - (x_g+x_a-2x_h) = 0.
\]
All endpoint terms cancel, leaving
\[
-2x_b-2x_f+2x_d+2x_h=0 \quad\Rightarrow\quad x_b+x_f = x_d+x_h.
\]
Again this is a repeated sum of distinct pairs, forbidden in weak Sidon sets.

So \(H(A)\) cannot contain such a midpoint-oriented linear 4-cycle.

**Remark**: the same computation shows that any midpoint-oriented **even** linear cycle yields an equality of sums of alternating midpoints. Only the 4-cycle directly produces a forbidden 2-sum; longer even cycles produce equalities of 3-sums, 4-sums, … which are not excluded by weak Sidon alone.

---

## Boundary check: not every “non-tree” configuration is forbidden

It’s easy to overguess that “cycles can’t happen”; that’s false. For example the classical **Pasch configuration** (4 edges on 6 vertices, linear, every pair of edges intersects) *does* occur in a \((4,5)\)-set.

One explicit example is the 6-set
\[
A=\{0,4,7,8,9,14\},
\]
which passes the \((4,5)\) test on all 4-subsets, and contains the AP triples:
- \(\{7,8,9\}\) (midpoint \(8\))
- \(\{0,4,8\}\) (midpoint \(4\))
- \(\{4,9,14\}\) (midpoint \(9\))
- \(\{0,7,14\}\) (midpoint \(7\))

So the correct arithmetic obstructions are subtler than “no cycles”; the two forbidden patterns above are about **cycles in the endpoint-chaining sense** (linear cycles) with the specified midpoint-orientation.

---

## Additional necessary conditions / conjectural directions

### A. “No forced repeated 2-sums” as a general schema

Conjectural but mechanically checkable condition for a midpoint-oriented candidate \((H,\mu)\):

- Form the equation matrix \(M\).
- If the \(\mathbb Z\)-span of rows contains any vector of the form
  \[
  \mathbf e_p+\mathbf e_q-\mathbf e_r-\mathbf e_s
  \]
  with all four vertices distinct, then \((H,\mu)\) is not realizable for \((4,5)\)-sets.

The two forbidden configurations above are just the smallest linear-cycle instances of this general phenomenon.

### B. Rank / nullity heuristics (what cycles do to degrees of freedom)

Because \(\mu\) is injective, one can eliminate each midpoint variable once:
\[
x_{\mu(e)} = \frac{x_u+x_w}{2}.
\]
If the midpoint-dependency relations form a DAG, coordinates propagate from “free” vertices (those never serving as a midpoint). But any directed cycle creates an affine dependence among the free vertices; if that dependence simplifies to a 2-sum equality, it contradicts weak Sidon.

This suggests searching systematically for other small “cycle-like” patterns that collapse to a repeated 2-sum.

### C. Ordering (“betweenness”) constraints

In any realization, for each edge \(e=\{u,m,w\}\) with midpoint \(m\), we must have \(x_m\) strictly between \(x_u\) and \(x_w\). So \((H,\mu)\) induces a betweenness system on vertices.

Potential necessary condition (not proved here):
- There is a global total order of \(V\) consistent with all betweenness constraints.

This is weaker than full realizability but might already rule out additional small oriented patterns (betweenness cycles) once one incorporates linearity + injective midpoints.

### D. “Forced additional APs” (induced-forbidden patterns)

If one wants to characterize which **unoriented** 3-graphs can equal \(H(A)\), there’s an induced condition:

- Whenever the midpoint equations for a proposed edge set imply that some triple \(\{p,q,r\}\) satisfies \(x_p+x_r=2x_q\), then that triple must also appear as an edge in the hypergraph (since \(H(A)\) includes all AP triples present among the coordinates).

Equivalently: the edge set should be closed under AP equations that are implied by the existing ones (row-span closure).

I haven’t pinned down minimal examples of this “forced edge” phenomenon that are specific to \((4,5)\)-sets (as opposed to arbitrary AP-sets), but it looks like the right framework.

---

## Checklist of concrete, testable necessary conditions (current)

For \(A\) a \((4,5)\)-set and its midpoint-oriented AP-hypergraph \((H(A),\mu)\):

- **(Known)** \(H(A)\) is 3-uniform, **linear**, \(F_7\)-free.
- **(Known)** \(\mu:E\to V\) is **injective** (distinct midpoints); \(|E|\le |V|-2\).
- **(New/explicit)** \((H(A),\mu)\) contains **no midpoint-oriented linear 3-cycle** (forbidden config #1).
- **(New/explicit)** \((H(A),\mu)\) contains **no midpoint-oriented linear 4-cycle** (forbidden config #2).

These last two are “purely arithmetic” consequences of weak Sidon: they force a repeated 2-sum among distinct vertices.

