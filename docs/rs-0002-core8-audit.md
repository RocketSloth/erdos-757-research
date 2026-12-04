# RS-0002: Exact CORE8 census and dependency audit

Seat RS-IDEA-01 · `gpt-6.2-sol-medium` · base `beae4e55a0bcb5107363b73f07a03e35c8df2340` · December 3, 2026 (CST). This is a task report for integration into Phase XXVII, not a phase-completion declaration.

## Summary

The old check called some four-edge configurations an \(F_7\), which has five edges. Counting only \(F_7\)'s centered at the added vertex gives the requested **6 excluded / 9 left** for CORE8 plus a singleton and **12 excluded / 22 left** for two CORE8s. The rest of the host changes the result: all one-core obstructions violate the hereditary edge bound, and the four remaining two-core obstructions have exact integer \((4,5)\) realizations. Every one of those four uses vertex 4 in **both** cores. This verifies the component matching and gives a new proof of the existing **conditional** \(252/475\), with its hypotheses stated below. No new universal bound.

## 1. Definitions and proof of finite-search completeness

CORE8 has vertex set \(0,\ldots,7\) and edges \(012,234,145,356,067\); a singleton is one edge. The second component is translated by 8. A free pair is contained in no residual edge. Add a fresh center with three incident edges, each formed by adjoining the center to one of three disjoint free pairs. An obstruction means **no minimum residual vertex cover** meets all three pairs. A cross row means the endpoints touch both components; it does not mean every pair crosses.

Enumerating subsets by size until the first nonempty layer gives all minimum covers. On a disjoint union every minimum cover restricts to minimum covers in both components, and any combination of such covers is minimum. Enumerating six-element subsets and pairing the least remaining vertex with each possible partner in turn lists each unordered triple of disjoint pairs once. Rejecting blocked pairs imposes exactly freeness. For each component and minimum cover the verifier records the mask of pairs met; a pair of masks with union `111` is necessary and sufficient for recoverability. It independently checks the same classification for every triple by intersecting the three sets of full residual covers that meet the individual pairs.

The exact \(F_7\) test is for the template \(012,034,056,135,246\), not the Fano plane. Vertex 0 is its unique degree-3 vertex; its three star edges have disjoint endpoint pairs. The two remaining edges select complementary transversals, one endpoint from each pair each. Conversely those properties give an isomorphism: name the center 0, order the star pairs, and within each put the endpoint in the first transversal first. This also handles a non-induced copy when extra edges are present. To test the full host, run the same predicate at every vertex and each choice of three incident star edges.

For a \((4,5)\)-set \(A\subset\mathbb R\), all sums of *distinct* points (unordered pairs) are distinct: a repeated sum would come from four different points \(a<b<c<d\), with \(a+d=b+c\), giving the two distinct repeated distances \(b-a=d-c\) and \(c-a=d-b\). Thus a point is the midpoint of at most one 3-term AP. The largest and smallest points of any subset \(S\) cannot be such midpoints within \(S\). Therefore for \(|S|\ge2\) a subhypergraph on \(S\) has at most \(|S|-2\) edges (the hereditary edge bound, labeled “Hall” in the verifier). On a full host, if this fails on any set it fails on the union of the edges it contains, so the verifier need only enumerate unions of edge subsets. The AP hypergraph is also linear: two distinct 3-APs sharing two vertices would give two 3-APs on the same four points. Each progression repeats its step length on a particular pair of segments. Different step lengths cause two repetitions; equal step lengths give at least three segments of that length, since two consecutive segments determine their progression. Either way at most four distinct distances remain, a contradiction.

## 2. Census and exact exclusions

| Residual | Free pairs | Minimum covers | Disjoint pair triples | Obstructions | \(F_7\) at added center | Left after center \(F_7\) | Left after full-host hereditary check |
|---|---:|---:|---:|---:|---:|---:|---:|
| CORE8 + singleton | 37 | 39 | 2,119 | 15 | 6 | 9 | 0 |
| CORE8 + CORE8 | 90 | 169 | 51,068 | 34 | 12 | 22 | 4 |

One CORE8 has \(\tau=3\), 13 minimum covers (`013 025 034 035 045 046 126 136 137 146 246 256 257`), and 13 free pairs (`03 04 05 13 16 17 25 26 27 37 46 47 57`). Every vertex lies in some minimum cover and all 47 disjoint pairs of free pairs can be met by a minimum cover.

The right component contributes no cross obstructions in the singleton case. For internal obstructions, per CORE8:

