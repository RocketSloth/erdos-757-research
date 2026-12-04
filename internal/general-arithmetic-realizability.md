---
cursor:
  subagentId: "bc-03ae194f-c2ae-5708-b43a-8013dcb650f9"
---

# General arithmetic realizability for midpoint-oriented 3AP systems (Erdős #757)

**Status labels used below.** `ESTABLISHED` = proved here under the stated hypotheses. `OPEN` = stated as a gap / conjecture. Cross-links: Phase II draft [`arithmetic-realizability-draft.md`](./arithmetic-realizability-draft.md); Phase III audit [`phase3-audit.md`](./phase3-audit.md).

**Orientation caveat (from audit, built into every statement here).** Midpoint assignment \(\mu\) is part of the input. Forbidden configurations are **orientation-specific**. In particular, this note does **not** claim that unoriented linear \(C_3\) or \(C_4\) are unrealizable: the Phase III audit shows that among injective midpoint maps, only **one** orientation of the loose 3-cycle and **one** of the loose 4-cycle force a repeated 2-sum, while the remaining injective orientations are largely realizable ([`phase3-audit.md`](./phase3-audit.md) §3).

---

## 0. Setup

### 0.1 Midpoint-oriented 3-uniform system

Let \(V\) be a finite vertex set, \(|V|=n\). A **midpoint-oriented 3AP system** is a pair \((H,\mu)\) where:

- \(H=(V,E)\) is a 3-uniform hypergraph;
- \(\mu:E\to V\) satisfies \(\mu(e)\in e\) for every \(e\in E\) (**midpoint assignment**).

