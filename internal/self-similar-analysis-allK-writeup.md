---
cursor:
  subagentId: "bc-db87289d-d2cd-59ba-8d1b-4af63f59ea82"
---

This file is a **store copy** of the workspace writeup `theory/known_results/self_similar_analysis.md`, provided so independent audits can read it without mounting the research checkout. The claim “`(4,5)` for all \(K\)” remains **awaiting remounted audit** (do not promote to ESTABLISHED based on this copy alone).

# Self-similar upper-bound family analysis (O + φ)

This note analyzes the erdosproblemaday construction:

- \(O=\{0,49,75,83,98,101,117,119,121,159,269\}\subset\mathbb Z\)
- \(\varphi(x)=101+\frac{18}{269}x=\frac{18x+27169}{269}\)
- \(S_K := \bigcup_{i=0}^K \varphi^i(O)\)

We focus on two claims:

- \(|S_K| = 11+9K\)
- \(h(S_K)=7+5K\), where \(h(A)\) denotes the size of a maximum 3-term-AP-free subset of \(A\)
  - **Note:** proving `h(S_K)=7+5K` for all \(K\) uses a gadget DP table on \(O\) that is **computer-checked**; the “all \(K\)” part is then a clean induction once localization is proved.

All arithmetic here is exact. Any explicitly “computer-checked” step is labeled.

## What is proved vs computer-checked (scope map)

- **Proved for all \(K\)**:
  - Lemma 1 (overlap structure) ⇒ \(|S_K|=11+9K\)
  - Theorem 3 (AP-localization): every 3AP edge of \(S_K\) lies in a single layer (see `theory/known_results/self_similar_localization.md`, independently audited in `verification/audits/self-similar-localization-audit.md`)
  - Therefore \(H(S_K)\) is exactly a chain of \(K+1\) copies of the 11-vertex gadget hypergraph \(H(O)\), glued along the 2-vertex overlap, with **no extra cross-layer edges**.

- **Finite computer-checked (on the 11-point gadget \(O\))**:
  - The 4×4 boundary-state transition table used in the DP proof of Theorem 4.
  - The base-layer boundary-conditioned maxima (outgoing state table for \(S_0=O\)).

- **Computer-checked only (bounded \(K\); extra sanity)**:
  - Direct `(4,5)` verification for \(S_K\) for \(K\le 6\) (sanity check; the all-\(K\) writeup appears later in this note and is awaiting independent audit).
  - See `data/certificates/self-similar-45-check-K0-K6-20261202T075328Z.json`.

## Notation and invariances

- Let \(L_i := \varphi^i(O)\) (a “layer”).
- \(\varphi\) is an affine map with nonzero slope, so it preserves 3-term arithmetic progressions:
  - \((a,b,c)\) is a 3AP iff \((\varphi(a),\varphi(b),\varphi(c))\) is a 3AP.
- Scaling/translation by an affine integer map \(x\mapsto ux+v\) with \(u\ne 0\) also preserves 3APs and the `(4,5)` 4-subset difference property.

## The overlap lemma and \(|S_K|=11+9K\)

### Lemma 1 (Only two overlaps, and only between consecutive layers)

For all \(i\ge 0\),

- \(L_{i+1}\cap L_i = \{\varphi^{i+1}(0),\varphi^{i+1}(269)\} = \{\varphi^i(101),\varphi^i(119)\}\).
- For \(j\le i-1\), \(L_{i+1}\cap L_j = \emptyset\).

#### Proof

First observe:

- \(\varphi\) is injective (it is affine with nonzero slope).
- \(\varphi(0)=101\in O\) and \(\varphi(269)=119\in O\).
- If \(\varphi(x)\in\mathbb Z\), then \(269 \mid (18x+27169)\). Since \(\gcd(18,269)=1\) and \(27169\equiv 0\pmod{269}\), this forces \(269\mid x\). With \(x\in O\subset[0,269]\), this implies \(x\in\{0,269\}\).

Now suppose \(L_i\cap L_j\ne\emptyset\) with \(i>j\). Then there exist \(u,v\in O\) such that
\[
\varphi^i(u)=\varphi^j(v).
\]
Applying the inverse map \(\varphi^{-j}\) (well-defined on \(\mathbb Q\)) gives
\[
\varphi^{i-j}(u)=v\in O\subset\mathbb Z.
\]
By the observation above, if \(i-j\ge 2\) then \(\varphi^{i-j}(u)\) has denominator \(269^{i-j}\) and cannot be an integer (since \(u\in[0,269]\) and the only way \(\varphi(\cdot)\) lands in \(\mathbb Z\) from \(O\) is \(u\in\{0,269\}\) at one step).
So necessarily \(i-j=1\), and then \(v=\varphi(u)\in O\) forces \(u\in\{0,269\}\), yielding exactly the two overlap points.

