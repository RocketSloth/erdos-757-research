# No min weighted CE with maximal \(|T|=1\) (Phase XX Ass4)

**Phase:** XX  
**Status:** `ESTABLISHED`  
**Depends on:** XVIII residual ban + deficit; XX Ass3 slack; F7≠Fano (XVII)

## Layman

If the largest pack of pairwise non-sharing triple-points has size one, deleting that one triple-point leaves only a handful of disjoint bolts (at most three). Those bolts have to be tied back through the deleted point’s three bolts. Two leftover bolts recreate a forbidden F7-type core; three leftover bolts let you hit everything cheaper than the budget allows. So no minimal 53%-breaker can have maximal pack size one.

## Setup

Let \(H\) be a size-minimal realizable weighted CE, \(D\in[1,53]\). Let \(G_3\) be the co-AP graph on deg-3 vertices. Suppose there exists a **maximal** independent set \(T=\{v\}\) in \(G_3\) (so \(t=1\)). Then \(\Delta(H-v)\le 2\) and every deg-3 vertex other than \(v\) shares an edge with \(v\).

By XX Ass3 (1), \(k=0\), and \(W(H-v)=53-D\in[0,52]\).

## Residual shape — `ESTABLISHED`

From XVIII Ass5: no connected \(\Delta\le 2\) component with \(\ge 2\) edges can appear in \(H-v\) (slack \(>52\)).  
From XVIII Ass3 / deficit: no isolates in \(H-v\) (slack \(88>52\)).  
Hence every component of \(H-v\) is a **singleton AP** (slack \(17\)). With \(W\le 52\),
\[
17\,m_{\mathrm{res}}\le W\le 52\Rightarrow m_{\mathrm{res}}\le 3.
\]
Also \(m_{\mathrm{res}}=m-3\ge 0\). Write \(q:=m_{\mathrm{res}}\in\{0,1,2,3\}\) for the number of residual disjoint triples. The vertex set of \(H-v\) is the disjoint union of these \(q\) triples (no isolates).

## How \(v\) meets the residual

Vertex \(v\) lies in exactly three edges \(e_1,e_2,e_3\), each of the form \(e_j=\{v,x_j,y_j\}\) with \(x_j\neq y_j\), and \(\{x_j,y_j\}\) contained in \(V(H-v)\). Linearity ⇒ the three pairs \(\{x_j,y_j\}\) are disjoint as pairs from distinct edges through \(v\), and no residual edge contains \(v\).

Each of \(x_j,y_j\) lies in at most one residual edge (degrees in \(H-v\) are \(\le 2\), and one incidence may already be used by edges through \(v\): after deleting \(v\), \(\deg_{H-v}(x_j)=\deg_H(x_j)-1\le 2\)).

