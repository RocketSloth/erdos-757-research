---
cursor:
  subagentId: "bc-18f3b169-af90-52b8-8058-4db11c42cf96"
---

## Self-similar Erdős #757 construction: a rigorous recurrence draft

This draft isolates a clean *mathematical* mechanism behind the claimed “\(O+\varphi\)” iteration (as recorded in `/cursor/stores/self/internal/erdos-757-sources.md`): vertex growth by \(+9\) and Sidon/AP-free growth by \(+5\) (equivalently transversal growth by \(+4\)).

The key point is that in the A.P.-hypergraph formalism (Ma–Tang), the construction is a **2-vertex gluing of identical 11-vertex hypergraph gadgets**: there are **no 3-term arithmetic progressions that use vertices from two different layers**. Consequently, \(\alpha\) and \(\tau\) admit a 2-boundary-state dynamic programming recurrence, whose long-run increment is forced to be \(+5\) for \(\alpha\) and \(+4\) for \(\tau\). The only non-structural input is a short *finite verification on the 11-vertex gadget* \(O\).

### Notation / background bridge to Erdős #757

Let \(A\subset\mathbb R\) be a \((4,5)\)-set. By Ma–Tang:

- \((4,5)\Rightarrow\) weak Sidon (Ma–Tang Prop. 2.2).
- For weak Sidon \(A\), Sidon subsets are exactly 3-term-AP-free subsets (Ma–Tang Lemma 2.3).

Define the A.P.-hypergraph \(H(A)\): vertex set \(A\), edges are 3-term arithmetic progressions in \(A\) (Ma–Tang Def. 1.7). Then for weak Sidon \(A\),
\[
h(A)=\alpha(H(A)),\qquad \alpha(H)+\tau(H)=|V(H)|.
\]
So proving \(h(S_K)=7+5K\) is equivalent to proving \(\alpha(H(S_K))=7+5K\), and equivalently \(\tau(H(S_K))=4+4K\) since \(|S_K|=11+9K\).

Everything below is about the hypergraph \(H(S_K)\). The only place we use \((4,5)\)/weak Sidon is to *identify* \(h(S_K)\) with \(\alpha(H(S_K))\).

---

## 1) The construction and the “exactly \(+9\) vertices per iteration”

### Definition 1.1 (base set and affine map)

Let
\[
O=\{0,49,75,83,98,101,117,119,121,159,269\}\subset\mathbb Z,
\]
and let
\[
\varphi(x)=101+\frac{18}{269}x.
\]
Define layers \(L_i:=\varphi^i(O)\) and
\[
S_K:=\bigcup_{i=0}^K L_i.
\]

Two special points:
\[
\varphi(0)=101\in O,\qquad \varphi(269)=119\in O.
\]

### Lemma 1.2 (adjacent overlap is exactly two vertices)

\[
O\cap \varphi(O)=\{101,119\}.
\]

#### Proof

Since \(O\subset\mathbb Z\), any point of \(O\cap\varphi(O)\) must be an integer value of \(\varphi(x)\) for some \(x\in O\):
\[
\varphi(x)\in\mathbb Z \iff 101+\frac{18}{269}x\in\mathbb Z \iff \frac{18}{269}x\in\mathbb Z \iff 269\mid 18x.
\]
Because \(\gcd(18,269)=1\), this forces \(269\mid x\), hence \(x\in\{0,269\}\) (as \(O\subset[0,269]\)). Therefore the only possible integer values are \(\varphi(0)=101\) and \(\varphi(269)=119\), both in \(O\). No other \(x\in O\) can map into \(O\). ∎

### Lemma 1.3 (non-adjacent layers are disjoint)

For every \(t\ge 2\),
\[
O\cap \varphi^t(O)=\emptyset.
\]
Consequently, for all integers \(0\le i<j\),
\[
L_i\cap L_j=
\begin{cases}
\{\varphi^i(101),\varphi^i(119)\} & j=i+1,\\
\emptyset & j\ge i+2.
\end{cases}
\]

#### Proof

First show \(O\cap\varphi^t(O)=\emptyset\) for \(t\ge 2\).

