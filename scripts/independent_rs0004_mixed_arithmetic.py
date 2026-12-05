#!/usr/bin/env python3
"""Direct certificate/cover checks; imports no submitted mathematical algorithms."""
from collections import Counter
from functools import cache
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT/'audits/phase28-rs0004/ext14-pairs.jsonl'
AUDIT = ROOT/'audits/phase28-rs0004-mixed-arithmetic'
CORE = ((0,1,2), (2,3,4), (1,4,5), (3,5,6), (0,6,7))
EXT = CORE + ((7,8,9), (8,10,11), (9,12,13))

def tau(edges):
    """Branch on an uncovered edge, memoizing the remaining edge set."""
    incident = {v: sum(1 << i for i, e in enumerate(edges) if v in e)
                for v in set().union(*map(set, edges))}
    @cache
    def solve(left):
        if not left:
            return 0
        i = max((i for i in range(len(edges)) if left >> i & 1),
                key=lambda i: sum((left & incident[v]).bit_count() for v in edges[i]))
        return 1 + min(solve(left & ~incident[v]) for v in edges[i])
    return solve((1 << len(edges))-1)

@cache
def forced_costs(n, edges):
    """All covers, including nonminimum ones; superset minima for every forced set."""
    masks = [sum(1 << v for v in e) for e in edges]
    costs = [c.bit_count() if all(c & e for e in masks) else n+1 for c in range(1 << n)]
    for v in range(n):
        for c in range(1 << n):
            if not c >> v & 1:
                costs[c] = min(costs[c], costs[c | (1 << v)])
    return tuple(costs)

def hereditary(n, edges):
    """Hall: delete every vertex pair, match all edge nodes to distinct vertices."""
    for deleted in combinations(range(n), 2):
        match = {}
        def augment(i, seen):
            for v in edges[i]:
                if v in deleted or v in seen:
                    continue
                seen.add(v)
                if v not in match or augment(match[v], seen):
                    match[v] = i
                    return True
            return False
        assert all(augment(i, set()) for i in range(len(edges))), deleted

def validate(row, table, parts):
    edges = tuple(map(tuple, table['residual_edges']))
    expected, offset = (), 0
    for size, local in parts:
        expected += tuple(tuple(v+offset for v in e) for e in local)
        offset += size
    assert edges == expected
    centers = tuple(table['centers'])
    assert centers == (offset, offset+1)
    pairs = tuple(tuple(map(tuple, row[key])) for key in ('first_pairs', 'second_pairs'))
    host = edges + tuple(tuple(sorted((*p, c))) for ps, c in zip(pairs, centers) for p in ps)
    n = offset + 2
    result = row['arithmetic']
    assert result['status'] == 'integer'
    assert 1 <= result['tried'] <= row['budget'] == 512
    assert sum(result['failures'].values()) + 1 == result['tried']
    x, mids = result['x'], tuple(result['mid'])
    assert len(x) == len(set(x)) == n and all(type(v) is int for v in x)
    assert len(mids) == len(set(mids)) == len(host)
    assert len({x[a]+x[b] for a,b in combinations(range(n),2)}) == n*(n-1)//2
    actual = set()
    for triple in combinations(range(n),3):
        a,b,c = sorted(triple, key=x.__getitem__)
        if x[a]+x[c] == 2*x[b]:
            actual.add((triple,b))
    assert actual == set(zip(host,mids,strict=True))
    for four in combinations(range(n),4):
        assert len({abs(x[a]-x[b]) for a,b in combinations(four,2)}) >= 5
    assert max(Counter(v for e in host for v in e).values()) <= 3
    assert all(len(set(e)&set(f)) <= 1 for e,f in combinations(host,2))
    assert all(sum(c in e for c in centers) <= 1 for e in host)
    # For a linear 3-graph, five edges on seven vertices with degree sequence
    # (3,2,2,2,2,2,2) are precisely a centered F7 pattern.
    for five in combinations(host,5):
        ds = Counter(v for e in five for v in e)
        assert sorted(ds.values()) != [2]*6+[3]
    hereditary(n,host)
    costs = [forced_costs(size, local) for size,local in parts]
    base = sum(c[0] for c in costs)
    profiles = []
    for keep in range(4):
        selected = [p for i,ps in enumerate(pairs) if keep >> i & 1 for p in ps]
        best = n
        for route in product(*selected):
            forced, off = [], 0
            for size,_ in parts:
                forced.append(sum(1 << v for v in {v-off for v in route if off <= v < off+size}))
                off += size
            best = min(best, sum(c[f] for c,f in zip(costs,forced))-base)
        profiles.append(best)
    # keep=0 removes both centers; keep=1,2 removes one; keep=3 removes neither.
    predicted = base + min(2-keep.bit_count()+profiles[keep] for keep in range(4))
    exact = tau(host)
    assert predicted == exact
    assert profiles[1] >= 1 and profiles[2] >= 1  # each center individually obstructed
    return {'index':row['index'], 'roles':row['roles'], 'n':n, 'm':len(host),
            'tau_residual':base, 'tau_host':exact, 'k':base+2-exact,
            'forced_extra_by_kept_mask':profiles, 'orientations_tried':result['tried'],
            'all_4_subsets':n*(n-1)*(n-2)*(n-3)//24}

def main():
    if not __debug__:
        raise SystemExit('Assertions must be enabled')
    assert sha256(INPUT.read_bytes().replace(b'\r\n',b'\n')).hexdigest() == '7cf0c15313a54bdecd36196a3c21e2e0c8e161d21f2adce91286b246b07c8f68'
    log = (AUDIT/'arithmetic.jsonl').read_bytes().replace(b'\r\n',b'\n')
    assert sha256(log).hexdigest() == json.loads((AUDIT/'manifest.json').read_bytes())['stdout']['lf']
    rows = list(map(json.loads,log.splitlines()))
    tables = {t['roles']:t for t in map(json.loads,INPUT.read_text().splitlines()) if t['roles'] in ('IC','IE')}
    assert len(rows) == 32 and [(r['roles'],r['index']) for r in rows] == [(role,i) for role in ('IC','IE') for i in range(16)]
    summaries = []
    for role in ('IC','IE'):
        candidates = [r for r in tables[role]['rows'] if r['linear'] and r['degree_capacity']
                      and r.get('full_f7_centers') == [] and r.get('hereditary_failure') is None]
        assert len(candidates) == 16
        parts = ((14,EXT),(8,CORE)) if role == 'IC' else ((14,EXT),(14,EXT))
        for row,candidate in zip((r for r in rows if r['roles'] == role),candidates,strict=True):
            assert all(row[k] == candidate[k] for k in ('first_pairs','second_pairs'))
            summary = validate(row,tables[role],parts)
            summaries.append(summary)
            print(json.dumps(summary,sort_keys=True))
    print(json.dumps({'independent_certificates':32, 'all_4_subsets':sum(s['all_4_subsets'] for s in summaries),
                      'k_counts':dict(sorted(Counter(s['k'] for s in summaries).items()))},sort_keys=True))

if __name__ == '__main__':
    main()
