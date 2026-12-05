#!/usr/bin/env python3
"""Construct the complete local preload atlas and a pinned full-host control."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod
from pathlib import Path
import json
import runpy

ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/construct_rs0003_hybrid.py'
TEMPLATES=(
 ((0,1,2),(0,3,4),(0,5,6)),
 ((0,1,2),(0,3,4),(1,5,6)),
 ((0,1,2),(2,3,4),(4,5,6)),
 ((0,1,2),(0,3,4),(0,5,6),(1,7,8)),
 ((0,1,2),(0,3,4),(1,5,6),(3,7,8)),
 ((0,1,2),(0,3,4),(1,5,6),(2,7,8)))

def say(**row):print(json.dumps(row,sort_keys=True))
def mask(vs):return sum(1<<v for v in set(vs))
def union(gs):
    x=0
    for g in gs:x|=g
    return x
def excess(a):return max(0,a.bit_count()-1)
def probes(s):
    return [[p]*s for p in (F(0),F(1,8),F(1,3),F(1,2),F(1))]+[
      [F(i+1,s+2) for i in range(s)],
      [F((2*i+1)%7,7) for i in range(s)],
      [F(1,2) if i%2==0 else F(1,3) for i in range(s)]]
def weighted(costs,ps):
    return sum(c*prod(ps[i] if b>>i&1 else 1-ps[i] for i in range(len(ps)))
               for b,c in enumerate(costs))

def singleton_atlas():
    accepted=subsets=0; rejects=[]; histogram=Counter()
    for d0 in product(range(3),repeat=3):
        a0=mask(i for i,d in enumerate(d0) if d)
        rejected=0
        for index,multiplicities in enumerate(product(range(3),repeat=7)):
            groups=tuple(g for g,k in zip(range(1,8),multiplicities) for _ in range(k))
            load=[d0[v]+sum(bool(g>>v&1) for g in groups) for v in range(3)]
            if max(load)>2:
                rejected+=1;continue
            accepted+=1;histogram[len(groups)]+=1
            c0=excess(a0); stripped=[g&~a0 for g in groups]
            individual=[excess(a0|g)-c0 for g in stripped]
            slack=[g.bit_count()-i for g,i in zip(stripped,individual)]
            pairs={(a,b):max(0,min(slack[a],slack[b])-(stripped[a]&stripped[b]).bit_count())
                   for a,b in combinations(range(len(groups)),2)}
            costs=[];bounds=[]
            polynomial=[0]*(len(groups)+1)
            for b in range(1<<len(groups)):
                c=excess(a0|union(g for i,g in enumerate(groups) if b>>i&1))
                q=c0+sum(i for j,i in enumerate(individual) if b>>j&1)+sum(
                    j for (a,d),j in pairs.items() if b>>a&1 and b>>d&1)
                assert c0<=c<=q
                costs.append(c);bounds.append(q);subsets+=1
                k=b.bit_count()
                for j in range(len(groups)-k+1):polynomial[k+j]+=c*comb(len(groups)-k,j)*(-1)**j
            means=[]
            for ps in probes(len(groups)):
                formula=sum(1-(0 if a0>>v&1 else prod(1-ps[i] for i,g in enumerate(groups) if g>>v&1))
                            for v in range(3))-1+(prod(1-p for p in ps) if a0==0 else 0)
                actual=weighted(costs,ps);bound=weighted(bounds,ps)
                assert actual==formula and actual<=bound
                means.append([str(actual),str(actual-c0),str(bound)])
            say(kind='singleton',deterministic_incidence=list(d0),index=index,
                random_multiplicities=list(multiplicities),groups=groups,A0=a0,initial=c0,
                subset_costs=costs,subset_envelopes=bounds,uniform_polynomial=polynomial,means=means)
        rejects.append([list(d0),rejected])
    assert (accepted,subsets)==(461,2899)
    assert sum(n for _,n in rejects)==58588
    say(kind='singleton_summary',candidate_pairs=59049,accepted=accepted,rejected=58588,
        subset_costs=subsets,probability_controls=accepted*8,sponsor_histogram=dict(histogram),rejections_by_preload=rejects)

def expand(triples):
    blocks=tuple(tuple(range(3*b,3*b+3)) for b in range(2*len(triples)+1))
    used=Counter();connectors=[]
    for t in triples:
        connectors.append(tuple(blocks[b][used[b]] for b in t));used.update(t)
    return blocks,tuple(connectors)

def hall(triples,hb,hq):
    rows=[]
    for s in range(1<<len(triples)):
        if s&hq:continue
        selected=[i for i in range(len(triples)) if s>>i&1]
        nb=union(mask(triples[i]) for i in selected)
        short=all(sum(i!=j and bool(set(triples[i])&set(triples[j])) for j in selected)<=1 for i in selected)
        rows.append((s.bit_count()-(nb&~hb).bit_count(),short))
    return max(d for d,_ in rows),max(d for d,q in rows if q)

def tree_tables():
    for index,triples in enumerate(TEMPLATES):
        blocks,connectors=expand(triples);states={(0,0)}
        for b,block in enumerate(blocks):
            additions={(bool(vs)*(1<<b),mask(q for q,e in enumerate(connectors) if set(vs)&set(e)))
                for size in range(4) for vs in combinations(block,size)}
            states={(hb|db,hq|dq) for hb,hq in states for db,dq in additions}
        degree=Counter(b for t in triples for b in t)
        leaf=mask(b for b,d in degree.items() if d==1)
        table=[]
        for hb,hq in sorted(states):
            full,short=hall(triples,hb,hq);gap=full-short
            assert 0<=gap<=1
            if len(triples)==3 and gap:assert hq==0 and hb&leaf==leaf
            table.append([hb,hq,full,short])
        say(kind='tree',index=index,triples=triples,blocks=blocks,connectors=connectors,
            leaf_blocks=leaf,states=table,gap_counts=dict(Counter(a-b for _,_,a,b in table)))

def covering_mask(edges,n,size,required=0,ban=0):
    free=[v for v in range(n) if not (required|ban)>>v&1]
    for vs in combinations(free,size-required.bit_count()):
        take=required|mask(vs)
        if all(take&mask(e) for e in edges):return take
    raise AssertionError('No cover witness at declared size')

def host_control():
    # The common I/O checked the six original pins before reaching this call.
    src=runpy.run_path(str(ROOT/'scripts/verify_rs0003_spoke_forcing.py'))
    x,chain_edges,roots=src['chain'](3);gx,ge=src['gadget']()
    edges=list(chain_edges);centers=set();ports={};maps=[]
    for r in roots:
        start=len(x);labels={v:start+v-(v>9) for v in range(46) if v!=9};labels[9]=r
        maps.append(labels);centers|=src['join'](x,edges,r,gx,ge)
        for c,row in ((5,9),(6,0),(7,4)):
            spokes=[e for e in ge if c in e]
            ports[labels[c]]=[labels[row if e in src['ROW_SPOKES'] else min(set(e)-{c})] for e in spokes]
    src['check_host'](x,edges,centers)
    d0=sorted(m[5] for m in maps);random=sorted(centers-set(d0))
    residual=[e for e in edges if not set(e)&centers]
    components=[tuple(range(21))]+[tuple(e) for e in residual if min(e)>=21]
    assert len(components)==71 and len(residual)==80
    rootmask=mask(roots);profiles=[]
    for b in range(32):
        take=mask(r for i,r in enumerate(roots) if b>>i&1)
        profiles.append(src['constrained'](tuple(sorted(map(mask,chain_edges))),take,rootmask^take))
    assert min(profiles)+70==77
    assert min(c+5*15-b.bit_count() for b,c in enumerate(profiles))==78
    chain_r=covering_mask(chain_edges,21,7)
    chain_h=covering_mask(chain_edges,21,8,rootmask)
    seed_edges=((0,1,8),(2,3,4),(2,5,9),(0,3,6),(1,4,7))
    seed_h=covering_mask(seed_edges,10,3,1<<9)
    local_private=tuple(v for arm in range(6) for v in (10+6*arm,11+6*arm))
    cover_r={v for v in range(21) if chain_r>>v&1}
    cover_h={v for v in range(21) if chain_h>>v&1}
    for m in maps:
        cover_r.update(m[v] for v in (0,2,*local_private))
        cover_h.update(m[v] for v in (*[v for v in range(10) if seed_h>>v&1 and v!=9],*local_private))
    assert len(cover_r)==77 and len(cover_h)==78
    assert all(set(e)&cover_r for e in residual) and all(set(e)&cover_h for e in edges)
    outcomes=[]
    for b in range(1024):
        selected=d0+[c for i,c in enumerate(random) if b>>i&1]
        requests=set(v for c in selected for v in ports[c])
        a=mask(v for v in requests if v<21)
        hb=mask(v//3 for v in range(21) if a>>v&1)
        hq=mask(i for i,e in enumerate(chain_edges[7:]) if a&mask(e))
        full,short=hall(TEMPLATES[2],hb,hq)
        duplicate=a.bit_count()-hb.bit_count()
        singleton_cost=sum(max(0,len(requests&set(e))-1) for e in components[1:])
        e=full+duplicate+singleton_cost;c=short+duplicate+singleton_cost
        assert a==rootmask and (e,c)==(1,0)
        outcomes.append([b,e,c,len(selected)-e])
    means=[]
    for p in (F(0),F(1,8),F(1,3),F(1,2),F(1)):
        saving=sum(F(row[3])*p**b.bit_count()*(1-p)**(10-b.bit_count()) for b,row in enumerate(outcomes))
        assert saving==4+10*p
        means.append([str(p),str(saving),str(1346+600*saving)])
    say(kind='actual_host',values=x,edges=edges,centers=sorted(centers),roots=roots,
        deterministic=d0,random=random,routes=ports,chain_exact_root_costs=profiles,
        cover_R=sorted(cover_r),cover_H=sorted(cover_h),n=246,m=125,t=15,tau_R=77,tau_H=78,k=14,W=4873,
        residual_singletons=70,outcomes=outcomes,uniform_mean_saving_ledger=means,
        no_preload_half_gap='1/32',preloaded_gap='1',rank3_credit_after_long='-44',
        all_deterministic_true_ledger=9746,incorrect_initial_gap_dropped_ledger=10346)

def emit():
    singleton_atlas();tree_tables();host_control()
    say(kind='negative_controls',singleton={'initial':'1','full_mean':'3/2','incremental_mean':'1/2'},
        nonpositive={'edges':[[0,1,2],[0,3,4]],'L':-333,'initial':'1','full_mean':'1','incremental_mean':'0'},
        rank3_empty_cap='57/64',rank3_empty_credit='173/8',rank4_any_preload_credit='130')
    say(kind='summary',singleton_patterns=461,singleton_subsets=2899,probability_controls=3688,
        tree_templates=6,actual_host_outcomes=1024,
        scope='fixed hybrid pool proof/actual-host accounting counterexample; no universal pool existence or density claim')

if __name__=='__main__':
    runpy.run_path(str(ROOT/'scripts/rs0003_hybrid_io.py'))['run'](SELF,emit,{},'certificates')
