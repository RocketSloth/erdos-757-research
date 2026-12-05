"""Pinned labeled rank-three path geometry; no submitted mathematical imports."""
from collections import defaultdict
from hashlib import sha256
from itertools import permutations,product
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
INPUT='audits/phase28-rs0004/core-tree-rank3-path.jsonl'
PIN='8566de14b6a1ba708951fb72fc8e18acff93a1340415e1a18fc3e1bdd0b2596e'
CORE=((0,1,2),(2,3,4),(1,4,5),(3,5,6),(0,6,7))
TREE=tuple(tuple(range(3*i,3*i+3)) for i in range(7))+((0,3,6),(1,9,12),(4,15,18))
def local_host(pairs):return TREE+tuple((*p,21) for p in pairs)
def full_host(pairs):return CORE+tuple(tuple(v+8 for v in e) for e in local_host(pairs))
def key(pairs):return tuple(sorted(tuple(sorted(p)) for p in pairs))

def inventory():
    data=(ROOT/INPUT).read_bytes().replace(b'\r\n',b'\n')
    assert sha256(data).hexdigest()==PIN
    table=json.loads(data.splitlines()[0])
    assert table['rank']==3 and table['representative']=='path' and table['arithmetic_tested']==0
    assert tuple(map(tuple,table['block_connectors']))==((0,1,2),(0,3,4),(1,5,6))
    assert tuple(map(tuple,table['residual_edges']))==full_host(())
    rows={i:tuple(tuple(v-8 for v in p) for p in r['pairs']) for i,r in enumerate(table['rows'])
          if r['degree_capacity'] and not r['full_f7_centers'] and r['hereditary_failure'] is None}
    assert len(table['rows'])==219 and len(rows)==96
    assert all(all(0<=v<21 for pair in ps for v in pair) for ps in rows.values())
    return rows

def automorphisms():
    incidence={v:tuple(i for i,e in enumerate(TREE) if v in e) for v in range(21)}
    blocks=defaultdict(list)
    for v,sig in incidence.items():blocks[sig].append(v)
    adj={(i,j) for i in range(10) for j in range(10) if i!=j and set(TREE[i])&set(TREE[j])}
    degrees=[sum(a==i for a,b in adj) for i in range(10)]
    classes=[[i for i in range(10) if degrees[i]==d] for d in sorted(set(degrees))]
    result=[]
    for choices in product(*(permutations(group) for group in classes)):
        emap={a:b for group,choice in zip(classes,choices) for a,b in zip(group,choice)}
        if {(emap[a],emap[b]) for a,b in adj}!=adj:continue
        buckets=[(vs,tuple(permutations(blocks[tuple(sorted(emap[i] for i in sig))]))) for sig,vs in blocks.items()]
        for choices in product(*(opts for vs,opts in buckets)):
            mapper={a:b for (vs,_),target in zip(buckets,choices) for a,b in zip(vs,target)}
            assert {frozenset(mapper[v] for v in e) for e in TREE}==set(map(frozenset,TREE))
            result.append(tuple(mapper[v] for v in range(21))+(21,))
    assert len(set(result))==len(result)==256
    return result

def orbits(rows):
    autos=automorphisms()
    lookup={key(ps):i for i,ps in rows.items()}
    assert len(lookup)==96
    left=set(rows)
    result=[]
    while left:
        representative=min(left)
        members={lookup[key(tuple(tuple(p[v] for v in pair) for pair in rows[representative]))] for p in autos}
        assert members<=left
        maps=[]
        for i in sorted(members):
            candidates=[p for p in autos if key(tuple(tuple(p[v] for v in pair) for pair in rows[i]))==key(rows[representative])]
            perm=min(candidates)
            assert {frozenset(perm[v] for v in e) for e in local_host(rows[i])}==set(map(frozenset,local_host(rows[representative])))
            maps.append({'raw_row':i,'local_map_to_rep':perm})
        result.append({'representative':representative,'members':maps})
        left-=members
    assert len(result)==14
    return result
