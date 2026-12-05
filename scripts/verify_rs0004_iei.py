#!/usr/bin/env python3
"""Separate direct geometry, graph, complete cover and routing audit."""
from collections import Counter
from itertools import combinations,product
import json
from pathlib import Path
import runpy
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/verify_rs0004_iei.py'
INPUT='audits/phase28-rs0004-iei-triples/construction.jsonl'
INPUT_PIN='7702449c81b28024b2c0592f4025d87b0a8e938e02fda62a545da251f31af0f3'
CORE=((0,1,2),(2,3,4),(1,4,5),(3,5,6),(0,6,7))
EXT=CORE+((7,8,9),(8,10,11),(9,12,13))
R=EXT+tuple(tuple(v+14 for v in e) for e in EXT)
def read(p):return [json.loads(s) for s in (ROOT/p).read_bytes().splitlines()]
def bitset(vs):return sum(1<<v for v in set(vs))
def connected(n,edges):
    seen={0}
    while True:
        new=seen|set(v for e in edges if seen&set(e) for v in e)
        if new==seen:return len(seen)==n
        seen=new
def emit():
    # No producer or submitted solver import. The older separately implemented
    # exact cover/matching library is reused explicitly and pinned by the I/O.
    library=runpy.run_path(str(ROOT/'scripts/independent_rs0004_mixed_arithmetic.py'))
    direct,mixed=read('audits/phase28-rs0004/direct.jsonl')[0],read('audits/phase28-rs0004/mixed.jsonl')[1]
    choose=lambda t:[(i,tuple(map(tuple,r['pairs']))) for i,r in enumerate(t['rows'])
                     if r['degree_capacity'] and not r['full_f7_centers'] and r['hereditary_failure'] is None]
    I=choose(direct)
    E=[(i,p) for i,p in choose(mixed) if any(a<14<=b for a,b in p)]
    assert len(I)==48 and len(E)==4
    assert [i for i,_ in I]==[7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,28,29,30,31,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62]
    assert [i for i,_ in E]==[23,24,55,56]
    covers=[]
    tested=0
    for size in range(15):
        for cover in combinations(range(14),size):
            tested+=1
            if all(set(cover)&set(e) for e in EXT):covers.append(cover)
        if covers:break
    assert size==5 and len(covers)==73
    families=[tuple(map(frozenset,covers)),tuple(frozenset(v+14 for v in c) for c in covers)]
    costs=library['forced_costs'](14,EXT)
    assert costs[0]==5
    # Independently verify every named single-center demand as an obstruction.
    for _,ps in I:
        assert len({v for p in ps for v in p})==6
        assert all(not set(p)<=set(e) for p in ps for e in EXT)
        assert not any(all(set(p)&c for p in ps) for c in families[0])
    for _,ps in E:
        assert len({v for p in ps for v in p})==6
        assert all(not set(p)<=set(e) for p in ps for e in R)
        assert not any(all(set(p)&(a|b) for p in ps) for a,b in product(*families))
    data=read(INPUT)
    assert len(data)==9217 and data[-1]['kind']=='summary'
    counts=Counter()
    tau_counts=Counter()
    k_counts=Counter()
    profiles=Counter()
    total_fours=total_fives=trials=0
    for index,((li,lp),(ri,rp0),(ei,ep)) in enumerate(product(I,I,E)):
        row=data[index]
        rp=tuple(tuple(v+14 for v in p) for p in rp0)
        ps=(lp,rp,ep)
        assert row['kind']=='triple' and row['index']==index and row['raw_rows']==[li,ri,ei]
        assert tuple(tuple(map(tuple,s)) for s in row['pairs'])==ps
        host=R+tuple(tuple(sorted((*p,c))) for s,c in zip(ps,(28,29,30),strict=True) for p in s)
        masks=tuple(map(bitset,host))
        linear=all((a&b).bit_count()<=1 for a,b in combinations(masks,2))
        degrees=[sum(v in e for e in host) for v in range(31)]
        degree=max(degrees)<=3
        assert row['linear']==linear and row['degree_capacity']==degree
        counts['candidates']+=1
        counts['linear']+=linear
        counts['degree_capacity']+=degree
        if not(linear and degree):
            assert 'arithmetic' not in row
            continue
        counts['linear_capacity']+=1
        assert row['full_f7_centers']==[] and row['hereditary_failed_deleted_pair'] is None
        # Different F7 recognition: exhaust every five-edge subfamily.
        five_tests=0
        for five in combinations(host,5):
            signature=Counter(v for e in five for v in e)
            assert sorted(signature.values())!=[2]*6+[3]
            five_tests+=1
        assert five_tests==53130
        total_fives+=five_tests
        library['hereditary'](31,host)
        counts['f7_free_after_linear_capacity']+=1
        counts['hereditary_after_linear_capacity']+=1
        counts['graph_survivors']+=1
        assert connected(31,host)
        T={28,29,30}
        assert all(degrees[c]==3 for c in T)
        assert all(len(set(e)&T)<=1 for e in host)
        assert tuple(e for e in host if not set(e)&T)==R
        assert all(any(v in e and set(e)&T for e in host) for v in range(28) if degrees[v]==3)
        arithmetic=row['arithmetic']
        assert arithmetic['status']=='integer'
        assert 1<=arithmetic['tried']<=27 and sum(arithmetic['failures'].values())+1==arithmetic['tried']
        trials+=arithmetic['tried']
        x=arithmetic['x']
        mid=tuple(arithmetic['mid'])
        assert len(x)==len(set(x))==31 and all(type(v)is int for v in x)
        assert len(mid)==len(set(mid))==25 and all(m in e for e,m in zip(host,mid,strict=True))
        assert len({x[a]+x[b] for a,b in combinations(range(31),2)})==465
        actual=set()
        for triple in combinations(range(31),3):
            a,b,c=sorted(triple,key=x.__getitem__)
            if x[a]+x[c]==2*x[b]:actual.add((triple,b))
        assert actual==set(zip(host,mid,strict=True))
        fours=0
        for four in combinations(range(31),4):
            assert len({abs(x[a]-x[b]) for a,b in combinations(four,2)})>=5
            fours+=1
        assert fours==31465
        total_fours+=fours
        extra=[]
        best_routes=[]
        for mask in range(8):
            demands=[p for i,s in enumerate(ps) if mask>>i&1 for p in s]
            best=32
            best_route=None
            for route in product(*demands):
                left=bitset(v for v in route if v<14)
                right=bitset(v-14 for v in route if 14<=v<28)
                value=costs[left]+costs[right]-10
                if value<best:best,best_route=value,route
            extra.append(best)
            best_routes.append(best_route)
        assert all(extra[1<<i]>=1 for i in range(3))
        exact=library['tau'](host)
        assert exact==10+min(3-mask.bit_count()+extra[mask] for mask in range(8))
        k=13-exact
        r,a,e,y,z,b=0,0,2,0,1,3
        bound=r+(a-y)//2+2*e-z
        assert b==bound and y+2*z==e
        slack=88*31+53*25-300*exact
        tau_counts[exact]+=1
        k_counts[k]+=1
        profiles[tuple(extra)]+=1
        counts['integer']+=1
        print(json.dumps({'kind':'verified_triple','index':index,'raw_rows':row['raw_rows'],'n':31,'m':25,'connected':True,
                          'r':r,'a':a,'e':e,'y':y,'z':z,'b':b,'E15_bound':bound,'tau_residual':10,'tau_host':exact,
                          'k':k,'weighted_slack':slack,'extra_by_omitted_mask':extra,'best_routes':best_routes,
                          'four_subsets':fours,'five_edge_subsets':five_tests,'deleted_pairs_matched':465},sort_keys=True))
    assert dict(counts)==data[-1]['counts']
    print(json.dumps({'kind':'summary','counts':dict(counts),'tau_host_counts':dict(tau_counts),'k_counts':dict(k_counts),
                      'extra_profile_counts':[[list(p),n] for p,n in sorted(profiles.items())],
                      'all_four_subsets':total_fours,'all_five_edge_subsets':total_fives,'arithmetic_trials':trials,
                      'local_minimum_covers':len(covers),'local_cover_subsets_checked':tested,
                      'scope':'finite standalone labeled31-point hosts; no prescribed extension or universal recovery'},sort_keys=True))
if __name__=='__main__':
    runpy.run_path(str(ROOT/'scripts/rs0004_iei_io.py'))['run'](SELF,emit,{INPUT:INPUT_PIN},'independent')
