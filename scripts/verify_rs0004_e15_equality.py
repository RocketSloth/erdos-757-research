#!/usr/bin/env python3
"""Direct43-point geometry, complete cover families and scoped E15 equality."""
from collections import Counter
from hashlib import sha256
from itertools import combinations,product
import json
from pathlib import Path
import runpy
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/verify_rs0004_e15_equality.py'
IO='scripts/rs0004_e15_io.py'
IO_PIN='a34a111b5ac3c4f5dfd5a5083c9a217222fc831754927248242733b066b2c960'
INPUT='audits/phase28-rs0004-e15-equality/construction.jsonl'
INPUT_PIN='f0572863aeb6c414143a563e44356a0868bbb604acc93cc031acdf99267aad5e'
LIB='scripts/independent_rs0004_mixed_arithmetic.py'
CORE=((0,1,2),(2,3,4),(1,4,5),(3,5,6),(0,6,7))
EXT=CORE+((7,8,9),(8,10,11),(9,12,13))
TREE=((0,3,6),(0,1,2),(3,4,5),(6,7,8))
def shift(edges,offset):return tuple(tuple(v+offset for v in e) for e in edges)
def components(vertices,edges):
    adjacency={v:set() for v in vertices}
    for edge in edges:
        for v in edge:adjacency[v].update(edge)
    left=set(vertices)
    result=[]
    while left:
        seen={min(left)}
        pending=list(seen)
        while pending:
            v=pending.pop()
            for w in adjacency[v]-seen:
                seen.add(w)
                pending.append(w)
        result.append(tuple(sorted(seen)))
        left-=seen
    return tuple(result)
def min_covers(vertices,edges):
    # Exhaust every smaller cardinality, then every minimum cover. This is
    # distinct from the reused forced-cost dynamic program and submitted code.
    tests=0
    masks=tuple(sum(1<<v for v in e) for e in edges)
    for size in range(len(vertices)+1):
        found=[]
        for cover in combinations(vertices,size):
            tests+=1
            bits=sum(1<<v for v in cover)
            if all(bits&m for m in masks):found.append(cover)
        if found:return size,found,tests
    raise AssertionError('No full cover')