Write \(e=\{a,\mu(e),c\}\) with \(\{a,c\}=e\setminus\{\mu(e)\}\). The assignment \(\mu\) is **injective** if \(\mu(e)\neq\mu(e')\) whenever \(e\neq e'\). (For AP-hypergraphs of weak Sidon sets, injectivity is forced: Ma–Tang Lemma 2.5.)

### 0.2 Realization notions

A map \(x:V\to\mathbb R\) (equivalently a vector \(x\in\mathbb R^V\)) is:

- **injective** if \(x_u\neq x_v\) for \(u\neq v\);
- a **partial arithmetic realization** of \((H,\mu)\) if it is injective and
  \[
  x_a+x_c=2x_{\mu(e)}\qquad\text{for every }e=\{a,\mu(e),c\}\in E;
  \]
- an **exact arithmetic realization** if it is a partial realization and, moreover, every triple of distinct vertices forming a 3-term AP under \(x\) is an edge of \(H\) (i.e. \(H\) equals the AP-hypergraph \(H(x(V))\) after identifying vertices with their labels);
- a **weak-Sidon realization** if it is a (partial or exact) realization and \(\{x_v:v\in V\}\) is weak Sidon;
- a **\((4,5)\)-realization** if it is an exact realization and \(\{x_v:v\in V\}\) is a \((4,5)\)-set.

**Betweenness remark (`ESTABLISHED`).** If \(x_a+x_c=2x_m\) with \(x_a,x_c,x_m\) pairwise distinct, then \(x_m\) lies strictly between \(x_a\) and \(x_c\). Thus every injective solution of the midpoint equations automatically satisfies the geometric betweenness constraints of \(\mu\). No separate betweenness axiom is needed for realizability over \(\mathbb R\).

### 0.3 The equation matrix

Order \(V=\{v_1,\dots,v_n\}\) and \(E=\{e_1,\dots,e_m\}\). Let \(M=M(H,\mu)\) be the \(m\times n\) integer matrix whose \(i\)-th row has entries
\[
M_{i,a}=1,\qquad M_{i,c}=1,\qquad M_{i,\mu(e_i)}=-2,
\]
and \(0\) elsewhere, for \(e_i=\{a,\mu(e_i),c\}\).

Then partial realizations are exactly the injective vectors in
\[
L(H,\mu)\,:=\,\ker_{\mathbb R}(M)\subseteq\mathbb R^V.
\]
The same kernel over \(\mathbb Q\) is written \(L_{\mathbb Q}(H,\mu):=\ker_{\mathbb Q}(M)\). Since \(M\) has integer entries,
\[
L(H,\mu)=L_{\mathbb Q}(H,\mu)\otimes_{\mathbb Q}\mathbb R,
\]
and \(L_{\mathbb Q}\) is dense in \(L\) in the Euclidean topology.

Each row of \(M\) sums to \(0\), so the all-ones vector \(\mathbf 1\in L(H,\mu)\). Translating a realization does not change AP or Sidon structure; scaling by a nonzero rational preserves rationality of coordinates.

### 0.4 Row-space calculus

Let \(W=W(H,\mu)\subseteq\mathbb Q^V\) be the \(\mathbb Q\)-row-span of \(M\). Then \(W=L_{\mathbb Q}(H,\mu)^\perp\) under the standard dot product, and a linear form \(\varphi\in\mathbb Q^V\) vanishes on all of \(L_{\mathbb Q}\) if and only if \(\varphi\in W\).

For \(u\in V\) write \(\varepsilon_u\) for the corresponding standard basis vector. The **AP-form** of an ordered triple \((a,b,c)\) of (not necessarily distinct) vertices is
\[
\varphi_{a,b,c}\;:=\;\varepsilon_a+\varepsilon_c-2\varepsilon_b\in\mathbb Q^V.
\]
The **2-sum form** of an ordered 4-tuple of distinct vertices \((p,q,r,s)\) is
\[
\sigma_{p,q;r,s}\;:=\;\varepsilon_p+\varepsilon_q-\varepsilon_r-\varepsilon_s.
\]
(Note \(\sigma_{p,q;r,s}=-\sigma_{r,s;p,q}\), and \(\sigma_{p,q;r,s}=\sigma_{q,p;r,s}\), etc.; we treat forms up to sign when stating membership in \(W\).)

---

## 1. Necessary conditions (`ESTABLISHED`)

Throughout this section, assume \(x\in L(H,\mu)\) is an injective partial realization. Then every form in \(W\) vanishes at \(x\).

### Theorem A (forced vertex collision)

If \(\varepsilon_u-\varepsilon_v\in W\) for some \(u\neq v\), then every \(x\in L(H,\mu)\) satisfies \(x_u=x_v\). In particular \((H,\mu)\) admits **no** injective (partial) realization over \(\mathbb R\) (hence none over \(\mathbb Q\)).

*Proof.* \(\varepsilon_u-\varepsilon_v\in W=L^\perp\) forces \(x_u=x_v\) on \(L\). ∎

### Theorem B (forced weak-Sidon / 2-sum collision)

If \(\sigma_{p,q;r,s}\in W\) for four **distinct** vertices \(p,q,r,s\) with \(\{p,q\}\neq\{r,s\}\), then every \(x\in L(H,\mu)\) satisfies \(x_p+x_q=x_r+x_s\). Hence no injective partial realization can be weak Sidon, and (by Ma–Tang Prop. 2.2) none can be a \((4,5)\)-realization.

*Proof.* Immediate from \(\sigma\in W=L^\perp\). ∎

### Theorem C (forced unintended AP)

If \(\varphi_{a,b,c}\in W\) for three distinct vertices \(a,b,c\), then every \(x\in L(H,\mu)\) satisfies \(x_a+x_c=2x_b\). Consequently:

1. **Partial** realization: the unintended AP is allowed (extra edges may appear).
2. **Exact** realization: \(\{a,b,c\}\) **must** be an edge of \(H\), and for the midpoint assignment to match one must have \(\mu(\{a,b,c\})=b\) (or else the oriented system is inconsistent with exactness).

Equivalently: the **AP-closure** of \((H,\mu)\) is the oriented system obtained by adding every triple whose AP-form (for some midpoint) lies in \(W\), with that midpoint. Exact realizability of \((H,\mu)\) requires that \((H,\mu)\) already equal its AP-closure.

*Proof.* Same orthogonality. ∎

### Theorem D (forced \((4,5)\) failure via 4-vertex difference structure)

Let \(B\subset V\) with \(|B|=4\). Write \(x(B)=\{x_v:v\in B\}\).

**Fact (elementary 4-gap classification; cf. working report / audit-compatible form).** For sorted reals \(x_0<x_1<x_2<x_3\) with gaps \(p,q,r>0\), the six positive distances are \(p,q,r,p+q,q+r,p+q+r\), and the only possible nontrivial equalities among them are
\[
p=q,\quad q=r,\quad r=p+q,\quad p=q+r,\quad p=r.
\]
The first four are 3-term APs inside the quadruple; \(p=r\) is exactly the weak-Sidon collision \(x_0+x_3=x_1+x_2\).

**Corollary D1 (`ESTABLISHED`).** A finite set \(A\subset\mathbb R\) is a \((4,5)\)-set if and only if it is weak Sidon **and** its AP-hypergraph \(H(A)\) is linear.

*Proof sketch.* Weak Sidon kills \(p=r\). Subject to that, every 4-set has \(\ge 5\) distinct distances iff it contains at most one 3AP; two 3APs in one 4-set share two vertices, so this is linearity of \(H(A)\). Conversely Ma–Tang Props./Lemmas 2.2 and 2.4 give \((4,5)\Rightarrow\) weak Sidon and linear. ∎

**Corollary D2 (necessary for \((4,5)\)-realization).** If \((H,\mu)\) is to admit a \((4,5)\)-realization, then:

1. \(H\) must be **linear** (else by D1 no exact realization can be \((4,5)\));
2. \(\mu\) must be **injective** (Ma–Tang midpoint bound for weak Sidon);
3. no form \(\sigma_{p,q;r,s}\) as in Theorem B may lie in \(W\);
4. no form \(\varepsilon_u-\varepsilon_v\) (\(u\neq v\)) may lie in \(W\);
5. \((H,\mu)\) must equal its AP-closure (Theorem C), so that exactness does not force extra edges that would break linearity or create a 2-sum collision.

In particular, a **conflicting 4-vertex difference structure** forced by \(W\) is always witnessed, after fixing an order of the four labels, by either a forced 2-sum form (Theorem B) or a forced second AP inside a 4-set (Theorem C + non-linearity). There is no additional “exotic” linear obstruction on four points beyond these.

### Theorem E (orientation-specific cycle obstructions; not unoriented bans)

**E1 — private-midpoint loose 3-cycle (`ESTABLISHED`).**  
Vertices \(a,b,c,d,e,f\) distinct; edges \(\{a,b,c\},\{c,d,e\},\{e,f,a\}\) with \(\mu=(b,d,f)\). Then
\[
\varphi_{a,b,c}+\varphi_{c,d,e}-\varphi_{e,f,a}=2(\varepsilon_c+\varepsilon_f-\varepsilon_b-\varepsilon_d)\in W,
\]
so \(\sigma_{c,f;b,d}\in W\). By Theorem B, no weak-Sidon realization exists.

**E2 — private-midpoint loose 4-cycle (`ESTABLISHED`).**  
Vertices \(a,b,c,d,e,f,g,h\) distinct; edges \(\{a,b,c\},\{c,d,e\},\{e,f,g\},\{g,h,a\}\) with \(\mu=(b,d,f,h)\). Alternating sum of AP-forms yields \(\sigma_{b,f;d,h}\in W\). Same conclusion.

**E3 — unoriented cycles are not forbidden (`ESTABLISHED` by audit counterexamples).**  
Among injective midpoint assignments of the loose 3-cycle there are 18 maps, of which **only** \(\mu=(b,d,f)\) forces a repeated 2-sum; the other 17 admit weak-Sidon (and typically exact \((4,5)\)) realizations. Among injective maps of the loose 4-cycle there are 47, of which **only** \(\mu=(b,d,f,h)\) forces a repeated 2-sum ([`phase3-audit.md`](./phase3-audit.md) §3).  

Concrete realizable loose 3-cycle with midpoints \((a,c,e)\):
\[
A=\{-4,\,3,\,4.5,\,6,\,16,\,27.5\}
\]
is \((4,5)\), weak Sidon, with AP-edges exactly the three cycle edges ([`phase3-audit.md`](./phase3-audit.md) §3.2).

**Therefore:** any correct general criterion must take \((H,\mu)\) as input and test membership of forbidden forms in \(W(H,\mu)\). It must **not** assert freeness from unoriented linear \(C_3\) or \(C_4\).

**E4 — Pasch is realizable (`ESTABLISHED`).** The set \(\{0,4,7,8,9,14\}\) is \((4,5)\) with AP-edges \(\{7,8,9\},\{0,4,8\},\{4,9,14\},\{0,7,14\}\) (Pasch). So non-tree linear configurations need not be unrealizable ([`phase3-audit.md`](./phase3-audit.md) §4; Phase II draft).

---

## 2. Sufficiency (`ESTABLISHED` over \(\mathbb Q\))

### Lemma F (finite unions of proper subspaces)

Let \(U\) be a vector space over an infinite field \(k\) (here \(k=\mathbb Q\)) with \(\dim U\ge 1\), and let \(U_1,\dots,U_t\) be **proper** linear subspaces of \(U\). Then
\[
\bigcup_{i=1}^t U_i\;\neq\; U.
\]
In particular \(U\setminus\bigcup_i U_i\) is nonempty (in fact Zariski-dense / comeager in the Euclidean topology after extending scalars to \(\mathbb R\)).

*Proof.* Standard: induct on \(t\); a vector space over an infinite field is not a finite union of proper subspaces. ∎

### Theorem G (rational partial + weak-Sidon realization)

Assume:

1. \(\varepsilon_u-\varepsilon_v\notin W\) for all \(u\neq v\) (no forced collision);
2. \(\sigma_{p,q;r,s}\notin W\) for all four distinct vertices with \(\{p,q\}\neq\{r,s\}\) (no forced 2-sum).

Then there exists \(x\in L_{\mathbb Q}(H,\mu)\) that is injective and weak Sidon. Clearing a common denominator yields an integer labeling with the same properties. In particular \((H,\mu)\) admits a weak-Sidon partial realization over \(\mathbb Z\).

*Proof.* Condition (1) says each hyperplane \(H_{uv}:=\{x\in L_{\mathbb Q}:x_u=x_v\}\) is a proper subspace of \(L_{\mathbb Q}\). (Also \(\mathbf 1\in L_{\mathbb Q}\) and (1) forces \(\dim L_{\mathbb Q}\ge 2\), else all coordinates would be equal.) Condition (2) says each
\[
S_{pqrs}:=\{x\in L_{\mathbb Q}:x_p+x_q=x_r+x_s\}
\]
is a proper subspace of \(L_{\mathbb Q}\). There are finitely many such subspaces. Lemma F gives a point of \(L_{\mathbb Q}\) outside all of them. ∎

### Theorem H (rational exact + \((4,5)\) realization)

Assume in addition to Theorem G’s hypotheses:

3. \(H\) is linear;
4. \(\mu\) is injective;
5. **AP-closed**: \(\varphi_{a,b,c}\in W\) (with \(a,b,c\) distinct) if and only if \(\{a,b,c\}\in E\) and \(\mu(\{a,b,c\})=b\).

Then a generic \(x\in L_{\mathbb Q}(H,\mu)\) as in Theorem G is an **exact** arithmetic realization, and \(\{x_v:v\in V\}\) is a \((4,5)\)-set. Equivalently: \((H,\mu)\) is realizable as the midpoint-oriented AP-hypergraph of a \((4,5)\)-set over \(\mathbb Q\) (hence over \(\mathbb Z\) after scaling).

*Proof.* By Theorem G, pick \(x\in L_{\mathbb Q}\) injective and weak Sidon. For any three distinct vertices \(a,b,c\), the equality \(x_a+x_c=2x_b\) holds for **this** \(x\); if it held for **all** of \(L_{\mathbb Q}\) we would have \(\varphi_{a,b,c}\in W\), hence by (5) \(\{a,b,c\}\) is an oriented edge. The set of \(x\in L_{\mathbb Q}\) that create an **unforced** extra AP is the union of the proper subspaces \(\{x:\varphi_{a,b,c}(x)=0\}\) over triples with \(\varphi_{a,b,c}\notin W\). Avoiding those finitely many subspaces (Lemma F, enlarging the finite list in Theorem G) yields exactness.

The image set is weak Sidon by construction. Exactness means \(H(x(V))\cong H\). Linearity of \(H\) plus weak Sidon give the \((4,5)\) property by Corollary D1. ∎

### Theorem I (partial vs exact, AP-closure)

Under hypotheses (1)–(2) of Theorem G alone, a generic weak-Sidon partial realization of \((H,\mu)\) has AP-hypergraph equal to the AP-closure of \((H,\mu)\). Thus:

- partial realizability of \((H,\mu)\) as a weak-Sidon set  
  \(\Longleftrightarrow\)  
  exact realizability of its AP-closure as a weak-Sidon set;

- for \((4,5)\)-realizability one must pass to the AP-closure, check linearity of that closure, and apply Theorem H.

*Proof.* Combine Theorems G, C, and the genericity argument in H. ∎

### Remark J (ordering / betweenness)

As noted in §0.2, betweenness is automatic for injective solutions of the midpoint equations. A global total order on \(V\) is induced by the values of any injective \(x\); one need not search for an abstract betweenness extension as a separate combinatorial step when working over \(\mathbb R\) or \(\mathbb Q\). (Searching for a compatible order can still be a useful **heuristic filter** before linear algebra, but it is not an independent obstruction beyond Theorems A–C.)

### Remark K (computability)

Membership of a given form \(\varphi\in\mathbb Q^V\) in \(W\) is decided by solving \(M^\top\lambda=\varphi\) over \(\mathbb Q\) (Gaussian elimination on an \(n\times m\) system). Hence the criteria of Theorems G and H are **decidable** by exact linear algebra over \(\mathbb Q\). This is the “rank test” used in computer-assisted enumerations for Erdős #757 (EinsteinArena thread on \(n=14,16\) classification).

---

## 3. Worked specializations (orientation-sensitive)

| Oriented pattern | Forced form in \(W\)? | Realizable as \((4,5)\)? |
|---|---|---|
| Loose \(C_3\), mids \((b,d,f)\) (“all private”) | yes: \(\sigma_{c,f;b,d}\) | **No** (Thm B+E1) |
| Loose \(C_3\), other injective mids (17 of 18) | typically no | **Often yes** (audit) |
| Loose \(C_4\), mids \((b,d,f,h)\) | yes: \(\sigma_{b,f;d,h}\) | **No** (Thm B+E2) |
| Loose \(C_4\), other injective mids (46 of 47) | typically no | **Often yes** (audit) |
| Pasch, mids \((8,4,9,7)\) on \(\{0,4,7,8,9,14\}\) | no bad \(\sigma\) or collision | **Yes** (explicit) |
| \(F_7\) with any mid assignment | fails hereditary \(m\le\|V\|-2\) on 7 verts, and/or rank test | **No** (GL95 / computational) |

---

## 4. What the criterion does *not* claim (open gaps)

### Gap 1 — Unoriented combinatorial characterization (`OPEN`)

Theorems G–H characterize realizability of **oriented** systems \((H,\mu)\). They do **not** give a purely unoriented forbidden-minor list for the underlying 3-graph \(H\). In particular:

- “\(H\) contains a linear \(C_3\) / \(C_4\)” is **not** an obstruction;
- “some injective orientation of \(H\) is unrealizable” is weaker than “every orientation is unrealizable”;
- existence of **at least one** injective \(\mu\) making \((H,\mu)\) pass Theorem H is the correct unoriented existence question, and is decidable by enumerating injective midpoint maps (SDR / matching in the incidence graph) and running the rank test—but a structural description of those \(H\) that admit such a \(\mu\) is open.

### Gap 2 — Interaction with \(F_7\) and hereditary \(m\le |V|-2\) (`OPEN` relative to this note)

Gyárfás–Lehel \(F_7\)-freeness and the hereditary bound “every vertex subset \(S\) spans at most \(|S|-2\) edges” are **additional** constraints on AP-hypergraphs of \((4,5)\)-sets. Theorem H assumes linearity + AP-closed + no forced collisions/2-sums; it does **not** automatically enforce the hereditary midpoint bound on every subset, nor \(F_7\)-freeness, unless those are added as combinatorial hypotheses on \(H\).  

(If \(H=H(A)\) for an actual set \(A\), both hold. Conversely, a hypergraph passing Theorem H produces a set whose AP-hypergraph is \(H\), so any \(H\) that violates hereditary \(m\le|S|-2\) or contains \(F_7\) **cannot** pass Theorem H—those violations must surface as a forced collision, forced 2-sum, or forced extra AP. Making that implication explicit case-by-case is open as a clean combinatorial translation.)

### Gap 3 — Longer cycles and higher-sum equalities (`OPEN` as Sidon-strength)

Alternating sums along longer even linear cycles force equalities of \(k\)-sums for \(k\ge 3\), which weak Sidon / \((4,5)\) do **not** forbid. Whether some of those equalities, combined with linearity, force a 2-sum or an extra AP (and hence fall under Theorems B–C after all) is configuration-dependent; there is no blanket ban.

### Gap 4 — Real vs rational vs constrained supports (`ESTABLISHED` for \(\mathbb Q\); `OPEN` for side constraints)

Sufficiency is proved over \(\mathbb Q\) (and \(\mathbb Z\) by clearing denominators). Additional constraints—e.g. requiring coordinates in a fixed interval, or prescribing some coordinates—can cut the solution set down to a finite union of lower-dimensional pieces and are not covered by Lemma F alone.

### Gap 5 — Checklist overclaim in Phase II draft (`REFUTED` reading closed here)

The Phase II checklist line that can be read as “no midpoint-oriented linear 3-cycle / 4-cycle” is **false** as an unoriented or all-orientations statement ([`phase3-audit.md`](./phase3-audit.md) §3.2). The correct replacements are Theorems E1–E2 (specific orientations) and the general row-space tests (Theorems A–D, G–H).

---

## 5. Master criterion (summary)

**Input:** a midpoint-oriented system \((H,\mu)\).  
**Matrix:** \(M=M(H,\mu)\), row-span \(W\subseteq\mathbb Q^V\).

| Goal | Necessary and sufficient conditions |
|---|---|
| Injective partial realization over \(\mathbb Q\) | \(\varepsilon_u-\varepsilon_v\notin W\) for all \(u\neq v\) |
| + weak Sidon | above, and \(\sigma_{p,q;r,s}\notin W\) for all distinct-pair 2-sums |
| + exact AP-hypergraph \(=H\) | above, and AP-closed (Thm C/H(5)) |
| + \((4,5)\)-set | above, and \(H\) linear, \(\mu\) injective |

**Necessity:** Theorems A–D. **Sufficiency:** Theorems G–H via Lemma F (generic rational points in \(L_{\mathbb Q}\)).  
**Orientation:** \(\mu\) is essential; do not replace the test by unoriented cycle-freeness.

---

## 6. Pointers

- Phase II examples and first forbidden orientations: [`arithmetic-realizability-draft.md`](./arithmetic-realizability-draft.md)
- Adversarial audit (cycle overclaim refuted; Pasch verified): [`phase3-audit.md`](./phase3-audit.md)
- Reduction bridge to Erdős #757: [`erdos-757-reduction-notes.md`](./erdos-757-reduction-notes.md), [`erdos-757-sources.md`](./erdos-757-sources.md)
