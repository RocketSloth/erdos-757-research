"""Pinned labeled rank-four connector-path geometry; no submitted mathematical imports."""
from collections import defaultdict
from hashlib import sha256
from itertools import permutations,product
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
INPUT='audits/phase28-rs0004/core-tree-rank4-connector-path.jsonl'
PIN='7500a36b66ecb6749d2860f81b65c4d8431860d1d1f87d8ccbba2c4731cb36a3'
CORE=((0,1,2),(2,3,4),(1,4,5),(3,5,6),(0,6,7))
TREE=tuple(tuple(range(3*i,3*i+3)) for i in range(9))+((0,3,6),(1,9,12),(4,15,18),(10,21,24))
def local_host(pairs):return TREE+tuple((*p,27) for p in pairs)
def full_host(pairs):return CORE+tuple(tuple(v+8 for v in e) for e in local_host(pairs))
def key(pairs):return tuple(sorted(tuple(sorted(p)) for p in pairs))

def inventory():
    data=(ROOT/INPUT).read_bytes().replace(b'\r\n',b'\n')
    assert sha256(data).hexdigest()==PIN
    table=json.loads(data.splitlines()[0])
    assert table['rank']==4 and table['representative']=='connector-path' and table['arithmetic_tested']==0
    assert tuple(map(tuple,table['block_connectors']))==((0,1,2),(0,3,4),(1,5,6),(3,7,8))
    assert tuple(map(tuple,table['residual_edges']))==full_host(())
    rows={i:tuple(tuple(v-8 for v in p) for p in r['pairs']) for i,r in enumerate(table['rows'])
          if r['degree_capacity'] and not r['full_f7_centers'] and r['hereditary_failure'] is None}
    assert len(table['rows'])==335 and len(rows)==128
    assert all(all(0<=v<27 for pair in ps for v in pair) for ps in rows.values())
    return rows

def automorphisms():
    incidence={v:tuple(i for i,e in enumerate(TREE) if v in e) for v in range(27)}
    blocks=defaultdict(list)
    for v,sig in incidence.items():blocks[sig].append(v)
    adj={(i,j) for i in range(13) for j in range(13) if i!=j and set(TREE[i])&set(TREE[j])}
    degrees=[sum(a==i for a,b in adj) for i in range(13)]
    classes=[[i for i in range(13) if degrees[i]==d] for d in sorted(set(degrees))]
    result=[]
    for choices in product(*(permutations(group) for group in classes)):
        emap={a:b for group,choice in zip(classes,choices) for a,b in zip(group,choice)}
        if {(emap[a],emap[b]) for a,b in adj}!=adj:continue
        buckets=[(vs,tuple(permutations(blocks[tuple(sorted(emap[i] for i in sig))]))) for sig,vs in blocks.items()]
        for choices in product(*(opts for vs,opts in buckets)):
            mapper={a:b for (vs,_),target in zip(buckets,choices) for a,b in zip(vs,target)}
            assert {frozenset(mapper[v] for v in e) for e in TREE}==set(map(frozenset,TREE))
            result.append(tuple(mapper[v] for v in range(27))+(27,))
    assert len(set(result))==len(result)==512
    return result

def orbits(rows):
    autos=automorphisms()
    lookup={key(ps):i for i,ps in rows.items()}
    assert len(lookup)==128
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
    assert sum(len(orbit['members']) for orbit in result)==128
    return result