| Induced residual edges on endpoints | Count | \(F_7\) at added center | \(F_7\) elsewhere only | No full-host \(F_7\) |
|---:|---:|---:|---:|---:|
| 1 | 4 | 0 | 4 | 0 |
| 2 | 11 | 6 | 0 | 5 |

For example `03/17/25` induces only `012` on its endpoints. This is not a center \(F_7\) even though a full-host copy occurs at residual vertex 2. The other three such rows are `05/13/27` (center 1), `13/26/57` (center 3), and `16/25/37` (center 5). The five rows with no full-host \(F_7\) are `04/13/27`, `04/17/25`, `13/25/47`, `13/46/57`, `25/37/46`. In fact **every** internal triple of disjoint free pairs (obstructed or not) is prohibited in a real host: the eight vertices of that CORE8 plus the center give eight edges on nine vertices, exceeding seven.

The resulting full-host \(F_7\) counts happen to equal the historical counts (10 and 20), but the shortcut is not a valid test; these counts do not account for the hereditary exclusion of all internal rows. All four cross rows have zero induced residual edges on the six endpoints, no \(F_7\) anywhere in their full local host, and no hereditary edge-bound violation. In local labels, choose \(\{0,4\}\) or \(\{4,6\}\) in each component and put the third pair between the two 7s. Thus each consumes one of the single attachment slots at vertex 4 in each component, under \(\Delta(H)\le3\).

## 3. Arithmetic audit

The three attachment edges need not have the center as their *arithmetic midpoint*. The exact verifier tries injective midpoint assignments and solves their linear AP equations over \(\mathbb Q\) by row reduction. On a rational kernel basis represent label \(v\) by its column \(q_v\) (scaled to integers with one common multiplier). Forced collisions mean \(q_u=q_v\); forced distinct-pair sum repetitions mean \(q_a+q_b=q_c+q_d\). For exactness, after prohibiting repeated sums, the indices with \(2q_m\) equal to any distinct-pair sum must be exactly the nominated midpoints; for each nominated midpoint the intended pair is the unique such pair.

All tests are necessary. If they pass, nonzero linear forms on the kernel remain separable at \((1,B,B^2,\ldots)\) for \(B=4\max_{v,i}|q_{v,i}|+2\): every forbidden equality gives a nonzero polynomial with integer coefficients of magnitude at most \(4\max|q_{v,i}|\), whose highest term dominates the others at \(B\). The constructed integer labels are checked directly by inspecting all four-point subsets and comparing the exact set of oriented AP edges. Pre-filtering residual orientations is sound because an exact realization of these hosts restricts to an exact realization on each residual component.

Independently of the published exclusion, the template \(F_7\) has 54 injective midpoint assignments; 30 force collisions, 24 force repeated distinct-pair sums. An embedded \(F_7\) in a \((4,5)\)-set would already saturate the hereditary cap on its seven vertices, so exact-template nonrealizability is sufficient. There are 76 viable orientations of CORE8 and 3 of a singleton. The verifier emits four independently validated integer witnesses (one per cross row). These prove existence for the full **two-core plus one center** local hosts, not extension to prescribed global hosts.

## 4. Downstream repair and limitations

**RS-0002-MATCH.** Let \(H\) be a linear 3-uniform hypergraph of maximum degree 3, satisfying the hereditary edge bound, and \(T\) an independent set in the stronger sense that each edge meets \(T\) in at most one vertex, each member of degree 3. Suppose \(R=H-T\) is a union exclusively of CORE8 components. Then the graph \(B\) whose vertices are those components and whose edges correspond to individually obstructed centers is a matching.

Proof. The attachment pairs of a center are free and disjoint by linearity. Give each pair the list of components it touches. If these three lists admit distinct representatives, choose in each respective component a minimum cover containing a nominated endpoint, and the union hits all pairs. Such representatives exist by Hall's marriage theorem unless a subfamily of two or three lists has fewer distinct components than lists. A two-list failure means both pairs are internal to the same core; they can be met jointly by one minimum cover (47-pair finite check). If the third pair touches an outside component it is then met independently. Otherwise all pairs are internal. A three-list failure means the endpoints touch at most two components. Consequently every obstruction localizes to at most two components. The hereditary edge bound rules out the one-core case, and the exact two-core census gives the four rows just described. Therefore each obstruction uses vertex 4 in both cores. Vertex 4 already has residual degree 2; at most one center can use its last degree slot because \(\Delta(H)\le3\). This excludes parallel edges too and proves that \(B\) is a matching. This statement does not require arithmetic beyond the stated combinatorial hypotheses.

