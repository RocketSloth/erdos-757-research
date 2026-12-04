"""Exact finite audit of the two findings in PR #1; no third-party dependencies."""
from itertools import combinations

CORE = [(0,1,2),(2,3,4),(1,4,5),(3,5,6),(0,6,7)]

def mask(xs):
    return sum(1 << x for x in xs)

def census(edges, n):
    es = list(map(mask, edges))
    covers = []
    for k in range(n+1):
        covers = [mask(c) for c in combinations(range(n), k)
                  if all(mask(c) & e for e in es)]
        if covers:
            break
    pairs = [mask(p) for p in combinations(range(n), 2)
             if not any(mask(p) & e == mask(p) for e in es)]
    triples = obs = f7 = cross = false_shortcut = 0
    for a,b,c in combinations(pairs,3):
        if a&b or a&c or b&c:
            continue
        triples += 1
        if any(t&a and t&b and t&c for t in covers):
            continue
        obs += 1
        support = a|b|c
        induced = [e for e in es if e&support == e]
        exact = any(not (e&f) and e|f == support
                    and all((p&e).bit_count()==1 for p in (a,b,c))
                    for e,f in combinations(induced,2))
        if exact:
            f7 += 1
        else:
            false_shortcut += len(induced)==1
            cross += bool(support&255 and support&~255)
    return len(pairs),len(covers),triples,obs,f7,obs-f7,false_shortcut,cross

def tree_witness():
    edges = [set(range(3*i,3*i+3)) for i in range(9)]
    edges += [{0,3,6},{1,9,12},{4,15,18},{7,21,24}]
    cover = {0,3,7,9,12,15,18,21,24}
    assert len(cover)==9 and all(e&cover for e in edges)
    assert all(not(e&f) for e,f in combinations(edges[:9],2))
    assert all(len(e&f)<=1 for e,f in combinations(edges,2))
    vertices = set.union(*edges)
    assert len(vertices)==27 and max(sum(v in e for e in edges) for v in vertices)==2
    adj = [{j for j,f in enumerate(edges) if j!=i and e&f}
           for i,e in enumerate(edges)]
    seen={0}
    while True:
        expanded=seen.union(*(adj[i] for i in seen))
        if expanded==seen: break
        seen=expanded
    assert len(seen)==13 and sum(map(len,adj))==24
    assert len(adj[9])==3 and all(len(adj[j])==2 for j in adj[9])
    w=88*27+53*13-300*9
    assert w==365 and 53*(27-13)-2*w==12
    print("RS-0001: abstract incidence witness verified; arithmetic realizability not tested.")

if __name__=="__main__":
    tree_witness()
    a=census(CORE+[tuple(v+8 for v in e) for e in CORE],16)
    b=census(CORE+[(8,9,10)],11)
    assert a==(90,169,51068,34,12,22,8,4), a
    assert b==(37,39,2119,15,6,9,4,0), b
    print("RS-0002:",a,b)
