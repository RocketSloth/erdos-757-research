"""Independent RS-0001 audit; stdlib only, no imports of submission code.

Enumerate all subsets of block triples, rather than recursively adding leaves.
Canonicalize by all connector permutations, rather than rooted-tree codes.
Compute transversal sizes by exact hitting-set recursion, rather than dual matching.
"""
from collections import Counter
from functools import cache
from itertools import combinations, permutations
import hashlib
import json
import sys

if not __debug__:
    raise SystemExit("Assertions must be enabled")


def incidence_key(b, triples):
    block_neighbors = [tuple(j for j, t in enumerate(triples) if v in t) for v in range(b)]
    return min(tuple(sorted(sum(1 << p[j] for j in ns) for ns in block_neighbors))
               for p in permutations(range(len(triples))))


def direct_census(r):
    b = 2 * r + 1
    if r == 0:
        return {(): 1}
    found = Counter()
    for triples in combinations(combinations(range(b), 3), r):
        counts = [0] * b
        parent = list(range(b))

        def root(v):
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            return v

        good = True
        for triple in triples:
            for v in triple:
                counts[v] += 1
                if counts[v] > 3:
                    good = False
                    break
            if not good:
                break
            roots = [root(v) for v in triple]
            if len(set(roots)) != 3:
                good = False
                break
            parent[roots[1]] = roots[0]
            parent[roots[2]] = roots[0]
        if good and all(counts):
            # r merges each join 3 components, hence all b points now connected.
            assert len({root(v) for v in range(b)}) == 1
            found[incidence_key(b, triples)] += 1
    return found


def exact_tau(edges):
    masks = tuple(sorted(sum(1 << v for v in edge) for edge in edges))

    @cache
    def solve(remaining):
        if not remaining:
            return 0
        edge = min(remaining, key=int.bit_count)
        return 1 + min(solve(tuple(e for e in remaining if not (e & (1 << v))))
                       for v in range(edge.bit_length()) if edge & (1 << v))

    return solve(masks), solve.cache_info().currsize


def arithmetic_check(edges, coordinates):
    n = len(coordinates)
    aps = set()
    for triple in combinations(range(n), 3):
        a, b, c = sorted(coordinates[v] for v in triple)
        if a + c == 2 * b:
            aps.add(triple)
    assert aps == {tuple(sorted(e)) for e in edges}
    assert len(set(coordinates)) == n
    sums = [coordinates[a] + coordinates[b] for a, b in combinations(range(n), 2)]
    assert len(sums) == len(set(sums))
    checked = 0
    for quad in combinations(range(n), 4):
        assert len({abs(coordinates[a] - coordinates[b]) for a, b in combinations(quad, 2)}) >= 5
        checked += 1
    return {"AP_edges": len(aps), "four_subsets_checked": checked}


def main():
    classes = []
    for rank in range(5):
        census = direct_census(rank)
        classes.append(len(census))
        print(json.dumps({"rank": rank, "classes": len(census),
                          "labeled_count": sum(census.values()),
                          "class_multiplicities": sorted(census.values())}, sort_keys=True), flush=True)
    assert classes == [1, 1, 1, 2, 3]
    blocks = tuple((3 * i, 3 * i + 1, 3 * i + 2) for i in range(9))
    connectors = ((0, 3, 6), (1, 9, 12), (4, 15, 18), (7, 21, 24))
    witness = blocks + connectors
    host = witness + ((0, 4, 27), (1, 7, 27), (2, 8, 27))
    residual_coords = (0, 10, 20, 210, 4210, 8210, 420, 82110, 163800, 1638010, 32760110,
                       63882210, 3276010, 638822110, 1274368210, 12743682110, 254873600110,
                       497003518110, 25487360010, 4970035181110, 9914583002210, 99145830022110,
                       1982916599621110, 3866687369220110, 198291659962110, 38666873692201110,
                       77135455724440110)
    host_coords = (237, 235, 239, 129, 258, 0, 183, 191, 199, 2800, 53660, 104520, 5365,
                   1045210, 2085055, 20850560, 417008630, 813166700, 41700862, 8131667010,
                   16221633158, 162216331590, 3244326629900, 6326436928210, 324432662989,
                   63264369282110, 126204305901231, 279)
    for name, edges, coords, expected_tau in (("witness", witness, residual_coords, 9),
                                             ("host", host, host_coords, 10)):
        tau, states = exact_tau(edges)
        assert tau == expected_tau
        n, m = len(coords), len(edges)
        w = 88*n + 53*m - 300*tau
        loss = 600*tau - 123*n - 159*m
        print(json.dumps({"name": name, "n": n, "m": m, "tau": tau, "W": w, "L": loss,
                          "hitting_set_states": states, **arithmetic_check(edges, coords)}, sort_keys=True))
    degrees = Counter(v for edge in host for v in edge)
    degree_three = sorted(v for v, d in degrees.items() if d == 3)
    assert degree_three == [0, 1, 4, 7, 27]
    assert max(degrees.values()) == 3
    assert all(any(v in e and 27 in e for e in host) for v in degree_three if v != 27)
    residual = tuple(e for e in host if 27 not in e)
    assert residual == witness
    k = 1 - (exact_tau(host)[0] - exact_tau(residual)[0])
    assert k == 0
    print(json.dumps({"maximal_selected_centers": [27], "degree_three_vertices": degree_three,
                      "whole_residual_vertices": len(set().union(*map(set, residual))),
                      "t": 1, "k": k}, sort_keys=True))
    # Independent integer scan of the externally supplied five matching inequalities.
    # This verifies their algebraic use, not the underlying external theorem.
    rows = []
    for m in range(2, 16):
        for a in range(m+1):
            for b in range(m+1-a):
                c = m-a-b
                degree_sum = a+2*b+3*c
                if degree_sum % 2:
                    continue
                ell = degree_sum//2
                if ell < m-1 or ell > m*(m-1)//2:
                    continue
                n = 3*m-ell
                for nu in range(m//2+1):
                    constraints = ((2, a+b-1), (3, b+2*a-3), (4,c+2*b+a-2),
                                   (16,7*c+6*b+3*a-2), (9,4*c+3*b+2*a-1))
                    if any(den*nu < num for den,num in constraints):
                        continue
                    loss=600*(m-nu)-123*n-159*m
                    if loss>0:
                        rows.append((m,a,b,c,n,nu,loss))
    assert len(rows)==9
    assert 77-5*16 == -3
    print(json.dumps({"HS_necessary_rows":rows, "cutoff_at_m16":-3}, sort_keys=True))
    print("INDEPENDENT INCIDENCE AUDIT PASS")


if __name__ == "__main__":
    main()