def emit():
    library=runpy.run_path(str(ROOT/LIB))
    data=[json.loads(line) for line in (ROOT/INPUT).read_bytes().splitlines()]
    witness=data[0]
    assert len(data)==2 and witness['kind']=='integer_host'
    tree=TREE+((0,4,9),(1,7,9),(2,8,9))
    core_pair=CORE+shift(CORE,8)+((0,4,16),(7,15,16),(8,12,16))
    ext_pair=EXT+((0,4,14),(7,10,14),(8,12,14),(6,9,15),(10,12,15),(11,13,15))
    edges=tree+shift(core_pair,10)+shift(ext_pair,27)
    T=(9,26,41,42)
    n=43
    assert tuple(map(tuple,witness['edges']))==edges and tuple(witness['T'])==T
    assert witness['n']==n and witness['m']==len(edges)==34
    assert [(b['name'],b['n'],b['offset'],tuple(b['T'])) for b in witness['blocks']]==[
        ('tree',10,0,(9,)),('core_pair',17,10,(16,)),('ext_pair',16,27,(14,15))]
    x,mid=witness['x'],tuple(witness['mid'])
    assert all(type(v)is int for v in x) and len(x)==len(set(x))==43 and min(x)==1
    assert x==[v+witness['translation'] for v in witness['raw_x']]
    assert len(mid)==len(set(mid))==34
    assert len({x[a]+x[b] for a,b in combinations(range(n),2)})==903
    actual=set()
    for triple in combinations(range(n),3):
        a,b,c=sorted(triple,key=x.__getitem__)
        if x[a]+x[c]==2*x[b]:actual.add((triple,b))
    assert actual==set(zip(edges,mid,strict=True))
    fours=0
    for four in combinations(range(n),4):
        assert len({abs(x[a]-x[b]) for a,b in combinations(four,2)})>=5
        fours+=1
    assert fours==123410
    degree=Counter(v for e in edges for v in e)
    assert set(degree)==set(range(n)) and max(degree.values())==3 and all(degree[c]==3 for c in T)
    assert all(len(set(e)&set(f))<=1 for e,f in combinations(edges,2))
    assert all(len(set(e)&set(T))<=1 for e in edges)
    assert all(any(v in e and set(e)&set(T) for e in edges) for v in range(n) if degree[v]==3 and v not in T)
    fives=0
    for five in combinations(edges,5):
        assert sorted(Counter(v for e in five for v in e).values())!=[2]*6+[3]
        fives+=1
    assert fives==278256
    library['hereditary'](n,edges)
    residual=tuple(e for e in edges if not set(e)&set(T))
    rv=tuple(v for v in range(n) if v not in T)
    hc=components(tuple(range(n)),edges)
    rc=components(rv,residual)
    assert hc==(tuple(range(10)),tuple(range(10,27)),tuple(range(27,43)))
    assert rc==(tuple(range(9)),tuple(range(10,18)),tuple(range(18,26)),tuple(range(27,41)))
    expected=(TREE,shift(CORE,10),shift(CORE,18),shift(EXT,27))
    families=[]
    residual_stats=[]
    base=0
    for i,vertices in enumerate(rc):
        es=tuple(e for e in residual if set(e)<=set(vertices))
        assert set(map(frozenset,es))==set(map(frozenset,expected[i]))
        tau,family,tests=min_covers(vertices,es)
        families.append(family)
        base+=tau
        entry={'kind':'residual_minimum_covers','component':i,'vertices':vertices,'tau':tau,
               'covers':family,'subsets_tested_through_minimum_size':tests}
        residual_stats.append(entry)
        print(json.dumps(entry,sort_keys=True))
    direct=0
    full_cover=[]
    for i,vertices in enumerate(hc):
        es=tuple(e for e in edges if set(e)<=set(vertices))
        tau,family,tests=min_covers(vertices,es)
        direct+=tau
        full_cover.extend(family[0])
        print(json.dumps({'kind':'host_minimum_cover','component':i,'vertices':vertices,'tau':tau,
                          'minimum_cover_count':len(family),'first_cover':family[0],
                          'subsets_tested_through_minimum_size':tests},sort_keys=True))
    assert base==14 and direct==17 and len(full_cover)==17
    assert all(set(e)&set(full_cover) for e in edges)
    component_of={v:i for i,vertices in enumerate(rc) for v in vertices}
    pair_demands=[]
    b=0
    classes=Counter()
    for center in T:
        ps=tuple(tuple(v for v in e if v!=center) for e in edges if center in e)
        assert len(ps)==3 and len({v for p in ps for v in p})==6
        assert all(not set(p)<=set(e) for p in ps for e in residual)
        touched=tuple(sorted({component_of[v] for p in ps for v in p}))
        supports=[]
        choices=0
        for parts in product(*(families[i] for i in touched)):
            cover=set(v for part in parts for v in part)
            hit=sum((1<<j) for j,p in enumerate(ps) if cover&set(p))
            supports.append(hit)
            choices+=1
        assert 7 not in supports
        b+=1
        label='tree' if touched==(0,) else 'core_core' if touched==(1,2) else 'ext_internal' if touched==(3,) else 'unexpected'
        assert label!='unexpected'
        classes[label]+=1
        pair_demands.append(ps)
        print(json.dumps({'kind':'individual_obstruction','center':center,'pairs':ps,'residual_components':touched,
                          'minimum_cover_choices_checked':choices,'hit_mask_counts':dict(Counter(supports)),
                          'class':label},sort_keys=True))
    assert b==4 and classes=={'tree':1,'core_core':1,'ext_internal':2}
    # Complete all-cover forced-cost tables plus every endpoint route give a
    # second exact cover calculation for every omitted-center subset.
    costs=[]
    local_indices=[]
    for i,vertices in enumerate(rc):
        mapper={v:j for j,v in enumerate(vertices)}
        local=tuple(tuple(mapper[v] for v in e) for e in residual if set(e)<=set(vertices))
        cost=library['forced_costs'](len(vertices),local)
        assert cost[0]==residual_stats[i]['tau']
        costs.append(cost)
        local_indices.append(mapper)
    predicted=[]
    routes=0
    for mask in range(16):
        pairs=[p for i,ps in enumerate(pair_demands) if mask>>i&1 for p in ps]
        best=n+1
        best_route=None
        tested=0
        for route in product(*pairs):
            forced=[0]*4
            for v in route:
                component=component_of[v]
                forced[component]|=1<<local_indices[component][v]
            value=sum(cost[f] for cost,f in zip(costs,forced,strict=True))
            if value<best:best,best_route=value,route
            tested+=1
        assert tested==8**mask.bit_count()
        routes+=tested
        extra=best-base
        bound=base+len(T)-mask.bit_count()+extra
        predicted.append(bound)
        assert extra==((mask&1)!=0)+((mask&2)!=0)+((mask&12)!=0)
        print(json.dumps({'kind':'omitted_center_profile','mask':mask,'omitted_centers':[c for i,c in enumerate(T) if mask>>i&1],
                          'extra_residual_cost':extra,'cover_size_with_remaining_centers':bound,'endpoint_routes':tested,
                          'best_route':best_route},sort_keys=True))
    assert routes==6561 and min(predicted)==direct
    r,a,e,y,z=1,2,1,0,0
    bound=r+(a-y)//2+2*e-z
    k=len(T)-(direct-base)
    assert b==bound==r+a//2+2*e==4 and k==1
    slack=88*n+53*len(edges)-300*direct
    assert slack==486
    print(json.dumps({'kind':'summary','n':43,'m':34,'T':T,'H_components':3,'R_components':4,'r':r,'a':a,'e':e,'b':b,
                      'y':y,'z':z,'E15_bound':bound,'equality':True,'tau_residual':base,'tau_host':direct,'k':k,
                      'minimum_host_cover':sorted(full_cover),'four_subsets':fours,'five_edge_subsets':fives,
                      'hereditary_deleted_pairs':903,'endpoint_routes':routes,'weighted_slack':slack,
                      'scope':'single disconnected arithmetic witness; no general joint-recovery conclusion'},sort_keys=True))
if __name__=='__main__':
    assert sha256((ROOT/IO).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==IO_PIN
    runpy.run_path(str(ROOT/IO))['run'](SELF,emit,{INPUT:INPUT_PIN},'independent')
