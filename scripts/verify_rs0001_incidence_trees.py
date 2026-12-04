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
