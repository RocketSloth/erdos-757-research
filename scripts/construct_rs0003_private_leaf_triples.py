#!/usr/bin/env python3
"""Direct component covers and exact weighted private-leaf triple census."""
from pathlib import Path
from hashlib import sha256
from functools import cache
from collections import Counter
from itertools import combinations
from math import comb
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_private_leaf_triples.py'
INPUT='audits/phase28-rs0003-joint-boundary/next-private-leaf-triples-inputs.json';INPUT_PIN='4e612910300916203d6b409548ced7bab7ef546da548159feb13d3413bacd191'
SOURCE='audits/phase28-rs0003-joint-boundary/certificates.jsonl';HOSTS='audits/phase28-rs0003-leaf-coupling/certificates.jsonl';LEAVES=tuple(range(53,94,2))
def say(**r):print(json.dumps(r,sort_keys=True))
def mask(vs):return sum(1<<v for v in set(vs))
def pins():
    lf=lambda b:b.replace(b'\r\n',b'\n');data=json.loads((ROOT/INPUT).read_bytes());assert sha256(lf((ROOT/INPUT).read_bytes())).hexdigest()==INPUT_PIN and len(data['sha256_lf'])==6
    for p,h in data['sha256_lf'].items():assert sha256(lf((ROOT/p).read_bytes())).hexdigest()==h,p
def parts(vertices,edges):
    remaining=set(vertices);out=[]
    while remaining:
        seen={min(remaining)};old=set()
        while old!=seen:old=seen.copy();seen|=set().union(*(set(e) for e in edges if seen&set(e)))
        remaining-=seen;out.append(sorted(seen))
    return out
@cache
def cover(edges):
    if not edges:return 0
    return min(((1<<v)|cover(tuple(e for e in edges if not e>>v&1)) for v in range(120) if edges[0]>>v&1),key=lambda c:(c.bit_count(),c))
def local(vs,es):
    leaves=sorted(set(vs)&set(LEAVES));mm=tuple(sorted(map(mask,es)));tau=cover(mm).bit_count();profiles=[];lookup={};poly=Counter();compatible=[0]*4;bad=[]
    for k in range(min(3,len(leaves))+1):
        for A in combinations(leaves,k):
            F=mask(A);C=F|cover(tuple(e for e in mm if not e&F));extra=C.bit_count()-tau;assert 0<=extra<=k
            profiles.append(dict(leaves=A,extra=extra,cover=[v for v in vs if C>>v&1]));lookup[A]=extra;poly[k,extra]+=1
            ok=all(lookup[(v,)]==0 for v in A) and all(lookup[tuple(B)]==0 for B in combinations(A,2))
            if ok:compatible[k]+=1
            if k==3 and ok and extra>0:bad.append(A)
    free=[v for v in leaves if lookup[(v,)]==0];pairs=[A for A in combinations(free,2) if lookup[A]>0]
    return dict(vertices=vs,edges=es,leaves=leaves,tau=tau,profiles=profiles,polynomial={str(k):v for k,v in poly.items()},compatible_counts=compatible,bad_triples=bad,free_leaves=free,free_pair_obstructions=pairs),lookup,poly
def convolve(a,b):
    out=Counter()
    for (k,c),n in a.items():
        for (j,d),m in b.items():
            if k+j<=3:out[k+j,c+d]+=n*m
    return out