Suppose \(\varphi^t(x)\in\mathbb Z\) for some \(x\in O\). Expand
\[
\varphi^t(x)=101\sum_{\ell=0}^{t-1}\left(\frac{18}{269}\right)^\ell+\left(\frac{18}{269}\right)^t x.
\]
Multiply by \(269^t\) to obtain an integer:
\[
269^t\varphi^t(x)=101\sum_{\ell=0}^{t-1} 18^\ell 269^{t-\ell} + 18^t x.
\]
Reduce mod \(269\). Every term in the sum has a factor \(269\), hence is \(0\pmod{269}\), leaving
\[
269^t\varphi^t(x)\equiv 18^t x\pmod{269}.
\]
If \(\varphi^t(x)\in\mathbb Z\), then \(269\mid 269^t\varphi^t(x)\), so \(269\mid 18^t x\). With \(\gcd(18,269)=1\), this forces \(269\mid x\), hence \(x\in\{0,269\}\).

So the only candidates for integer values in \(\varphi^t(O)\) are \(\varphi^t(0)\) and \(\varphi^t(269)\). But already
\[
\varphi^2(0)=\varphi(101)=101+\frac{18\cdot 101}{269}=\frac{28987}{269}\notin\mathbb Z,
\]
and similarly \(\varphi^2(269)=\varphi(119)=\frac{29311}{269}\notin\mathbb Z\). Once non-integral, applying \(\varphi(x)=101+\frac{18}{269}x\) cannot restore integrality because it would require \(269\mid 18x\), i.e. \(269\mid x\), impossible for \(x\) with denominator \(269\). Thus \(\varphi^t(0),\varphi^t(269)\notin\mathbb Z\) for all \(t\ge 2\), hence \(\varphi^t(O)\cap\mathbb Z=\emptyset\) for \(t\ge 2\). Since \(O\subset\mathbb Z\), this proves \(O\cap\varphi^t(O)=\emptyset\).

For general layers, apply \(\varphi^{-i}\) (an affine bijection): for \(j-i=t\ge 2\),
\[
L_i\cap L_j=\varphi^i\!\left(O\cap \varphi^t(O)\right)=\emptyset.
\]
For \(t=1\), apply Lemma 1.2 and affine invariance:
\[
L_i\cap L_{i+1}=\varphi^i(O\cap \varphi(O))=\{\varphi^i(101),\varphi^i(119)\}.
\]
∎

### Corollary 1.4 (vertex count)

\[
|S_K|=11+9K.
\]

#### Proof

Start with \(|L_0|=|O|=11\). Each new layer \(L_{i+1}\) adds \(|O|-|L_i\cap L_{i+1}|=11-2=9\) fresh vertices, by Lemma 1.3. Summing gives \(11+9K\). ∎

**This answers (1):** the overlap mechanism is *exactly* two vertices because \(\varphi(0),\varphi(269)\in O\), no other \(\varphi(x)\) is integral, and deeper iterates never return to \(\mathbb Z\).

---

## 2) The AP-hypergraph is a 2-vertex gluing of identical gadgets

### Lemma 2.1 (affine invariance of AP-edges)

For any affine bijection \(f(x)=ux+v\) with \(u\neq 0\) and any finite \(A\subset\mathbb R\), the map \(f\) is a hypergraph isomorphism \(H(A)\cong H(f(A))\).

#### Proof

\(\{a,b,c\}\) forms a 3-term AP iff \(a+c=2b\), and this equation is preserved under \(f\) because
\[
f(a)+f(c)=u(a+c)+2v = 2(ub+v)=2f(b).
\]
∎

### Lemma 2.2 (no inter-layer AP edges)

Every 3-term arithmetic progression contained in \(S_K\) lies entirely in a single layer \(L_i\).

Equivalently, the edge set of \(H(S_K)\) is the union of the edge sets of the induced hypergraphs \(H(L_i)\), with overlaps only because layers share two vertices.

#### Proof

It suffices to prove there is no 3-term AP that uses one vertex from \(O\setminus\{101,119\}\) and one vertex from \(\varphi(O)\setminus\{101,119\}\), since any AP in \(L_i\cup L_{i+1}\) pulls back via \(\varphi^{-i}\) to an AP in \(O\cup\varphi(O)\) (Lemma 2.1), and any AP spanning non-adjacent layers is impossible because those layers are disjoint (Lemma 1.3).

So consider an AP \(\{x,y,z\}\subset O\cup\varphi(O)\). If all three are in \(O\) or all three in \(\varphi(O)\), we are done. Suppose instead it is “mixed.”

Write \(\varphi(O)=\{101+\frac{18}{269}u:u\in O\}\). Any element of \(\varphi(O)\setminus\{101,119\}\) is non-integral by the same divisibility argument as Lemma 1.2.

Now check the three possible mix-types:

- **(i) two integers + one non-integer:** impossible, because in a 3-term AP the midpoint is the average of the endpoints; averaging an integer and a non-integer yields a non-integer with denominator \(2\cdot 269\), which is not in \(O\cup\varphi(O)\) (whose denominators are \(1\) or \(269\) in lowest terms in this 2-layer union).

- **(ii) one integer + two non-integers:** let \(x\in O\) and \(y=\varphi(u), z=\varphi(v)\) be non-integers in \(\varphi(O)\). If \(y\) is the midpoint, then
  \[
  x+z=2y \iff x-101 = \frac{18}{269}(2u-v).
  \]
  Multiply by \(269\): \(269(x-101)=18(2u-v)\). Since \(\gcd(269,18)=1\), we get \(269\mid (2u-v)\), hence \(2u-v\in\{-269,0,269,538\}\). Therefore \(x\in\{83,101,119,137\}\). Intersecting with \(O\) gives \(x\in\{83,101,119\}\).
  - If \(x=83\), then \(2u-v=-269\), forcing \((u,v)=(0,269)\), and the triple is \(\{83,101,119\}\subset O\) (since \(101,119\in O\)).
  - If \(x=101\), then \(2u=v\), and the triple is contained in \(\varphi(O)\) (it is exactly \(\varphi\) applied to an AP in \(O\) with endpoint \(0\)).
  - If \(x=119\), then \(2u-v=269\), and the triple is contained in \(\varphi(O)\) (it is \(\varphi\) applied to an AP in \(O\) with endpoint \(269\)).
  In particular, there is no AP containing an element of \(\varphi(O)\setminus O\) together with an element of \(O\setminus\varphi(O)\).

- **(iii) two non-integers + one integer** is symmetric to (ii).

Thus there are no genuine mixed AP edges: any AP in \(O\cup\varphi(O)\) lies entirely in \(O\) or entirely in \(\varphi(O)\). Pulling back/pushing forward by \(\varphi^i\) gives the claim for all layers in \(S_K\). ∎

**This is the main invariant/gadget decomposition (answers (3)):** \(H(S_K)\) is obtained by taking \(K+1\) copies of the fixed 11-vertex hypergraph \(H(O)\) and **identifying two vertices between consecutive copies**, with no additional “cross-edges.”

---

## 3) Boundary-state DP along 2-vertex overlaps

We now formalize (4): blocks *can* be analyzed independently, with a 2-vertex boundary state, precisely because Lemma 2.2 says there are no cross-edges.

### Definition 3.1 (the base gadget \(G\) and its terminals)

Let \(G:=H(O)\), the 3-uniform hypergraph whose edges are the 3-term APs in \(O\).

Distinguish two ordered pairs of vertices in \(O\):

- **Entry terminals** \(e=(e_1,e_2)=(0,269)\).
- **Exit terminals** \(x=(x_1,x_2)=(101,119)\).

When forming \(S_K\), the overlap identification between consecutive layers is exactly
\[
\varphi^i(x_1)=\varphi^{i+1}(e_1),\qquad \varphi^i(x_2)=\varphi^{i+1}(e_2).
\]
So \(H(S_K)\) is the chain-gluing of \(K+1\) copies of \(G\) where \((x_1,x_2)\) of copy \(i\) is identified with \((e_1,e_2)\) of copy \(i+1\).

### Lemma 3.2 (finite base verification: edges of \(G\), and local DP tables)

The edges of \(G=H(O)\) are exactly the 9 triples:
\[
\begin{aligned}
&(0,49,98),\ (49,75,101),\ (49,83,117),\ (49,159,269),\\
&(75,98,121),\ (75,117,159),\ (83,101,119),\ (83,121,159),\ (117,119,121).
\end{aligned}
\]

From this explicit 9-edge gadget, one may verify (by a short manual case check or a tiny brute force on \(2^{11}\) subsets):

- \(\alpha(G)=7\) and \(\tau(G)=4\).

Moreover, define the 2-bit boundary state space \(\{0,1\}^2\cong\{0,1,2,3\}\): a state \(s\) encodes which of the two terminals in an ordered pair are selected (bit 0 for the first, bit 1 for the second).

Define two *local transition tables* on one gadget copy:

- \(I_{\mathrm{add}}(s_{\mathrm{in}},s_{\mathrm{out}})\): maximum size of an independent set in \(G\) consistent with entry-state \(s_{\mathrm{in}}\) on \((e_1,e_2)\) and exit-state \(s_{\mathrm{out}}\) on \((x_1,x_2)\), **minus** \(|s_{\mathrm{in}}|\) (so entry vertices are not double-counted when gluing).
- \(T_{\mathrm{add}}(s_{\mathrm{in}},s_{\mathrm{out}})\): minimum size of a transversal in \(G\) consistent with those boundary states, **minus** \(|s_{\mathrm{in}}|\) (again, to avoid double-counting shared entry vertices).