This proves the lemma. ∎

### Corollary 2 (Exact size)

\[
|S_K|=11+9K.
\]

#### Proof

We have \(|L_0|=|O|=11\).
By Lemma 1, for each \(i\ge 0\), the new layer \(L_{i+1}\) contributes exactly \(|O|-2=9\) new points beyond \(S_i\).
Hence \(|S_K|=11+9K\). ∎

## The 3AP localization theorem (needed for gadget gluing)

The overlap structure allows APs to reuse the shared boundary points. For the “gadget chain” proof of \(h(S_K)\), we need a **general** statement: no 3AP edge uses vertices from two different layers.

### Theorem 3 (Every 3AP edge is contained in a single layer)

If \(a,b,c\in S_K\) and \(a+c=2b\), then there exists \(i\in\{0,1,\dots,K\}\) such that \(\{a,b,c\}\subseteq L_i\).

**Proof.** See `theory/known_results/self_similar_localization.md`, which gives a valuation-based reduction to the two Diophantine cases \((m,n)\in\{(0,1),(1,1)\}\) and a finite classification on the 11-point base set \(O\). ∎

## Boundary-state decomposition for \(h(S_K)\)

Let \(H(A)\) be the 3-uniform hypergraph on vertex set \(A\) with edges = 3-term AP triples in \(A\).
Then \(h(A)=\alpha(H(A))\) is the maximum size of an independent set in this hypergraph.

Lemma 3 implies that \(H(S_K)\) is obtained by taking the union of the layer hypergraphs \(H(L_i)\) and identifying shared vertices (no extra edges appear).

### The gadget and its interfaces

We treat a single copy of \(O\) as a “gadget” with:

- **incoming boundary**: \(I=\{0,269\}\)
- **outgoing boundary**: \(O^\*=\{101,119\}\)

In the self-similar chain:

- the incoming boundary of layer \(i\ge 1\) is identified with the outgoing boundary of layer \(i-1\) (under \(\varphi^{i-1}\)),
- the remaining 9 vertices of the layer are new.

### Computer-checked DP table on the 11-point gadget

We compute (by exhaustive search on the gadget \(O\); see note below) the following quantity:

- For an incoming state \(s\in\{0,1\}^2\) describing which of \(\{0,269\}\) are forced **in** the independent set,
  compute, for each outgoing state \(s'\in\{0,1\}^2\) on \(\{101,119\}\),
  the maximum number of **new vertices** (i.e. vertices in \(O\setminus I\), 9 total) that can be selected while staying 3AP-free inside \(O\) and respecting the forced incoming inclusions/exclusions.

The resulting transition values (added independent vertices among the 9 new ones) are:

- Incoming \(s=00\): outgoing \(00\mapsto 5\), \(01\mapsto 6\), \(10\mapsto 6\), \(11\mapsto 6\)
- Incoming \(s\in\{01,10,11\}\): outgoing \(00\mapsto 4\), \(01\mapsto 5\), \(10\mapsto 5\), \(11\mapsto 5\)

Also for the base layer \(S_0=O\), the maximum independent set size conditioned on the outgoing state is:

- outgoing \(00\mapsto 6\), \(01\mapsto 7\), \(10\mapsto 7\), \(11\mapsto 7\)

**Computer-checked**: these values were computed by exhaustive enumeration of all subsets of \(O\) and checking 3AP-freeness against the 9 AP-edges inside \(O\).

**Important:** the DP table is the *only* ingredient in this note that is finite computer enumeration. The structural reduction (“no cross-layer edges”) needed to justify gluing is now proved for all \(K\) in `theory/known_results/self_similar_localization.md` and independently audited in `verification/audits/self-similar-localization-audit.md`.

**Reproducibility (certificate script).** The exhaustive DP table computation on \(O\) is reproduced by:

- `scripts/verify_gadget_dp_table.py` (writes a JSON dump of the 4×4 transition table and witness sets to `data/certificates/`).

### Theorem 4 (Exact \(h(S_K)\))

\[
h(S_K)=7+5K.
\]

#### Proof (DP induction; uses computer-checked gadget table)

Let \(A_K\) denote the maximum independent set size in \(S_K\).
Using the DP table above, each additional layer increases the optimum by exactly 5, starting from \(A_0=7\).
Thus \(A_K=7+5K\).

∎

### Corollary 5 (Transversal size)

Since \(|S_K|=11+9K\), we have
\[
\tau(H(S_K)) = |S_K| - \alpha(H(S_K)) = (11+9K)-(7+5K)=4+4K.
\]

## Verification artifacts

- Exact verifier output JSON for \(K=0..4\): `data/extremal_sets/self-similar-okphi-seednone-20261202T053115Z.json`.

## `(4,5)` for all \(K\): **ESTABLISHED (AUDITED; OL-70 remount)**

**Audit (REMOUNT):** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-self-similar-allK-audit.md`  
**Finite certificate (REMOUNT):** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase13-self-similar-allK-remount-OL70.json`

By `theory/lemmas/stronger_45_vs_weak_sidon.md`, we can use the equivalence

> `(4,5)` ⇔ (weak Sidon + linearity of \(H(A)\)).

So it suffices to show that every \(S_K\) is weak Sidon and that \(H(S_K)\) is linear.

### Lemma 6 (Canonical layer representation)

Every point \(x\in S_K\) has a unique representation \(x=\varphi^t(a)\) with \(0\le t\le K\) and \(a\in O\) such that:

- if \(t>0\) then \(a\notin\{0,269\}\).

*Reason.* The only overlaps are \(\varphi^t(0)=\varphi^{t-1}(101)\) and \(\varphi^t(269)=\varphi^{t-1}(119)\) (Lemma 1). Rewriting overlap points repeatedly pushes any \(a\in\{0,269\}\) down until \(t=0\). ∎

### Lemma 7 (Weak Sidon for all depths \(S_K\))

For every \(K\ge 0\), the set \(S_K\) is weak Sidon.

*Proof (269-adic top-level descent; repaired case analysis per OL-70 remount).*  
Let \(L\) be the fixed point of \(\varphi\):
\[
L=\frac{27169}{251},\qquad \varphi(x)-L = \frac{18}{269}(x-L).
\]
For \(a\in\mathbb Z\), define the integer
\[
u(a):=251a-27169=251a-101\cdot 269.
\]
Then for \(x=\varphi^t(a)\),
\[
x = L + \left(\frac{18}{269}\right)^t\frac{u(a)}{251}.
\]

Suppose there is a weak-Sidon collision in \(S_K\): two **distinct unordered pairs of distinct points** have equal sum. Writing everything in canonical form (Lemma 6), we have
\[
\varphi^{t_1}(a_1)+\varphi^{t_2}(a_2)=\varphi^{t_3}(a_3)+\varphi^{t_4}(a_4)
\]
with \(\{ \varphi^{t_1}(a_1),\varphi^{t_2}(a_2)\}\ne \{\varphi^{t_3}(a_3),\varphi^{t_4}(a_4)\}\) and each \((t_i,a_i)\) in canonical form (Lemma 6).

Let \(m=\max\{t_1,t_2,t_3,t_4\}\). Multiplying by \(251\cdot 269^m\) and cancelling the \(2L\) term yields the integer relation:
\[
18^{t_1}u(a_1)269^{m-t_1}+18^{t_2}u(a_2)269^{m-t_2}
=18^{t_3}u(a_3)269^{m-t_3}+18^{t_4}u(a_4)269^{m-t_4}.
\]
Reducing modulo \(269\), every term with \(t_i<m\) vanishes. Since \(18^m\) is invertible mod \(269\), we get:
\[
\sum_{i:\,t_i=m,\ i\in L} u(a_i)\ \equiv\ \sum_{j:\,t_j=m,\ j\in R} u(a_j)\pmod{269}.
\]
If \(m>0\), canonical form forces every max-level basepoint \(a\) to lie in \(NB:=O\setminus\{0,269\}\), so \(u(a)\not\equiv 0\pmod{269}\) and \(a\mapsto u(a)\bmod 269\) is injective on \(NB\) (finite checks).

Now do the max-level case analysis. Let \((n_L,n_R)\) be the numbers of max-level terms on the two sides; each is in \(\{0,1,2\}\).

- \((n_L,n_R)=(1,0)\) or \((0,1)\): gives \(u(a)\equiv 0\pmod{269}\), impossible for \(a\in NB\).
- \((2,0)\) or \((0,2)\): gives \(u(a)+u(b)\equiv 0\pmod{269}\), hence \(a+b\equiv 0\pmod{269}\) and since \(1\le a,b\le 268\) implies \(a+b=269\). This never occurs for distinct \(a,b\in NB\) (finite check).
- \((n_L,n_R)=(1,1)\): gives \(u(a)\equiv u(b)\pmod{269}\), so \(a=b\). Cancelling that identical max-level point forces equality of the partners, so the two unordered pairs were identical after all—contradiction.
- \((n_L,n_R)=(2,1)\) or \((1,2)\): yields \(u(a)+u(b)\equiv u(c)\pmod{269}\), i.e. \(a+b\equiv c\pmod{269}\) for distinct \(a,b,c\in NB\). There are **no** such triples (finite check).
- \((n_L,n_R)=(2,2)\): gives \(u(a)+u(b)\equiv u(c)+u(d)\pmod{269}\). There are **no** two distinct unordered pairs \(\{a,b\}\ne\{c,d\}\) in \(NB\) with equal sum even modulo \(269\) (finite check). Hence \(\{a,b\}=\{c,d\}\), contradicting “distinct pairs.”

Finally, if \(m=0\), then all points lie in \(O\), and \(O\) is weak Sidon (finite check).

Thus no weak-Sidon collision exists: \(S_K\) is weak Sidon. ∎

**Reproducibility (finite obligations used above).** The OL-70 remount certificate verifies the finite claims on \(O\) used in the case analysis:

- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase13-self-similar-allK-remount-OL70.json`

### Lemma 8 (Linearity of \(H(S_K)\))

The AP-hypergraph \(H(S_K)\) is linear for every \(K\).

*Proof (do not use the refuted “localization ⇒ linearity” leap).*  
By localization (Theorem 3), every 3AP edge lies in a single layer \(L_i\), so there are **no cross-layer edges**.

Within one layer \(L_i\), the hypergraph \(H(L_i)\) is an affine image of \(H(O)\), hence linear.

The only possible way linearity could fail in the glued union is if two edges from **adjacent** layers both contained the same two shared hinge vertices. Adjacent layers share exactly the overlap pair \(B=\{\varphi^i(101),\varphi^i(119)\}\), which is the **exit** pair of layer \(i\) and the **entry** pair of layer \(i+1\).

Finite check on the base gadget \(O\): **no** 3AP edge of \(O\) contains both entry terminals \(\{0,269\}\). Therefore layer \(i{+}1\) contributes **no** edge containing both vertices of \(B\). Hence at most one of the two adjacent layers can contribute an edge through \(B\), so two-layer double-bolting cannot occur.

Therefore \(H(S_K)\) is linear. ∎

### Theorem 9 (`(4,5)` for all \(K\))

For all \(K\ge 0\), \(S_K\) is `(4,5)`.

*Proof.* By Lemma 7, \(S_K\) is weak Sidon. By Lemma 8, \(H(S_K)\) is linear. Apply the workspace equivalence theorem `(4,5) ⇔ (weak Sidon + linearity)` from `theory/lemmas/stronger_45_vs_weak_sidon.md`. ∎

### Historical evidence (pre-proof; still useful for debugging)

#### Evidence: cross-layer 4-sets (small K)

To help structure an all-\(K\) proof, we computed (exactly) the minimum number of distinct positive differences among 4-sets, grouped by “layer-membership signature,” for \(S_K\) with \(K\le 2\):

- **Certificate (computer-checked; evidence only)**: `data/certificates/self-similar-45-cross-layer-analysis-K0-K2-20261202T173756Z.json`

Highlights from the summary tables:

- For \(K=1\) (two layers), **every** layer-signature has `min_kdiff ∈ {5,6}`; in particular there are cross-layer 4-sets with exactly **5** distinct positive differences (so a general proof must allow one distance collision).
- For \(K=2\) (three layers), the same phenomenon persists: across all observed layer-signatures, `min_kdiff ≥ 5`.

This does **not** prove `(4,5)` for all \(K\), but it suggests that a proof should focus on ruling out **two independent difference collisions** inside a 4-set that straddles layers (a finite Diophantine obstruction strategy, analogous in spirit to the AP-localization valuation reduction).

### New targeted evidence (kdiff=5 witnesses up to K=6)

We extended the cross-layer analysis by classifying **all** 4-sets \(B\subseteq S_K\) with exactly 5 distinct positive differences (the tight boundary case for `(4,5)`) for \(K\le 6\):

- **Certificate (computer-checked; evidence only)**: `data/certificates/self-similar-45-kdiff5-witnesses-K0-K6-20261202T182914Z.json`

Key empirical pattern visible in the certified summary tables:

- For \(K=2..6\), every kdiff=5 witness that spans **3 or more distinct layers** necessarily contains an **overlap point** (a point lying in two consecutive layers).  
  Concretely, in the breakdown `kdiff5_by_span_and_overlap`, there are **no** `3|no_overlap` or `4|no_overlap` entries for any \(K\le 6\).

This is still only evidence, but it suggests a plausible reduction strategy for an all-\(K\) proof:

1. show (by a valuation / scale-separation argument) that a 4-set with **two** independent difference collisions must either
   - be contained in \(\le 2\) consecutive layers, or
   - contain an overlap point (and perhaps reduce to a finite local neighborhood around that overlap);
2. discharge the remaining finite cases by checking 4-sets inside \(L_i\cup L_{i+1}\cup L_{i+2}\) up to the overlap identifications (a bounded gadget computation).

**Status:** this reduction is **INCOMPLETE**; only steps (finite evidence and formulation) are in hand.

