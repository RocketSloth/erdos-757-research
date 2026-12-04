---
cursor:
  subagentId: "bc-eb518751-f335-5796-9239-8a80ecb55666"
---

# Phase XXVII complete report — RS-0001 proof seat

- Date: December 3, 2026 (CST).
- Worker: RS-PROOF-01, `gpt-6.2-sol-high`, [Cursor Cloud run](https://cursor.com/agents/bc-eb518751-f335-5796-9239-8a80ecb55666). Local branch created at 8:45:32 PM CST; claim recorded in the Project tracker.
- Input: `beae4e55a0bcb5107363b73f07a03e35c8df2340` ([research PR](https://github.com/RocketSloth/erdos-757-research/pull/1)); `ad28c3555b234e22057ba086e60625e0b7d355cb` ([governance PR](https://github.com/RocketSloth/erdos-757-research/pull/4)) consulted for process only.
- Exact paths: `/agent/repos/erdos-757-research/PHASE_XXVII_COMPLETE_REPORT.md`; assigned Project handoff `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/RS-0001-PROOF-SEAT-HANDOFF.md`.
- Status: submitted for independent review under the owner-directed relaunch of [RS-0001](https://github.com/RocketSloth/erdos-757-research/issues/2). No merge or self-approval. This is the complete **RS-0001 contribution**, not a combined Phase XXVII close or a resolution of the separate CORE8 obstruction audit.

## 1. Plain-English summary

The old construction gave each connecting triple a block used by no other connector. A connecting triple can instead join three blocks that each lead to another connector. This occurs in exactly one of the three rank-four shapes. The missing 27-point example is an exact arithmetic progression hypergraph of a \((4,5)\)-set, and can be the entire remainder after deletion of a maximal set of degree-three centers, even when there is no recovery. It is not a weighted counterexample.

The corrected positive-deficit census still has ten types, and all ten have standalone arithmetic realizations. Two transversal rules and the tree obstruction localization survive. The bound of one obstructed center per connector needs connectedness or the local midpoint bound; the global edge count alone is insufficient on disconnected abstract hosts. Mixed-component obstruction and recovery claims are not certified here.

## 2. Claim ledger and conventions

| ID | Conclusion | Status and dependency |
|---|---|---|
| RS-0001-TREE | Rank-\(r\) saturated trees are exactly the distinct-slot expansions of the incidence trees defined below; rank 0–4 counts \(1,1,1,2,3\). | General proof and exhaustive finite census, pending independent audit. |
| RS-0001-AP | Every such tree has an integer \((4,5)\)-realization. The missing rank-four shape is the whole residual in a connected subcubic \((4,5)\)-host with \(t=1,k=0\). | Constructive proof and exact certificate; no weighted violation. |
| RS-0001-TCP | One point per block; a prescription on at most two blocks always extends; on three blocks precisely the prescriptions missing their common connector fail. | General proof by Hall. |
| RS-0001-TOL1 | A degree-three center with all six endpoints in a saturated-tree forest is either recoverable alone, spans an exact \(F_7\), or localizes to one connector's three blocks. | General proof; applies to trees and singleton blocks, not arbitrary mixed residual types. |
| RS-0001-TOL2 | At most one obstructed selected center is localized per connector in a linear subcubic host with the local midpoint bound; connectedness plus the global count also suffices. | General proof. Global-count-only interpretation for disconnected hosts refuted. |
| RS-C0005 / RS-0001-FDC | Exactly ten connected \(L>0\) types under linearity and \(\Delta\le2\), and all ten admit standalone \((4,5)\)-realizations. | Haxell–Scott cutoff and row bounds; complete independent enumerator and certificates. No minimal-counterexample or joint embedding claim. |

Use \(n=|V|,\ m=|E|,\ p=n-m,\ \tau=\) minimum transversal size, \(W=88n+53m-300\tau,\ L=53p-2W=600\tau-123n-159m\). A \((4,5)\)-set has at least five distinct positive distances on each four-point subset. The AP hypergraph includes exactly all three-term progressions. A weak Sidon set has distinct sums of distinct unordered pairs. Midpoint injectivity (MidInj) implies \(m(S)\le |S|-2\) for any vertex subset \(S\) of size at least two by excluding its extrema as midpoints. This hereditary inequality is stronger than one numerical inequality on the full host.

## 3. Complete proofs

### TREE: equivalence and exhaustive generation

For connected linear 3-graphs of maximum vertex degree two and with at least one edge, take the **dual intersection graph** \(G\) whose vertices are hyperedges and whose graph edges are their intersections. It is connected, simple and subcubic. The dual reconstructs the hypergraph uniquely up to isomorphism: one shared vertex per graph edge, padding each graph vertex to a triple with private points. Put \(\ell=|E(G)|\). Then \(n=3m-\ell\), and \(\tau=m-\nu(G)\), where \(\nu\) is maximum matching size. A dual matching of size \(\nu\) hits \(2\nu\) hyperedges with \(\nu\) points; hit the remaining edges independently to get the upper bound. Conversely, assign each hyperedge to one point of a transversal. The size-two groups of assigned edges form a matching of size at least \(m-\tau\). Connectedness gives \(n\le2m+1\), with equality exactly for a dual tree; the original bipartite point–hyperedge incidence graph is then also a tree, obtained by subdivision and addition of leaves.

Define a saturated tree by \(n=2m+1,\ m=3r+1,\ \tau=2r+1\) for \(r\ge0\). In its dual tree, \(\nu=r\). A tree has a vertex cover of size \(\nu\): inductively, for a leaf \(u\) and its neighbor \(v\), a maximum matching can contain \(uv\) (swap any other matched edge at \(v\), or add \(uv\)); a minimum vertex cover can contain \(v\) and not \(u\) (replace \(u\) by \(v\) if needed). In each case delete \(u,v\), applying the same argument to the resulting forest. In our dual, a size-\(r\) cover must be independent and all its vertices have degree three: counting incidences with the cover gives \(3r=|E(G)|\le \sum_{v\in C}\deg v\le3r\); equality means no edge is counted twice. Its complement is independent as well. For \(r>0\) this is the unique smaller color class of the connected bipartition. Call its elements **connectors**, and the other \(2r+1\) elements **blocks**. Each block gives a disjoint private triple of points in the original hypergraph; each connector joins three blocks, using a distinct slot at every incidence. For \(r=0\) the graph is a single block.

Conversely, take a bipartite tree with \(r\) connector nodes, each of degree three, and block nodes of degree at most three. It has \(2r+1\) blocks. Expanding each block to a triple and each connector to the triple of incident slots gives a linear degree-at-most-two hypergraph. The disjoint blocks give the lower bound \(2r+1\) for \(\tau\); orient the tree from one block and assign each connector a distinct child block to hit it. Complete the choice to one point per block. Thus \((n,m,\tau,p,W,L)=(6r+3,3r+1,2r+1,3r+2,87r+17,72-15r)\). In particular \(L>0\) exactly for ranks 0–4. Any two slot assignments of the same tree are related by permutations inside the blocks. Conversely any hypergraph isomorphism induces a dual graph isomorphism preserving the unique coloring; thus there is neither overcount nor undercount.

Root the contracted incidence tree at any block. A deepest connector has exactly two leaf-block children, so deletion of that connector and those two blocks leaves an admissible tree with one fewer connector. Inverting this deletion attaches a connector and two new blocks to any block of degree less than three. This proves completeness of `census()` for every rank. Tree keys are complete: for a rooted node, record its color and the sorted multiset of child keys; induction gives exactly rooted color-preserving isomorphism. Minimizing over all block roots removes the rooting. No non-tree graph is fed into this canonicalizer.

An independent small-rank count shows where the old proof failed. If every connector has a leaf block, delete one such leaf per connector and suppress the resulting degree-two connector nodes. This gives an ordinary tree of degree at most three, and any choice of leaves gives the same isomorphism type (leaves of a common connector are interchangeable). The inverse is the old construction. The eligible ordinary trees of one through four edges are: single edge; path; path and 3-star; path and a degree-three fork with arm lengths \(2,1,1\). The 4-star is not eligible. If a connector has no leaf block, deleting that connector leaves three branches, each with another connector. This requires \(r\ge4\). For \(r=4\) each branch then has exactly one connector meeting the central connector through a degree-two block and ending in two leaves. This is one new type, with degrees \((n_1,n_2,n_3)=(6,3,4)\) in the dual, the same degree row as the rank-four path. The fork has row \((7,1,5)\). Degrees and \(\tau\) are not an isomorphism test.

### AP: exact arithmetic extension, witness and host

One can add a new progression through one old point \(a\) to any nonempty nonnegative weak Sidon realization. If \(M\) is the old maximum, introduce \(t=10(M+1)\) and \(2t-a\). Write each coordinate as a multiple of \(t\) plus an offset of absolute value at most \(M\). Any equal pair sum must have equal \(t\)-coefficients since the error is at most \(4M<t\). Coefficients \(0,1,2,3\) distinguish the subset of new points used, so cancellation reduces equality to old weak Sidon or equality of the remaining old points. For a three-term AP the same coefficient argument forces the three coefficients to be all zero or to be \(0,1,2\), in order. With \(0,1,2\), the progression equation forces its old endpoint to be \(a\). Thus the extension produces exactly the new edge and preserves weak Sidon and linearity.

In a finite original incidence tree, traverse from a point root and add each edge through its parent point with two new points. The resulting integer set has the required hypergraph. Weak Sidon plus linearity imply \((4,5)\): two equal distances on disjoint pairs yield an equal sum on two distinct pairs, and equal distances on pairs sharing one point correspond to an AP. A four-point set contains at most one AP by linearity; hence among its six distance instances at most one pair is equal. Also, weak Sidon directly gives distinct AP midpoints.

The [owner's blocking witness](https://github.com/RocketSloth/erdos-757-research/pull/1#issuecomment-7398494081) has blocks \(\{3i,3i+1,3i+2\}\) for \(0\le i<9\) and connectors \(\{0,3,6\},\{1,9,12\},\{4,15,18\},\{7,21,24\}\). The cover \(\{0,3,7,9,12,15,18,21,24\}\) and nine disjoint blocks certify \(\tau=9\). It has \((n,m,\tau,W,L)=(27,13,9,365,12)\), \(p=14\) and \(\alpha=18\); the first connector has no private leaf block. The script prints all 27 integer coordinates and independently tests distinct points, all pair sums, all APs and all four-point subsets.

For a stronger host test, start with the first three blocks, the first connector and center 27 with pairs \((0,4),(1,7),(2,8)\). The coordinates for labels \(0,\ldots,8,27\) are \((237,235,239,129,258,0,183,191,199,279)\); the full-host check verifies this seed as an induced subset. Extend through the other nine witness edges, each through just one existing point. The degree-three vertices are \(0,1,4,7,27\), with each of the other four sharing an edge with 27; thus \(T=\{27\}\) is maximal independent in the degree-three co-AP graph. The host is connected, linear, subcubic, MidInj, \(F_7\)-free by the cited AP theorem, has no residual isolates, and its entire residual is the witness. To hit the three disjoint center pairs with three block choices, selecting \(0\) from the first pair would leave only vertices \(7,8\) in the same block for the other two. Thus the distinct-block selections are \(\{4,1,8\}\) and \(\{4,7,2\}\); both miss \(\{0,3,6\}\). Therefore no size-nine host transversal exists, and the witness cover plus 27 proves \(\tau(H)=10\). So \((n,m,t,k,W)=(28,16,1,0,312)\). This construction is not edge-critical: deleting the second connector preserves the nine-block lower bound and the same local impossibility for size nine. It meets the stated local and maximal-center hypotheses but is not evidence that the witness occurs in a deletion-resilient minimal weighted counterexample.

### TCP: extension by Hall's theorem

Every minimum transversal chooses one point per disjoint block. For a connector subset \(X\ne\varnothing\), the subgraph induced by \(X\) and their neighbor blocks is a forest with \(3|X|\) edges. If it has \(c(X)\) components, then \(|N(X)|=2|X|+c(X)\). With a prescription on a set \(P\) of blocks, discard already hit connectors. The remainder is extendible exactly when it can be matched to distinct unprescribed blocks. Necessity follows because one chosen slot cannot serve two connectors. Sufficiency follows by taking the incident slot in each matched block and filling all other choices arbitrarily. For any remaining connector subset \(X\), if \(|P|\le3\), then \(|N(X)\setminus P|\ge 2|X|+c(X)-3\ge |X|\) for \(|X|\ge2\). For \(|X|=1\) the only failure is when all three of its blocks were prescribed and none of their choices hit it. The same proof applies to a disjoint union of such trees and singleton blocks. For larger prescriptions the full matching criterion is needed.

### TOL1: local obstruction and exact \(F_7\)

The attachment pairs of a center are disjoint by linearity, and free: no pair is contained in a residual hyperedge. Assume all six endpoints are in the forest of saturated components and singletons. A center is obstructed if no residual minimum transversal hits all three pairs. Assigning a pair to one of the blocks it meets is a system of distinct representatives problem. Each pair meets two distinct blocks since it is free. If no distinct assignment exists, Hall's only possible failure is that all three pairs meet the same two blocks. Their endpoints are all six points of those two disjoint triples and each pair crosses the partition. Together with the center's three edges this is precisely \(F_7=\{012,034,056,135,246\}\) up to relabeling, not the Fano plane. \(F_7\) is forbidden in a \((4,5)\)-set by Gyárfás–Lehel, Prop. 2.6, as stated in [Ma–Tang, Lemma 5.2](https://arxiv.org/abs/2602.23282). Only this five-edge pattern, not a single residual edge on the six points, is used.

If there is a distinct assignment, choose its three endpoint slots. If the center is obstructed, TCP says those slots miss a connector whose blocks are exactly the three prescribed blocks. Any endpoint outside those blocks could replace the chosen endpoint of its own pair. The new prescription shares two blocks with the original. Two distinct connectors cannot have two shared blocks (a 4-cycle), so TCP would extend the new prescription, a contradiction. Thus all six endpoints lie within one connector claw (its three blocks and their connector). The claw is unique since the six points span three blocks. Conversely, with all endpoints in a claw, whether its own minimum transversals hit the pairs decides the problem: such a choice on the three blocks already hits their connector and therefore extends by TCP. No outside residual edge creates extra blocked pairs within the claw, since any other connector meets at most one of the three blocks.

For the finite (single-tree) census, an exact \(F_7\) obstruction must have two blocks as its residual sides. If one side were itself a connector, choosing the whole connector as the prescription would hit three pairs and extend by TCP. Two blocks yield six pair matchings when not adjacent to a common connector, and four otherwise (two matchings use the blocked pair of connector slots). There are \(3r\) adjacent block pairs, each counted once. Thus exact \(F_7\) kills total \(6\binom{2r+1}{2}-6r=12r^2\). A single claw has 32 post-\(F_7\) survivors by the exact finite check in §5. Localization and extension show that the full tree has \(32r\) such patterns; no claim that every pattern can be separately attached arithmetically is made.

### TOL2: local capacity is not the global edge bound

Within one claw there are three degree-two points in the four claw edges and six degree-one points. A subcubic host can add at most \(3\cdot1+6\cdot2=12\) incidences there. Two selected centers would need exactly 12 (six each); any extra edge touching the claw only reduces capacity. Their eleven points (claw plus two centers) would support at least ten edges (four plus six), which contradicts the local MidInj inequality \(m(S)\le |S|-2=9\). If the only assumption is one numerical global \(m\le n-2\), connectedness also suffices: every claw point and both centers would already have degree three, so the 11-point configuration would be an entire component and hence the whole host. Without connectedness or hereditary MidInj the explicit example in §6 refutes the implication. With TOL1 this bounds the number of obstructed centers whose endpoints all lie in the tree forest by the number of its connectors. No CORE8 or EXT14 attachment classification is used here.

### FDC1: close the finite domain without sampling

For \(m\ge2\) and a connected dual, write \((a,b,c)=(n_1,n_2,n_3)\) for its counts of degrees \(1,2,3\). The five lower bounds on \(\nu\) from [Haxell–Scott, Theorem 3](https://arxiv.org/abs/1406.7227) are
\[
\frac{a+b-1}{2},\quad\frac{b+2a-3}{3},\quad
\frac{c+2b+a-2}{4},\quad\frac{7c+6b+3a-2}{16},\quad
\frac{4c+3b+2a-1}{9}.
\]
The fifth gives \(9\tau\le2n+2m+1\) by the dual count. Hence \(L\le(31n-77m+200)/3\le77-5m<0\) for \(m\ge16\). An isolated point has \(L=-123\); a single triple has \(L=72\).

For \(2\le m\le15\), iterate all nonnegative \(a+b+c=m\) and all integer \(\nu\le\lfloor m/2\rfloor\) satisfying the five inequalities, an even degree sum with \(\ell=(a+2b+3c)/2\ge m-1\), the simple graph upper bound on \(\ell\), and positive \(L\) with \(n=3m-\ell,\ \tau=m-\nu\). These necessary conditions leave exactly the nine rows in §5. Six rows have \(\ell=m-1\) and are exactly the saturated tree cases proved above. For each of the other three rows, label graph vertices by their ordered degree list and process them in order, connecting the current vertex to every subset of remaining vertices of the required size with positive remaining degree. Subtract the chosen incidences and recurse. Each graph makes exactly one branch choice at each step, and all generated graphs have the required degrees. Test connectedness and compute maximum matching by branching on an active vertex being unmatched or matched to each active neighbor. Quotient positive cases by every permutation inside each degree class, which is exactly the possible space of degree-preserving relabelings. This is a finite exhaustive verification, not sampling or an unexplained claim of uniqueness.

The five-edge non-tree result is CORE8 with edges \(012,234,145,356,067\); the eight-edge result adds \(789,\{8,10,11\},\{9,12,13\}\) (EXT14). The exact CORE8 coordinates in label order are \((74,73,75,150,0,146,154,234)\). Adding the three new edges through one existing point at a time gives the exact EXT14 certificate. Both are directly checked for all APs, pair sums and four-sets, so all ten types, including the eight trees with singleton counted once, are individually arithmetic. This does not certify any joint packing of the ten types or any minimum-counterexample restrictions on their occurrence.

## 4. Executable verifier

From the research checkout: `python3 scripts/verify_rs0001_incidence_trees.py` (tested with Python 3.12.3, stdlib only, deterministic, no random seeds or external input data; do not use `-O`). Or save the complete source below to a Python file and run it anywhere. It checks every generated incidence tree of ranks 0–4, every prescription of size up to three, every triple of disjoint free pairs on these trees, every non-tree dual in the screened degree rows, the integer certificates, and the global-only TOL2 counterexample. Success terminates with `FDC TOTAL 10` and `RS-0001 PASS`.

Verifier SHA-256: `e1ade22e61fdb81b68c51396d2da0569d700df4cf5937384a6642cdd1faee5d0`.

```python
#!/usr/bin/env python3
"""RS-0001 exact verifier; Python 3 standard library only, no input files."""

from collections import Counter
from functools import cache
from itertools import combinations, permutations, product
from sys import flags


def bits(items):
    return sum(1 << x for x in items)


def graph(m, edges):
    adj = [set() for _ in range(m)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    return tuple(adj)


def connected(adj):
    seen = {0}
    todo = [0]
    while todo:
        for v in adj[todo.pop()] - seen:
            seen.add(v)
            todo.append(v)
    return len(seen) == len(adj)


def dual(edges):
    return graph(len(edges), ((i, j) for i, j in combinations(range(len(edges)), 2)
                              if set(edges[i]) & set(edges[j])))


def max_matching(adj):
    @cache
    def rec(remaining):
        if not remaining:
            return 0
        v = (remaining & -remaining).bit_length() - 1
        rest = remaining ^ (1 << v)
        return max([rec(rest)] + [1 + rec(rest ^ (1 << u))
                                  for u in adj[v] if rest & (1 << u)])

    return rec((1 << len(adj)) - 1)


def parameters(edges):
    n = len(set().union(*map(set, edges)))
    m = len(edges)
    tau = m - max_matching(dual(edges))
    w = 88 * n + 53 * m - 300 * tau
    return n, m, tau, w, 53 * (n - m) - 2 * w


def assert_linear(edges, ceiling):
    assert all(len(e) == len(set(e)) == 3 for e in edges)
    assert all(len(set(e) & set(f)) <= 1 for e, f in combinations(edges, 2))
    assert max(Counter(v for e in edges for v in e).values()) <= ceiling


def block_tree_key(b, triples):
    """Canonical code: unordered rooted tree at every possible block root."""
    adj = graph(b + len(triples), ((v, b + j) for j, t in enumerate(triples) for v in t))

    def rooted(v, p):
        return v >= b, tuple(sorted(rooted(u, v) for u in adj[v] if u != p))

    return min(rooted(v, -1) for v in range(b))


def census(max_rank):
    level = {block_tree_key(1, ()): ()}
    yield level
    for r in range(1, max_rank + 1):
        b = 2 * r - 1
        new = {}
        for old in level.values():
            used = Counter(v for edge in old for v in edge)
            for v in range(b):
                if used[v] < 3:
                    candidate = (*old, (v, b, b + 1))
                    new.setdefault(block_tree_key(b + 2, candidate), candidate)
        level = new
        yield level


def expand(triples):
    b = 2 * len(triples) + 1
    blocks = tuple((3 * i, 3 * i + 1, 3 * i + 2) for i in range(b))
    used = Counter()
    connectors = []
    for triple in triples:
        connectors.append(tuple(blocks[i][used[i]] for i in triple))
        used.update(triple)
    return blocks, tuple(connectors)


def realize_extensions(edges, seed):
    """Recursively choose an old endpoint a and introduce t, 2*t-a."""
    values = dict(seed)
    pending = list(edges)
    while pending:
        i = next(i for i, e in enumerate(pending) if len(set(e) & values.keys()) == 1)
        edge = pending.pop(i)
        a = next(v for v in edge if v in values)
        u, v = sorted(set(edge) - values.keys())
        t = 10 * (max(values.values()) + 1)
        values[u], values[v] = t, 2 * t - values[a]
    return tuple(values[i] for i in range(len(values)))


def realize_tree(edges):
    return realize_extensions(edges, {min(min(e) for e in edges): 0})


def assert_arithmetic(edges, values):
    assert len(set(values)) == len(values)
    sums = [a + b for a, b in combinations(values, 2)]
    assert len(set(sums)) == len(sums)
    aps = {triple for triple in combinations(range(len(values)), 3)
           if (s := sorted(values[i] for i in triple))[0] + s[2] == 2 * s[1]}
    assert aps == {tuple(sorted(e)) for e in edges}
    for quad in combinations(values, 4):
        assert len({abs(a - b) for a, b in combinations(quad, 2)}) >= 5


def exact_f7(pairs, edges):
    support = {v for pair in pairs for v in pair}
    residual = [set(e) for e in edges if set(e) <= support]
    return any(a.isdisjoint(b) and all(len(a.intersection(pair)) == 1 for pair in pairs)
               for a, b in combinations(residual, 2))


def has_f7(edges):
    for v in set().union(*map(set, edges)):
        star = [set(e) - {v} for e in edges if v in e]
        for pairs in combinations(star, 3):
            if len(set().union(*pairs)) == 6 and exact_f7(pairs, [e for e in edges if v not in e]):
                return True
    return False


def tcp_tol(blocks, connectors):
    n = 3 * len(blocks)
    edges = (*blocks, *connectors)
    conn_masks = tuple(map(bits, connectors))
    covers = [mask for choice in product(*blocks)
              for mask in (bits(choice),) if all(mask & e for e in conn_masks)]
    assert covers
    cover_index = [sum(1 << j for j, cover in enumerate(covers) if cover & (1 << v))
                   for v in range(n)]
    for k in range(1, 4):
        fails = 0
        for selected_blocks in combinations(blocks, k):
            neighbors = {v for block in selected_blocks for v in block}
            missed = [e for e in connectors if set(e) <= neighbors]
            for choice in product(*selected_blocks):
                compatible = (1 << len(covers)) - 1
                for v in choice:
                    compatible &= cover_index[v]
                actual = not compatible
                expected = any(set(e).isdisjoint(choice) for e in missed)
                assert actual == expected
                fails += actual
        assert fails == (8 * len(connectors) if k == 3 else 0)

    blocked = {pair for e in edges for pair in combinations(sorted(e), 2)}
    free = set(combinations(range(n), 2)) - blocked
    claws = [{v for slot in e for v in blocks[slot // 3]} for e in connectors]
    rows = [(p, bits(p), cover_index[p[0]] | cover_index[p[1]]) for p in sorted(free)]
    survivor_records = []
    triples = obstructions = kills = 0
    for i, (p, pm, pc) in enumerate(rows):
        for j in range(i + 1, len(rows)):
            q, qm, qc = rows[j]
            if pm & qm:
                continue
            used = pm | qm
            cover_both = pc & qc
            for k in range(j + 1, len(rows)):
                s, sm, sc = rows[k]
                if used & sm:
                    continue
                triples += 1
                if cover_both & sc:
                    continue
                obstructions += 1
                pairs = (p, q, s)
                if exact_f7(pairs, edges):
                    kills += 1
                    continue
                support = {v for pair in pairs for v in pair}
                assert any(support <= claw for claw in claws), pairs
                survivor_records.append(pairs)
    return (len(covers), len(free), triples, obstructions, kills, len(survivor_records)), survivor_records


def hs_degrees():
    for m in range(2, 16):
        for a in range(m + 1):
            for b in range(m - a + 1):
                c = m - a - b
                twice = a + 2 * b + 3 * c
                if twice % 2 or not 2 * (m - 1) <= twice <= m * (m - 1):
                    continue
                n = 3 * m - twice // 2
                for nu in range(m // 2 + 1):
                    if (2 * nu < a + b - 1 or 3 * nu < b + 2 * a - 3
                            or 4 * nu < c + 2 * b + a - 2
                            or 16 * nu < 7 * c + 6 * b + 3 * a - 2
                            or 9 * nu < 4 * c + 3 * b + 2 * a - 1):
                        continue
                    loss = 600 * (m - nu) - 123 * n - 159 * m
                    if loss > 0:
                        yield m, a, b, c, n, nu, loss


def degree_graphs(degrees):
    """All simple labelled graphs with this ordered degree list, once each."""
    def rec(i, remaining, edges):
        if i == len(degrees):
            yield edges
            return
        neighbors = [j for j in range(i + 1, len(degrees)) if remaining[j] > 0]
        for ns in combinations(neighbors, remaining[i]):
            nxt = list(remaining)
            for j in ns:
                nxt[j] -= 1
            yield from rec(i + 1, nxt, (*edges, *((i, j) for j in ns)))
    yield from rec(0, degrees, ())


def degree_key(edges, a, b, c):
    return min(tuple(sorted(tuple(sorted((perm[u], perm[v]))) for u, v in edges))
               for x, y, z in product(permutations(range(a)),
                                      permutations(range(a, a + b)),
                                      permutations(range(a + b, a + b + c)))
               for perm in (x + y + z,))


def fdc_non_trees(rows):
    for m, a, b, c, n, nu, _ in rows:
        if n == 2 * m + 1:
            continue
        hist = Counter()
        reps = set()
        for edges in degree_graphs([1] * a + [2] * b + [3] * c):
            adj = graph(m, edges)
            if connected(adj):
                actual = max_matching(adj)
                hist[actual] += 1
                if actual == nu:
                    reps.add(degree_key(edges, a, b, c))
        print("FDC non-tree", m, a, b, c, "connected-labelled matching histogram",
              sorted(hist.items()), "positive isomorphism classes", len(reps), sorted(reps))
        yield (m, a, b, c), reps, hist


def main():
    if flags.optimize:
        raise SystemExit("Run without -O: verification uses assertions.")
    tree_rows = set()
    expected_shape_counts = [1, 1, 1, 2, 3]
    witness_triples = ((0, 1, 2), (0, 3, 4), (1, 5, 6), (2, 7, 8))
    witness_key = block_tree_key(9, witness_triples)
    rank_one = None
    for r, level in enumerate(census(4)):
        assert len(level) == expected_shape_counts[r]
        old_count = 0
        for key, triples in sorted(level.items()):
            degree = Counter(v for t in triples for v in t)
            old_count += all(any(degree[v] == 1 for v in t) for t in triples)
            blocks, connectors = expand(triples)
            edges = blocks + connectors
            assert_linear(edges, 2)
            assert connected(dual(edges))
            assert parameters(edges) == (6 * r + 3, 3 * r + 1, 2 * r + 1,
                                         87 * r + 17, 72 - 15 * r)
            assert_arithmetic(edges, realize_tree(edges))
            if r:
                counts = Counter(map(len, dual(edges)))
                tree_rows.add((3 * r + 1, counts[1], counts[2], counts[3],
                               6 * r + 3, r, 72 - 15 * r))
            audit, survivors = tcp_tol(blocks, connectors)
            assert audit[-2:] == (12 * r * r, 32 * r)
            assert audit[3] == sum(audit[-2:])
            if r == 1:
                assert audit == (19, 24, 372, 44, 12, 32)
                rank_one = edges, survivors
            print("TREE", r, triples, "MT/free/pair triples/obstructions/F7/survivors", audit)
        assert old_count == [1, 1, 1, 2, 2][r]
        if r == 4:
            assert witness_key in level
    blocks, connectors = expand(witness_triples)
    assert connectors == ((0, 3, 6), (1, 9, 12), (4, 15, 18), (7, 21, 24))
    witness = blocks + connectors
    cover = {0, 3, 7, 9, 12, 15, 18, 21, 24}
    assert len(cover) == 9 and all(cover.intersection(e) for e in witness)
    assert parameters(witness) == (27, 13, 9, 365, 12)
    print("WITNESS", parameters(witness), "label-order coordinates", realize_tree(witness))

    # The witness is the entire residual, with a maximal center set and k=0.
    # The seeded CLAW9 with one center is not itself a tree.
    center_pairs = ((0, 4), (1, 7), (2, 8))
    _, claw_survivors = rank_one
    assert center_pairs in claw_survivors
    center_edges = tuple((*p, 27) for p in center_pairs)
    seed_values = (237, 235, 239, 129, 258, 0, 183, 191, 199)
    seed = dict(enumerate(seed_values)) | {27: 279}
    host = witness + center_edges
    values = realize_extensions((*blocks[3:], *connectors[1:]), seed)
    assert_arithmetic(host, values)
    degrees = Counter(v for e in host for v in e)
    assert {v for v, d in degrees.items() if d == 3} == {0, 1, 4, 7, 27}
    assert all(any(v in e for e in center_edges) for v in (0, 1, 4, 7))
    assert len(degrees) == 28 and connected(dual(host))
    assert_linear(host, 3)
    residual = tuple(e for e in host if 27 not in e)
    assert residual == witness and len(set().union(*map(set, residual))) == 27
    assert all((cover | {27}).intersection(e) for e in host)
    assert not any(all(bits(choice) & bits(e) for e in (connectors[0], *center_pairs))
                   for choice in product(*blocks[:3]))
    print("CONNECTED HOST", "n,m,t,tau,k,W", (28, 16, 1, 10, 0, 312),
          "label-order coordinates", values)

    rows = list(hs_degrees())
    assert [(m, a, b, c, nu) for m, a, b, c, _, nu, _ in rows] == [
        (4, 3, 0, 1, 1), (5, 0, 1, 4, 2), (7, 4, 1, 2, 2),
        (8, 1, 2, 5, 3), (8, 2, 0, 6, 3), (10, 5, 2, 3, 3),
        (10, 6, 0, 4, 3), (13, 6, 3, 4, 4), (13, 7, 1, 5, 4)]
    assert tree_rows == {row for row in rows if row[4] == 2 * row[0] + 1}
    core = ((0, 1, 2), (2, 3, 4), (1, 4, 5), (3, 5, 6), (0, 6, 7))
    extension = ((7, 8, 9), (8, 10, 11), (9, 12, 13))
    core_values = (74, 73, 75, 150, 0, 146, 154, 234)
    representatives = {
        (5, 0, 1, 4): (core, core_values, (8, 5, 3, 69, 21)),
        (8, 2, 0, 6): (core + extension,
                       realize_extensions(extension, enumerate(core_values)), (14, 8, 5, 156, 6)),
    }
    expected_histograms = {(5, 0, 1, 4): {2: 6}, (8, 1, 2, 5): {4: 3360},
                           (8, 2, 0, 6): {3: 180, 4: 1620}}
    total = sum(expected_shape_counts)
    for row, reps, hist in fdc_non_trees(rows):
        assert hist == expected_histograms[row]
        total += len(reps)
        if row not in representatives:
            assert not reps
            continue
        edges, values, sig = representatives[row]
        assert_linear(edges, 2)
        assert parameters(edges) == sig
        assert_arithmetic(edges, values)
        adj = dual(edges)
        order = sorted(range(len(edges)), key=lambda i: len(adj[i]))
        index = {v: i for i, v in enumerate(order)}
        dual_edges = [(index[u], index[v]) for u in order for v in adj[u] if u < v]
        assert reps == {degree_key(dual_edges, *row[1:])}
        print("FDC NON-TREE COORDINATES", sig, values)
    assert total == 10
    print("FDC TOTAL", total)

    # Refute the interpretation of TOL2 using only a single global m<=n-2.
    edges, survivors = rank_one
    found = Counter()
    example = None
    for first, second in combinations(survivors, 2):
        combined = edges + tuple((*p, 9) for p in first) + tuple((*p, 10) for p in second)
        if len(set(first) & set(second)) or max(Counter(v for e in combined for v in e).values()) > 3:
            continue
        assert_linear(combined, 3)
        padded = combined + ((11, 12, 13),)
        assert len(padded) == 11 <= 14 - 2
        f7 = has_f7(padded)
        found[f7] += 1
        if not f7 and example is None:
            example = first, second
    assert found == {False: 232, True: 48}
    print("TOL2 GLOBAL-ONLY COUNTEREXAMPLE", *example, "packings by F7 presence", sorted(found.items()))
    print("RS-0001 PASS")


if __name__ == "__main__":
    main()
```

## 5. Exact census

Core table: triples are on the **block indices**, not the original vertices. MT = number of minimum transversals. FP = free pairs. PT = unordered triples of disjoint free pairs (unlabeled centers). Ob / F7 / Surv are raw obstructions, exact \(F_7\) kills, and survivors.

| \(r\) | Block connectors | MT | FP | PT | Ob | F7 | Surv |
|---:|---|---:|---:|---:|---:|---:|---:|
| 0 | – | 3 | 0 | 0 | 0 | 0 | 0 |
| 1 | 012 | 19 | 24 | 372 | 44 | 12 | 32 |
| 2 | 012,034 | 115 | 84 | 38,492 | 112 | 48 | 64 |
| 3 | 012,034,056 | 675 | 180 | 512,880 | 204 | 108 | 96 |
| 3 | 012,034,156 | 691 | 180 | 512,884 | 204 | 108 | 96 |
| 4 | 012,034,056,178 | 4,035 | 312 | 3,119,360 | 320 | 192 | 128 |
| 4 | 012,034,156,378 | 4,147 | 312 | 3,119,364 | 320 | 192 | 128 |
| 4 | 012,034,156,278 | 4,115 | 312 | 3,119,364 | 320 | 192 | 128 |

TCP: no failures for 1 or 2 prescribed blocks; exactly \(8r\) failures out of \(27\binom{2r+1}{3}\) for 3. The last row is the missing witness. Repeated degrees, parameter tuples, and even some failure counts do not imply isomorphism.

| Candidate \((m,n_1,n_2,n_3,\nu)\), excluding singleton | \(n\) | \(L\) if candidate holds | Classes | Connected labeled graph census (non-trees only) |
|---|---:|---:|---:|---|
| \((4,3,0,1,1)\) | 9 | 57 | 1 | – |
| \((5,0,1,4,2)\) | 8 | 21 | 1 | 6 with \(\nu=2\) |
| \((7,4,1,2,2)\) | 15 | 42 | 1 | – |
| \((8,1,2,5,3)\) | 14 | 6 | 0 | 3,360 with \(\nu=4\); \(L=-594\) |
| \((8,2,0,6,3)\) | 14 | 6 | 1 | 180 with \(\nu=3\); 1,620 with \(\nu=4\) |
| \((10,5,2,3,3)\) | 21 | 27 | 1 | – |
| \((10,6,0,4,3)\) | 21 | 27 | 1 | – |
| \((13,6,3,4,4)\) | 27 | 12 | 2 | – |
| \((13,7,1,5,4)\) | 27 | 12 | 1 | – |

There are eight realized non-singleton degree rows, seven numerical signatures including singleton, eight trees including singleton, and exactly ten isomorphism classes in total.

## 6. Failed arguments and retained witnesses

- **Ordinary trees do not exhaust saturation.** Their private-leaf hypothesis disallows the central connector of the explicit 27-point witness. At rank four the old eligible census had two shapes, not three. The new third shape is not the previously excluded \(K_{1,4}\) expansion.
- **Degree rows do not prove classification.** The rank-four path and missing shape share both degree row and \(\tau\). Appending templates or conflating degree rows with isomorphism types is insufficient; partial BFS through \(m=12\) would also omit the rank-four witness.
- **TOL2 is not a global-count argument on disconnected hosts.** With points \(0,\ldots,8\), take blocks \(012,345,678\) and connector \(036\). Attach centers 9 and 10 using respectively \(((0,4),(1,7),(2,8))\) and \(((1,3),(4,7),(5,8))\), and add the disjoint triple \(\{11,12,13\}\). This is linear, subcubic and exact-\(F_7\)-free, with \(m=11\le14-2\) but two obstructed centers in one claw. The verifier finds 280 linear subcubic pairings of distinct local survivors on the labeled claw, 232 globally \(F_7\)-free and 48 containing \(F_7\). The bad 11-point component itself violates local MidInj, so the example does not refute TOL2 in arithmetic hosts.
- **Block capacity is not a simultaneous compatibility proof.** In the claw \(036\), choosing \(1,4,7\) uses three distinct blocks and each two of those choices extend, but the three together miss the connector. A conflict-graph construction cannot infer simultaneous extendibility just because choices are pairwise consistent inside blocks; it must enforce Hall's condition or establish additional structure that makes this automatic.

## 7. Downstream and unresolved

- Phase XXV Ass6/7 and Phase XXVI Appendix C/Ass1: the seven numerical signatures are retained, but the census proof is superseded. The \(m=8\) excluded row is now checked against all 3,360 connected realizations of the ordered degree list.
- Phase XXVI TCP1/TCP2 and TOL1/TOL2: proved on the complete tree class with the hypotheses above, including the missing rank-four shape. The original CLAW9 tuple `19/24/372/44/12/32` is independently reproduced. The tree contribution to GOL1 is valid; GOL1 for general mixed residuals is not re-established. No ECP1 or CORE8 center-packing assertion is used or certified, and the separate blocking audit remains independent.
- Phase XXVI all-positive \(W_K\ge17p_K/2\) is unaffected (the missing type has the same rank-based parameters); the \(t\le8,\ k\ge1\) consequence remains conditional on that setting. For an independent degree-three center set \(T\), deletion gives \(\sum p_K=p+2t\), and \(k=t-(\tau(H)-\tau(H-T))\) gives \(\sum W_K=53t-D-300k\) for \(D=-W(H)\). Thus \(\sum L_K=53p+2D+600k\), for all residuals including isolates. In the all-positive class, let \(a,e\) be the CORE8 and EXT14 counts, \(s\) the number of tree components including singletons, and \(R\) their sum of ranks. Then \(\sum p_K=2s+3R+3a+6e\) and \(\sum L_K=72s-15R+21a+6e\), giving \(\sum L_K-53p=72t-17p-87a-123R-210e\). Hence the additive credit reformulation is unchanged, with the corrected census. Mixed simultaneous recovery, the proposed 291-coefficient conflict count, and any minimal-counterexample closure remain open. No source-reported mixed claim is promoted by the new census.
- General TREE/TCP/TOL proofs are pending independent mathematical review; finite output is independently reproducible from this report and separate from the proofs. No Lean certificate is claimed. No evidence is supplied that the \(k=0\) embedding meets the extra requirements of a minimum counterexample (it is not one).

## 8. Numerical ledger

| Quantity | Status |
|---|---|
| \(9/17\) | Baseline previously obtained in project reports; published derivation in [Ma–Tang, Theorem 1.6 and §5](https://arxiv.org/abs/2602.23282), not re-audited here. |
| \(9001/17000\) | Publicly reported; this seat did not reproduce or invalidate it. |
| \(15/28,\ 17/32,\ 252/475\) | Source-reported conditional figures only; not verified or restated as universal here. Dependencies for CORE8 are outside this seat. |
| Weighted \(300\tau\le88n+53m\), new universal gain | Open; none asserted. Witness host has \(W=312>0\). |
| \(5/9\) | Target, not proved here. |

## 9. Manifest and handoff

- Standalone checker: `/agent/repos/erdos-757-research/scripts/verify_rs0001_incidence_trees.py`.
- Superseding report (prior reports preserved): `/agent/repos/erdos-757-research/PHASE_XXVII_COMPLETE_REPORT.md`.
- Seat handoff for integration and review: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/RS-0001-PROOF-SEAT-HANDOFF.md`.
- Next: independent ChatGPT mathematical and Codex computational reviews on the exact submitted commit. In particular, check the tree dual equivalence, the Hall reduction, the local-vs-global TOL2 premise and the completeness of the non-tree census. Revisit mixed obstruction and recovery only after their separate dependencies are audited.