Then the following 4×4 tables hold:

- Independent-set additions \(I_{\mathrm{add}}\) (rows \(s_{\mathrm{in}}=0,1,2,3\); columns \(s_{\mathrm{out}}=0,1,2,3\)):

  - \(s_{\mathrm{in}}=0\): \([5,6,6,6]\)
  - \(s_{\mathrm{in}}=1\): \([4,5,5,5]\)
  - \(s_{\mathrm{in}}=2\): \([4,5,5,5]\)
  - \(s_{\mathrm{in}}=3\): \([4,5,5,5]\)

- Transversal additions \(T_{\mathrm{add}}\):

  - \(s_{\mathrm{in}}=0\): \([4,4,4,5]\)
  - \(s_{\mathrm{in}}=1\): \([4,4,4,5]\)
  - \(s_{\mathrm{in}}=2\): \([4,4,4,5]\)
  - \(s_{\mathrm{in}}=3\): \([3,3,3,4]\)

We treat these tables as *finite verification on the 11-vertex gadget* \(O\) (no larger structure is needed because Lemma 2.2 eliminates cross-edges). ∎

### Lemma 3.3 (DP recurrences on the chain)

Let \(L:=K+1\) be the number of gadget copies in the chain.

Define:

- \(\mathrm{dp}^{\alpha}_i(s)\): maximum size of an independent set in the prefix of \(i\) copies, where the exit state of the \(i\)-th copy is \(s\).
- \(\mathrm{dp}^{\tau}_i(s)\): minimum size of a transversal in the prefix of \(i\) copies, where the exit state of the \(i\)-th copy is \(s\).

Then:

Initial step (first copy has free entry state):
\[
\mathrm{dp}^{\alpha}_1(s)=\max_{t\in\{0,1,2,3\}}\left(I_{\mathrm{add}}(t,s)+|t|\right),
\]
\[
\mathrm{dp}^{\tau}_1(s)=\min_{t\in\{0,1,2,3\}}\left(T_{\mathrm{add}}(t,s)+|t|\right).
\]

Transition for \(i\ge 1\):
\[
\mathrm{dp}^{\alpha}_{i+1}(s')=\max_{s}\left(\mathrm{dp}^{\alpha}_i(s)+I_{\mathrm{add}}(s,s')\right),
\]
\[
\mathrm{dp}^{\tau}_{i+1}(s')=\min_{s}\left(\mathrm{dp}^{\tau}_i(s)+T_{\mathrm{add}}(s,s')\right).
\]

Finally,
\[
\alpha(H(S_K))=\max_{s}\mathrm{dp}^{\alpha}_L(s),\qquad \tau(H(S_K))=\min_{s}\mathrm{dp}^{\tau}_L(s).
\]

#### Proof

Because there are no cross-edges between copies (Lemma 2.2), a global independent set (resp. transversal) is precisely a choice of independent set (resp. transversal) in each copy, consistent on the two identified overlap vertices. The only consistency constraint is equality of the overlap/exit-entry boundary states. Additivity holds with the correction that overlap vertices are counted once globally, hence the “\(-|s_{\mathrm{in}}|\)” normalization in the local tables and the “\(+|t|\)” only at the start. ∎

---

## 4) Main recurrence: \(\tau=4+4K\) and \(\alpha=7+5K\)

### Theorem 4.1 (transversal number recurrence)

For every \(K\ge 0\),
\[
\tau(H(S_K)) = 4+4K.
\]

#### Proof

Let \(L=K+1\). We show \(\min_s \mathrm{dp}^{\tau}_L(s)=4L\).