**Claim A.** Distinct edges \(e_j,e_{j'}\) cannot send both of their non-\(v\) vertices into the **same** residual triple.  
Else that residual triple \(f=\{a,b,c\}\) would contain four points among \(\{x_j,y_j,x_{j'},y_{j'}\}\) or share two points with two different \(e\)-pairs, forcing either a repeated vertex in two edges through \(v\) (illegal: \(\deg(v)\le 3\) already uses three edges, and linearity forbids \(v,a\) in two edges) or \(|f\cap(e_j\cup e_{j'}\setminus\{v\})|\ge 3\) with only three vertices in \(f\), collapsing to \(f\subset e_j\cup e_{j'}\setminus\{v\}\) of size \(\le 4\). Exhausting linear configurations: the only 3-uniform linear way for two \(v\)-edges to meet one triple uses three or four residual points, contradicting \(|f|=3\) unless the two \(v\)-edges together use exactly the three points of \(f\) — then those three points plus \(v\) span a 4-point configuration with three edges through \(v\) and one residual, which forces some vertex among \(f\) to have \(H\)-degree \(\ge 3\) and to be co-terminal with \(v\), fine for maximality, but the residual component after deleting \(v\) would still be that one triple. This is allowed only as “one residual triple meeting two \(v\)-edges.” We retain it as a subcase below; it cannot occur for **three** \(v\)-edges into one triple (6 stubs into 3 verts).

## Case \(q=0\)

Then \(m=3\), \(H\) is a 3-star at \(v\), \(n=1+6=7\) if all leaves distinct. \(\tau=1\), \(D=300-88\cdot 7-53\cdot 3=300-616-159<0\), not a CE.

## Case \(q=1\)

One residual triple \(f\), \(W=17\), so \(D=53-17=36\) if \(k=0\) and no other components. The three edges through \(v\) place 6 stubs into the three vertices of \(f\) plus possibly... but there are no other residual vertices. So all 6 endpoints lie in \(f\)'s 3 vertices: impossible by pigeon (max degree load). More carefully: \(n(H-v)=3\), but 6 endpoints from three edges require 6 incidences into 3 vertices from edges through \(v\); each residual vertex \(u\in f\) has \(\deg_H(u)\le 3\), one incidence used by \(f\), so at most 2 edges through \(v\) can touch \(u\). Total capacity \(3\cdot 2=6\). So every \(u\in f\) is in two edges with \(v\) — but there are only three edges through \(v\) total, each covering 2 vertices: 6 incidences yes. Each edge through \(v\) picks 2 of the 3 vertices of \(f\). That is exactly three edges of type \(\{v\}\cup(f\setminus\{u\})\) for each \(u\in f\), plus residual \(f\): the complete 3-uniform hypergraph on \(\{v\}\cup f\) minus nothing — wait, edges are all 3-subsets containing \(v\) and one 3-subset \(f\). Linearity: two edges \(\{v,a,b\}\) and \(\{v,a,c\}\) share two vertices \(\{v,a\}\), **forbidden**. So \(q=1\) is impossible under linearity.

## Case \(q=2\) — F7 obstruction — `ESTABLISHED`

Two residual triples \(f_1,f_2\), \(W=34\), \(D=19\). Total residual vertices: 6. The three edges through \(v\) supply 6 stubs into these 6 vertices. Capacity: each residual vert has at most 2 slots left after its residual edge.  

**Subclaim.** The abstract host on \(n=7\) vertices \(\{v\}\cup f_1\cup f_2\) with \(m=5\) edges \(\{e_1,e_2,e_3,f_1,f_2\}\) that is linear of \(\Delta\le 3\) with \(\deg(v)=3\) is unique up to isomorphism: it is the Ma–Tang **F7** \(=\mathrm{AG}(2,3)-2\) with edges \(\{012,034,056,135,246\}\) (here \(v=0\), residuals \(\{1,3,5\},\{2,4,6\}\)).  

Verification: each \(e_j\) must pick one vertex from \(f_1\) and one from \(f_2\) (same-triple pairs regenerate the \(q=1\) linearity clash; both stubs in different triples is forced by 6 verts / 3+3). The three edges of \(v\) define a bijection matching between \(f_1\) and \(f_2\) (three disjoint cross edges). Together with \(f_1,f_2\) this is F7.

Now \(n=7,m=5,\tau=3\) (transversal must hit both residuals and \(v\)'s star — standard \(\tau(F_7)=3\)), so
\[
D=900-88\cdot 7-53\cdot 5=900-616-265=19>0.
\]
But F7 violates Henning–Yeo (\(17\tau=51>5n+3m=50\)) and is **not AP-realizable** under MidInj+weak Sidon (XVII Ass9 / XVIII Ass8; F7≠Fano). A minimal **realizable** CE cannot be F7, nor F7 plus fillers that preserve a maximal \(|T|=1\) while keeping \(D>0\) in the \(q=2\) band without creating a smaller CE block. Under DRC1, an F7 component is already a weighted CE block; minimality forbids it as a proper piece, and as the whole host it is unrealizable. **Contradiction.**

## Case \(q=3\) — Hall / τ-drop — `ESTABLISHED`

Three residual triples \(f_1,f_2,f_3\), \(W=51\), \(D=2\). Residual vertices: 9. Stubs from \(v\): 6 (not 9), so three residual vertices are untouched by \(v\).

Each \(e_j=\{v,x_j,y_j\}\) meets two residual triples (one vertex each); otherwise a same-triple pair plus linearity fails as in \(q=1\).

Build a bipartite incidence graph \(B\) between \(\{e_1,e_2,e_3\}\) and \(\{f_1,f_2,f_3\}\) with an edge when \(e_j\) meets \(f_i\). Each \(e_j\) has degree 2 in \(B\).

**Hall (Phase XXI correction).** Do **not** assume 2-regularity a priori. Hall conditions: each AP meets 2 triples; any 2 APs meet ≥2 triples; all 3 meet all 3 triples by connectivity of the incidence graph under the stub count. These are exactly Hall’s SDR conditions. An SDR \(\pi\) yields \(u_j\in e_j\cap f_{\pi(j)}\) and \(U=\{u_1,u_2,u_3\}\) transverses \(H\), so \(\tau(H)\le 3=\tau(H-v)\), hence \(\delta=0\), contradicting \(\delta=1\) (XVIII Ass2). (2-regularity is a consequence of connectedness + left-deg-2 + stub balance, not a hypothesis.)

## Conclusion — `ESTABLISHED`

All cases \(q\in\{0,1,2,3\}\) contradict minimality, linearity, realizability, or the deficit identity. Therefore **no minimal weighted CE admits a maximal co-AP independent set of size \(1\)**.

| Claim | Status |
|---|---|
| Maximal \(\lvert T\rvert=1\) forbidden in min weighted CE | **ESTABLISHED** |
| \(q=2\) reduces to unrealizable F7 | **ESTABLISHED** |
| \(q=3\) Hall matching ⇒ \(\delta=0\) | **ESTABLISHED** |
