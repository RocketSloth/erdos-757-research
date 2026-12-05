#!/usr/bin/env python3
"""Complete labeled shared-EXT14 triple graph census and bounded arithmetic."""
from collections import Counter
from hashlib import sha256
from itertools import combinations,product
import json
from pathlib import Path
import runpy
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/construct_rs0004_iei.py'
DIRECT='audits/phase28-rs0004/direct.jsonl'
MIXED='audits/phase28-rs0004/mixed.jsonl'
PAIRS='audits/phase28-rs0004/ext14-pairs.jsonl'
SEEDS='audits/phase28-rs0004-mixed-arithmetic/arithmetic.jsonl'
KERNEL='scripts/audit_rs0002_core8.py'
CORE=((0,1,2),(2,3,4),(1,4,5),(3,5,6),(0,6,7))
EXT=CORE+((7,8,9),(8,10,11),(9,12,13))
R=EXT+tuple(tuple(v+14 for v in e) for e in EXT)

def read(path):return [json.loads(s) for s in (ROOT/path).read_bytes().splitlines()]
def pairs(row):return tuple(map(tuple,row['pairs']))
def admitted(row):return row['degree_capacity'] and row['full_f7_centers']==[] and row['hereditary_failure'] is None
def star(ps,c):return tuple((*p,c) for p in ps)
def f7(edges):
    edge_sets=set(map(frozenset,edges))
    result=[]
    for center in range(31):
        ps=[frozenset(e)-{center} for e in edges if center in e]
        for triple in combinations(ps,3):
            support=frozenset().union(*triple)
            if len(support)==6 and any(e<=support and all(len(e&p)==1 for p in triple)
                                      and support-e in edge_sets for e in edge_sets):
                result.append(center)
                break
    return result
def hall(edges):
    # Match all edge nodes after deleting each pair of vertices.
    for deleted in combinations(range(31),2):
        match={}
        def visit(i,seen):
            for v in edges[i]:
                if v in deleted or v in seen:continue
                seen.add(v)
                if v not in match or visit(match[v],seen):
                    match[v]=i
                    return True
            return False
        if not all(visit(i,set()) for i in range(len(edges))):return list(deleted)
    return None

def emit():
    direct,mixed=read(DIRECT)[0],read(MIXED)[1]
    assert direct['case']=='ext' and mixed['case']=='ext-ext'
    I=[(i,pairs(r)) for i,r in enumerate(direct['rows']) if admitted(r)]
    E=[(i,pairs(r)) for i,r in enumerate(mixed['rows']) if admitted(r) and all(r['component_endpoints'])]
    assert len(I)==48 and len(E)==4
    seed_rows=[r for r in read(SEEDS) if r['roles']=='IE']
    seeds={(tuple(map(tuple,r['first_pairs'])),tuple(map(tuple,r['second_pairs']))):r['arithmetic'] for r in seed_rows}
    assert len(seeds)==16 and all(s['status']=='integer' for s in seeds.values())
    kernel=runpy.run_path(str(ROOT/KERNEL))
    counts=Counter()
    for index,((li,lp),(ri,rp0),(ei,ep)) in enumerate(product(I,I,E)):
        rp=tuple(tuple(v+14 for v in p) for p in rp0)
        host=R+star(lp,28)+star(rp,29)+star(ep,30)
        linear=all(len(set(a)&set(b))<=1 for a,b in combinations(host,2))
        degree=max(Counter(v for e in host for v in e).values())<=3
        counts['candidates']+=1
        counts['linear']+=linear
        counts['degree_capacity']+=degree
        row={'kind':'triple','index':index,'raw_rows':[li,ri,ei],
             'pairs':[lp,rp,ep],'linear':linear,'degree_capacity':degree}
        if linear and degree:
            counts['linear_capacity']+=1
            centers=f7(host)
            deleted=hall(host)
            row.update(full_f7_centers=centers,hereditary_failed_deleted_pair=deleted)
            counts['f7_free_after_linear_capacity']+=not centers
            counts['hereditary_after_linear_capacity']+=deleted is None
            if not centers and deleted is None:
                counts['graph_survivors']+=1
                # Seed from a previously checked LEFT I/E host. Its center29
                # is the present cross center30; insert the right star before
                # its final three edges. This is a search heuristic only.
                seed=seeds[(lp,ep)]
                head=tuple(seed['mid'][:19])
                cross=tuple(30 if v==29 else v for v in seed['mid'][19:])
                failures=Counter()
                result=None
                for tail in product(*star(rp,29)):
                    mid=head+tail+cross
                    if len(set(mid))!=25:continue
                    attempt=kernel['realize'](31,host,[mid])
                    if 'witness' in attempt:
                        result={'status':'integer','tried':1+sum(failures.values()),
                                'failures':dict(failures),**attempt['witness']}
                        break
                    failures.update(attempt['none'])
                if result is None:result={'status':'undecided','tried':sum(failures.values()),
                                         'failures':dict(failures),'scope':'one fixed IE seed; at most27 right-star midpoint assignments'}
                row['arithmetic']=result
                counts[result['status']]+=1
        print(json.dumps(row,sort_keys=True))
    assert counts['candidates']==9216
    print(json.dumps({'kind':'summary','counts':dict(counts),'source_commit':'817c171f997f62960ea675a69a0991f313bfbebe',
                      'n':31,'m':25,'T':[28,29,30],'scope':'complete declared labeled graph pool; bounded arithmetic'},sort_keys=True))

if __name__=='__main__':
    runpy.run_path(str(ROOT/'scripts/rs0004_iei_io.py'))['run'](SELF,emit,{},'construction')