From Lemma 3.2’s table, every transition satisfies \(T_{\mathrm{add}}(s,s')\ge 3\), and the only way to pay \(3\) is when \(s=3\) (both overlap vertices selected already). But also from the same table, any transition into \(s=3\) costs at least \(4\), and (crucially) from \(s\in\{0,1,2\}\) into \(s'=3\) costs \(5\). Thus “saving 1” on a step (paying 3 instead of 4) requires having previously “spent 1 extra” to reach state 3. Formally, for any two consecutive steps,
\[
T_{\mathrm{add}}(s,s') + T_{\mathrm{add}}(s',s'') \ge 8,
\]
because if \(s'\neq 3\) then both terms are \(\ge 4\), while if \(s'=3\) then the first term is \(\ge 5\) unless \(s=3\), and the second is \(\ge 3\), giving \(\ge 8\) either way. This implies the average cost per added copy is at least \(4\), hence \(\tau\ge 4L\).

On the other hand, choosing the constant state \(s=0\) for every interface (i.e. never selecting overlap vertices in the transversal) yields \(T_{\mathrm{add}}(0,0)=4\) for each step and \(\mathrm{dp}^{\tau}_1(0)=4\), achieving total \(4L\). Therefore \(\tau=4L=4+4K\). ∎

### Corollary 4.2 (independence number recurrence)

For every \(K\ge 0\),
\[
\alpha(H(S_K)) = 7+5K.
\]

#### Proof

By Corollary 1.4 and Theorem 4.1,
\[
\alpha(H(S_K)) = |S_K| - \tau(H(S_K)) = (11+9K)-(4+4K)=7+5K.
\]
∎

### Theorem 4.3 (Sidon subset size recurrence, assuming weak Sidon)

Assume each \(S_K\) is weak Sidon (e.g. each \(S_K\) is a \((4,5)\)-set as claimed in the cited construction statement). Then
\[
h(S_K)=7+5K.
\]

#### Proof

By Ma–Tang Lemma 2.3 for weak Sidon sets, \(h(S_K)=\alpha(H(S_K))\). Apply Corollary 4.2. ∎

---

## 5) Direct answers to the five focus questions

### (1) Why each iteration adds exactly 9 vertices?

Because \(L_{i+1}=\varphi^{i+1}(O)\) overlaps the existing union only in \(\varphi^i(101)\) and \(\varphi^i(119)\) (Lemma 1.3). So each new 11-vertex copy contributes \(11-2=9\) fresh vertices.

### (2) Why does \(\alpha\) increase by 5 and \(\tau\) by 4 per step?

Vertex count increases by \(+9\). The hypergraph structure forces \(\tau\) to increase by at least \(+4\) per added copy (Theorem 4.1, via the local 11-vertex DP table), hence \(\alpha=n-\tau\) increases by at most \(+5\); the DP shows this bound is met with equality.

### (3) What invariant/gadget decomposition explains the recurrence?

Lemma 2.2 is the invariant: **no 3-term AP uses vertices from two different layers**. Therefore \(H(S_K)\) is a chain of identical 11-vertex gadgets \(H(O)\) glued by identifying the two terminals \((101,119)\) of one copy with \((0,269)\) of the next. This is a “2-terminal” self-similar decomposition.

### (4) Can blocks be analyzed independently by a boundary-state DP on the 2-vertex overlaps?

Yes: because there are no cross-edges, the only coupling between blocks is the decision of whether to include/hit the two overlap vertices. This yields a 4-state DP (Lemma 3.3), whose local transition rules are computed once on the 11-vertex base gadget (Lemma 3.2).

### (5) What prevents “\(+6\) per \(+9\)”?

On a *single* gadget, if both entry overlap vertices are absent (\(s_{\mathrm{in}}=0\)), the local table allows an independent-set *increment* of \(6\) (Lemma 3.2). But achieving \(s_{\mathrm{in}}=0\) for a gadget means the *previous* gadget had \(s_{\mathrm{out}}=0\), and for \(s_{\mathrm{out}}=0\) the previous gadget’s best increment is only \(5\). Thus 6’s cannot chain: every attempt to “gain an extra 1” in one step forces losing that 1 elsewhere, and the best cycle mean is exactly \(5\) (equivalently, \(\tau\) has best cycle mean \(4\)). This is precisely what Theorem 4.1’s two-step lower bound captures on the transversal side.

---

## 6) What still needs verification (and how small it is)

To make the entire argument fully self-contained (independent of the external blog claim), the only finite checks needed are on the 11-vertex set \(O\):

1) **List of AP edges in \(O\)** (Lemma 3.2 first sentence).
2) **Local boundary tables \(I_{\mathrm{add}}\) and \(T_{\mathrm{add}}\)** (Lemma 3.2).
3) (Optional, if one wants \(h(S_K)\) rather than \(\alpha(H(S_K))\)) verify that each \(S_K\) is \((4,5)\), hence weak Sidon, so Ma–Tang Lemma 2.3 applies.

All other steps are structural: overlap arithmetic (Section 1), affine invariance (Lemma 2.1), and “no inter-layer AP edges” (Lemma 2.2, proved arithmetically rather than by enumeration).

