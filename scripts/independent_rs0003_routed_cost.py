"""Independent routed endpoint-cost audit; imports no submission algorithms."""
import argparse
import ast
from itertools import combinations, product
import hashlib
import json
from pathlib import Path

PIN = "22911bd0024898e9ffb8ca0a2b711d93752c4fbb76bbb87c8115fd772bba18e8"


def components(vertices, edges):
    remaining = set(vertices)
    result = []
    while remaining:
        part = {min(remaining)}
        while True:
            expanded = part | set().union(*(set(e) for e in edges if part & set(e)))
            if expanded == part:
                break
            part = expanded
        remaining -= part
        result.append(part)
    return result


def audit(edges, vertices, centers, coords):
    residual = [set(e) for e in edges if not set(e) & set(centers)]
    parts = components(vertices-set(centers),residual)
    covers = []
    for part in parts:
        local = [e for e in residual if e <= part]
        covers.append([frozenset(s) for size in range(len(part)+1)
                       for s in combinations(sorted(part),size)
                       if all(set(s)&e for e in local)])
    tau_r = sum(min(map(len,cs)) for cs in covers)
    costs = []
    for size in range(len(centers)+1):
        for omitted in combinations(centers,size):
            pairs = [tuple(v for v in e if v != c) for c in omitted
                     for e in edges if c in e]
            best = len(vertices)
            for endpoints in product(*pairs):
                forced = set(endpoints)
                cost = sum(min(len(c) for c in cs if forced & part <= c)
                           for part,cs in zip(parts,covers,strict=True))
                best = min(best,cost)
            costs.append((omitted,best-tau_r))
    k = max(len(u)-extra for u,extra in costs)
    tau_h = tau_r+len(centers)-k
    max_at_minimum = max(len(u) for u,extra in costs if extra==0)
    actual = {tuple(sorted(e)) for e in edges}
    assert len({coords[v] for v in vertices})==len(vertices)
    assert {t for t in combinations(sorted(vertices),3)
            if (lambda s:s[0]+s[2]==2*s[1])(sorted(coords[v] for v in t))} == actual
    pair_sums=[coords[a]+coords[b] for a,b in combinations(sorted(vertices),2)]
    assert len(set(pair_sums))==len(pair_sums)
    assert all(len({abs(coords[a]-coords[b]) for a,b in combinations(s,2)})>=5
               for s in combinations(sorted(vertices),4))
    return {"n":len(vertices),"m":len(edges),"tau_R":tau_r,"tau_H":tau_h,
            "k":k,"best_minimum_cover_saving":max_at_minimum,
            "excess_by_omitted_set":costs}


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source",type=Path,required=True)
    args=parser.parse_args()
    raw=args.source.read_bytes().replace(b"\r\n",b"\n")
    assert hashlib.sha256(raw).hexdigest()==PIN
    # Extract only the literal integer coordinate certificate, never execute source.
    tree=ast.parse(raw)
    coords=next(ast.literal_eval(n.value) for n in tree.body
                if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=="X" for t in n.targets))
    core=((0,1,2),(2,3,4),(1,4,5),(3,5,6),(0,6,7))
    edges=((0,1,2),(3,4,5),(0,3,6),(1,4,7),(2,5,8))
    edges+=tuple(tuple(v+9 for v in e) for e in core)+((17,18,19),(20,21,22))
    edges+=tuple((a,b,23+i) for i,(a,b) in enumerate(((6,16),(7,16),(7,17),(8,17),(8,20),(6,20))))
    positive=edges
    x=coords
    for v in range(23,29):
        i=len(x);u=10*(max(map(abs,x))+1)
        x+= (u,2*u-x[v]);positive+=((v,i,i+1),)
    a=audit(positive,set(range(len(x))),(6,7,8),x)
    assert (a["n"],a["m"],a["tau_R"],a["tau_H"],a["k"],a["best_minimum_cover_saving"])==(41,24,13,14,2,2)
    assert dict(a["excess_by_omitted_set"])[(6,7,8)]==1
    assert all(extra==0 for u,extra in a["excess_by_omitted_set"] if len(u)==2)
    u=10*(max(map(abs,coords))+1)
    x=coords+(u,2*u-coords[18])
    reduced=tuple(e for e in edges if 6 not in e)+((18,29,30),)
    b=audit(reduced,set(range(31))-{6,23,28},(7,8),x)
    assert (b["n"],b["m"],b["tau_R"],b["tau_H"],b["k"],b["best_minimum_cover_saving"])==(28,16,7,8,1,0)
    assert all(extra==1 for u,extra in b["excess_by_omitted_set"] if u)
    print(json.dumps({"positive":a,"nonpositive":b},sort_keys=True))
    print("INDEPENDENT ROUTED-COST AUDIT PASS")


if __name__=="__main__":
    main()