def emit():
    pins();source=[json.loads(s) for s in (ROOT/SOURCE).read_bytes().splitlines()];source=[r for r in source if r['kind']=='case'];hosts=[json.loads(s) for s in (ROOT/HOSTS).read_bytes().splitlines()][1:-1]
    catalog=[];keys={};lookups=[];polys=[];cases=[];total=Counter();category=Counter();reals=Counter();witnesses={};bad_occurrences=0;oldstates=Counter();roots=Counter();baseline=Counter();free_counts=[0]*22;maximum_free=Counter()
    for q in source:
        i=q['index'];h=hosts[i];T=set(q['T']);es=h['original_edges'];degree=Counter(v for e in es for v in e)
        assert q['injection']==h['injection'] and len(T)==9 and all(degree[v]==3 for v in T) and all(len(T&set(e))<=1 for e in es)
        residual=sorted(tuple(sorted(e)) for e in es if not T&set(e));vertices=set(range(100))-T;ids=[]
        expected=[tuple(sorted((root,53+2*j,54+2*j))) for j,root in enumerate(v for v in range(29,53) if v not in {29,32,35})]
        assert len(expected)==21 and set(expected)<=set(residual) and all(sum(v in e for e in residual)==1 for v in LEAVES)
        for vs in parts(vertices,residual):
            ee=[e for e in residual if set(e)<=set(vs)];key=(tuple(vs),tuple(ee))
            if key not in keys:
                c,l,p=local(vs,ee);assert len(c['free_leaves'])<=2 and (len(c['free_leaves'])<2 or l[tuple(c['free_leaves'])]==1);keys[key]=len(catalog);c.update(kind='component',id=len(catalog));catalog.append(c);lookups.append(l);polys.append(p)
            ids.append(keys[key])
        assert sum(catalog[c]['tau'] for c in ids)==q['old_tau']
        poly=Counter({(0,0):1});cp=Counter({(0,0):1});bad=[];leafmap={}
        for cid in ids:
            c=catalog[cid];poly=convolve(poly,polys[cid]);cp=convolve(cp,Counter({(j,0):n for j,n in enumerate(c['compatible_counts']) if n}));bad.extend(tuple(A) for A in c['bad_triples'])
            for v in c['leaves']:leafmap[v]=cid
        assert set(leafmap)==set(LEAVES) and all(sum(n for (j,e),n in poly.items() if j==k)==comb(21,k) for k in range(4))
        free_singles=poly[1,0];pairwise=cp[3,0];counts={'not_all_singles_free':comb(21,3)-comb(free_singles,3),'single_free_pair_obstruction':comb(free_singles,3)-pairwise,'pairwise_free_joint_free':pairwise-len(bad),'pairwise_free_joint_costly':len(bad)}
        assert sum(counts.values())==1330
        def excess(A):
            grouped={}
            for v in A:grouped.setdefault(leafmap[v],[]).append(v)
            return sum(lookups[c][tuple(sorted(vs))] for c,vs in grouped.items())
        old=[excess(A) for A in ((),(53,),(55,),(53,55))];assert old==q['excess'] and q['inherited_full_ledger']==5642
        groups=[catalog[c]['free_leaves'] for c in ids if catalog[c]['free_leaves']];all_free=[1]
        for group in groups:
            new=[0]*(len(all_free)+1)
            for k,n in enumerate(all_free):new[k]+=n;new[k+1]+=len(group)*n
            all_free=new
        all_free+= [0]*(22-len(all_free));assert all(all_free[k]==poly[k,0] for k in range(4))
        c=dict(kind='case',index=i,source_choice=q['source_choice'],injection=q['injection'],realized=q['realized'],T=q['T'],components=ids,old_tau=q['old_tau'],counts={str(k):v for k,v in poly.items()},triple_categories=counts,bad_triples=bad,free_groups=groups,free_subset_counts=all_free,maximum_free_pool=len(groups),inherited_delta=q['delta'],inherited_new_roots=q['new_roots'],inherited_full_ledger=5642)
        cases.append(c);total.update(poly);category.update(counts);reals[q['realized']]+=len(bad);bad_occurrences+=len(bad);oldstates[tuple(old)]+=1;roots[tuple(q['new_roots'])]+=1;baseline[q['delta']]+=1;maximum_free[len(groups)]+=1
        for k,n in enumerate(all_free):free_counts[k]+=n
        for A in bad:
            key=str(q['realized'])
            if key in witnesses:continue
            forced=[]
            for k in range(4):
                for F in combinations(A,k):
                    C=[]
                    for cid in ids:
                        localF=tuple(sorted(set(F)&set(catalog[cid]['leaves'])));C.extend(next(r['cover'] for r in catalog[cid]['profiles'] if tuple(r['leaves'])==localF))
                    forced.append(dict(leaves=F,tau=len(C),cover=sorted(C)))
            witnesses[key]=dict(kind='source_witness',index=i,source_choice=q['source_choice'],injection=q['injection'],T=q['T'],realized=q['realized'],leaves=A,residual_edges=residual,vertices=sorted(vertices),forced=forced,source_chart=h['source_chart'],arithmetic=h['arithmetic'],scope='actual source incidence witness;geometry inherited until separately checked')
    control,_,_=local([0,1,2,53,54,55,56,57,58],[(0,1,2),(0,53,54),(1,55,56),(2,57,58)]);control.update(kind='control',name='dual-claw');assert control['bad_triples']==[(53,55,57)]
    assert len(cases)==10170 and category['pairwise_free_joint_costly']==bad_occurrences and baseline=={0:9690,1:480}
    say(kind='setup',leaves=LEAVES,hosts=336,selections=10170,component_count=len(catalog),subset_sizes=[1,2,3],source_triple_occurrences=13526100)
    for c in catalog+cases+[control]+list(witnesses.values()):say(**c)
    say(kind='summary',hosts=336,selections=10170,component_count=len(catalog),local_profile_entries=sum(len(c['profiles']) for c in catalog),maximum_component_leaves=max(len(c['leaves']) for c in catalog),counts={str(k):v for k,v in total.items()},triple_categories=dict(category),pairwise_free_joint_costly=bad_occurrences,bad_realized_states={str(k):v for k,v in reals.items()},old53_55_states={str(k):v for k,v in oldstates.items()},inherited_new_root_profiles={str(k):v for k,v in roots.items()},inherited_baseline_states={str(k):v for k,v in baseline.items()},zero_cost_subset_counts=free_counts,total_zero_cost_pools=sum(free_counts),maximum_free_pool_histogram={str(k):v for k,v in maximum_free.items()},inherited_full_ledger=5642,t=9,scope='general distinct-private-edge matching deletion identity;complete finite triple census and conditional partition rule for all21-leaf subsets;no universal recovery/density or new geometry')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_private_leaf_triples_io.py'))['run'](SELF,emit,{},'certificates')