This also classifies obstructions when \(R\) consists of CORE8s and singletons in an AP hypergraph: every singleton vertex is in a minimum cover, and no free pair is internal to a singleton, so the localization argument still holds. CORE8 plus singleton gives no realizable obstruction. On two singleton components a triple must pair across the partition, since no inside pair is free. The two singleton edges are complementary transversals of the pairs, hence form \(F_7\) with the added star and are not realizable. This confirms the CORE8–CORE8 term of Phase XXVI GOL1, but does **not** certify localization or capacities involving saturated trees or EXT14, the complete GOL1 bound, or a mixed \(\chi\le8\) bound.

**RS-0002-DENSITY.** Add \(m\le n\) to RS-0002-MATCH, as holds by midpoint injectivity for AP hypergraphs, and take \(n>0\). Write \(c=|V(B)|\) including isolated cores, \(b=|E(B)|\) (the number of obstructed centers), \(t=|T|\), and \(k=t-(\tau(H)-\tau(R))\).

For each recoverable center choose a minimum-cover witness; choose a witnessing endpoint per pair and record the at most three components containing these endpoints. Each recorded component uses at least one attachment incidence of this center. Each CORE8 has at most \(2+7=9\) such incidences across **all** centers, by the residual degree pattern and the maximum-degree hypothesis. In the graph on recoverable centers joining those sharing a recorded component, each vertex therefore has at most \(3(9-1)=24\) neighbors. Greedy coloring with 25 colors gives an independent class of size at least \((t-b)/25\). Its chosen covers can coexist because their recorded components are disjoint; choose arbitrary minimum covers elsewhere and include the remaining centers to cover \(H\). Thus \(k\ge(t-b)/25\ge(t-c/2)/25\).

Now \(n=t+8c,\ m=3t+5c\), so \(m\le n\) gives \(c\ge2t/3\), without an assumption about the number of vertices of an unspecified obstruction graph. Also \(\alpha(H)=n-\tau(H)=5c+k\). The desired inequality reduces to
\[
475\left(5c+\frac{t-c/2}{25}\right)-252(t+8c)
   =\frac{699}{2}\left(c-\frac{2t}{3}\right)\ge0.
\]
Hence \(\alpha(H)\ge252n/475\) under exactly the hypotheses above, not for general \((4,5)\)-sets. Similarly \(69c+300k\ge63c+12t\ge54t\), so the quoted weighted close holds in the pure CORE8 regime without a finite \(t\) cutoff.

The XXV explanation using a graph on centers and the internal \(9<12\) capacity argument does not prove a matching; in fact those internal obstruction patterns cannot occur at all. The XXVI change to a graph on components is the correct repair. The older CO2 argument asserting that pairwise compatibility suffices for simultaneous recovery is not a proof; no such implication is used here. The weaker \(534/1007\) follows numerically under the same pure CORE8 hypotheses, not from certifying the old CO2 mechanism. No claims are made about runs sharing results or about the separate incidence-tree audit.

## 5. Reproduction, ledger, and handoff

Run `python3 scripts/audit_rs0002_core8.py` (Python 3.12.3 used; standard library, no seed or inputs other than constants in the verifier). It prints the complete labeled census and witnesses as JSON. `--combinatorial-only` skips arithmetic while retaining both finite cover tests and all combinatorial exclusions. Historical reports and certificates are preserved; the census and dependent reasoning in this report explicitly supersede those parts of the XXIV–XXVI record.

Claim status: RS-0002-CENSUS is exact finite evidence; RS-0002-MATCH and RS-0002-DENSITY are proved under the stated hypotheses, pending independent review of this revision. Project ledger: \(9/17\) independently reproduced unconditional; \(9001/17000\) reported publicly, not independently reproduced here; \(252/475\) conditional only; \(5/9\) target. No new universal result and no change to unrelated conditional claims. Sources for the standard AP reduction: Ma–Tang, *Largest Sidon subsets in weak Sidon sets*, [arXiv:2602.23282](https://arxiv.org/abs/2602.23282), Lemmas 2.3–2.5 and 5.2 (the latter attributed to Gyárfás–Lehel, Prop. 2.6). Exact local \(F_7\) nonrealizability was independently checked here rather than assumed. In a weak Sidon set, equality of a distinct-pair sum with a doubled point is precisely a 3-AP; the \((4,5)\) Sidon bound therefore follows from the hypergraph independence bound.

Repository report: `/agent/repos/erdos-757-research/docs/rs-0002-core8-audit.md`. Verifier: `/agent/repos/erdos-757-research/scripts/audit_rs0002_core8.py`. Owner handoff, including the full executable verifier: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/RS-0002-IDEA-SEAT-HANDOFF.md`.
