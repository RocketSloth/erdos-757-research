#!/usr/bin/env python3
"""Recursive cut blocks, shortest-edge minima, and signed edge deletion."""
from pathlib import Path
from functools import cache
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_all_T_core.py';SOURCE='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl'
def say(**r):print(json.dumps(r,sort_keys=True))
def clean(es):return tuple(sorted(set(tuple(sorted(e)) for e in es)))
@cache
def cover(es):
    if not es:return ()
    if () in es:return None
    e=min(es,key=lambda e:(len(e),e));choices=[]
    for v in e:
        C=cover(tuple(f for f in es if v not in f))
        if C is not None:choices.append(tuple(sorted((*C,v))))
    return min(choices,key=lambda C:(len(C),C)) if choices else None
def parts(V,adj):
    todo=set(V);out=[]
    while todo:
        seen={min(todo)};front=list(seen)
        while front:
            v=front.pop();new=(adj[v]&V)-seen;seen|=new;front.extend(new)
        todo-=seen;out.append(seen)
    return out
def split(V,adj):
    for v in sorted(V):
        cs=parts(V-{v},adj)
        if len(cs)>1:return [b for c in cs for b in split(c|{v},adj)]
    return [tuple(sorted(V))]
def emit():
    src=[json.loads(r) for r in (ROOT/SOURCE).read_bytes().splitlines()];qs=[r for r in src if r['kind']=='maximum_T'];old={(r['tid'],r['bits']):r for r in src if r['kind']=='case'}
    assert len(qs)==45 and len(old)==23040;root_sizes=Counter();boundary_sizes=Counter();d_hist=Counter();eps_hist=Counter();baselines=Counter();negative_cases=0;negative_T=[];binary_topology=[];sig=set();worst=[];shape=set();case_count=0
    for q in qs:
        tid=q['tid'];T=q['T'];V=set(q['vertices']);tagged=[(None,tuple(e)) for e in q['residual_edges']]+[(m['center'],tuple(d['pair'])) for m in q['attachment_maps'] for d in m['incident']];adj={v:set() for v in V}
        for c,e in tagged:
            for v in e:adj[v]|=set(e)-{v}
        assert len(parts(V,adj))==1;bags=sorted(split(V,adj));root=min(bags,key=lambda b:(-len(b),b));core=set(root);inside=[(c,e) for c,e in tagged if set(e)<=core];branches={};component_counts=Counter()
        for vv in parts(V-core,adj):
            ee=[(c,e) for c,e in tagged if set(e)&vv];touch=set().union(*(set(e)&core for c,e in ee));assert len(touch)==1;z=touch.pop();assert all(set(e)<=vv|{z} for c,e in ee)
            if z not in branches:branches[z]=[set(),[]]
            branches[z][0]|=vv;branches[z][1].extend(ee);component_counts[z]+=1
        B=sorted(branches);A=sorted({c for c,e in inside if c is not None});potential=[sum(z in e for c,e in branches[z][1]) for z in B]
        assert sum(len(vv) for vv,ee in branches.values())==92-len(core) and sum(len(ee) for vv,ee in branches.values())+len(inside)==61
        assert all(sum(set(e)<=set(b) for b in bags)==1 for c,e in tagged)
        baseline=old[tid,0]['tau'];baselines[baseline]+=1;root_sizes[len(root)]+=1;boundary_sizes[len(B)]+=1;d_hist.update(potential)
        if max(potential)<=1:binary_topology.append(tid)
        shape.add((root,tuple((c,e) for c,e in inside)))
        say(kind='setup',tid=tid,T=T,vertices=q['vertices'],residual_edges=q['residual_edges'],attachment_maps=q['attachment_maps'],bags=bags,root=list(root),boundary=B,support=A,potential_incidence=potential,baseline=baseline,root_constraints=[dict(center=c,edge=e) for c,e in inside],branches=[dict(boundary=z,vertices=sorted(branches[z][0]),components=component_counts[z],constraints=[dict(center=c,edge=e) for c,e in branches[z][1]]) for z in B])
        local_negative=0;hist=Counter();normalized=set()
        for bits in range(512):
            S={t for j,t in enumerate(T) if bits>>j&1};ms=[];cs=[];incs=[]
            for z in B:
                vv,ee=branches[z];es=[e for c,e in ee if c is None or c in S];incs.append(sum(z in e for e in es))
                c0=cover(clean(tuple(v for v in e if v!=z) for e in es));c1=cover(clean(e for e in es if z not in e));assert c0 is not None and c1 is not None
                m=[len(c0),len(c1)];assert 0<=m[0]-m[1]<=incs[-1];ms.append(m);cs.append([list(c0),sorted((*c1,z))])
            eps=[m[0]-m[1] for m in ms];K=sum(m[0] for m in ms);Z={z for z,e in zip(B,eps,strict=True) if e>=1};L=sum(max(e-1,0) for e in eps);active=[e for c,e in inside if c is None or c in S];remaining=clean(e for e in active if not set(e)&Z);unit=cover(remaining);assert unit is not None
            C=sorted(set(unit)|Z);g=len(unit)-L;tau=K+g;union=sorted(set(C).union(*(set(cs[j][int(z in C)]) for j,z in enumerate(B))));allactive=[e for c,e in tagged if c is None or c in S]
            assert tau==len(union)==old[tid,bits]['tau'] and all(set(e)&set(union) for e in allactive)
            lifted=sorted(set(union)|(set(T)-S));assert len(lifted)==tau+9-len(S) and all(set(e)&set(lifted) for e in src[0]['full_edges'])
            a=sum(1<<j for j,t in enumerate(A) if t in S);key=(a,tuple(eps));normalized.add(key);sig.add((tid,*key));eps_hist.update(eps);hist[tau-baseline]+=1;case_count+=1
            if L:negative_cases+=1;local_negative+=1
            r=dict(kind='case',tid=tid,bits=bits,activation=a,epsilon=eps,K=K,L=L,g=g,unit_core_tau=len(unit),tau=tau,extra=tau-baseline,credit=len(S)-(tau-baseline),messages=ms,conditional_covers=cs,active_incidence=incs,core_cover=C,residual_cover=union,full_cover=lifted)
            say(**r)
            if L and len(worst)<10:worst.append(r)
        if local_negative:negative_T.append(tid)
        say(kind='T_summary',tid=tid,root_points=len(root),boundary_points=len(B),support=len(A),negative_cases=local_negative,normalized_states=len(normalized),extra_histogram={str(k):v for k,v in hist.items()})
    controls=[]
    for name,edges,ban in [('two-incidence',[(0,1),(0,2)],{0}),('singleton',[(0,)],{0}),('extra-ban',[(0,1)],{0,1})]:
        c0=cover(clean(set(e)-ban for e in edges));c1=cover(clean(e for e in edges if 0 not in e));m0=None if c0 is None else len(c0);m1=len(c1);controls.append(dict(name=name,edges=edges,m0=m0,m1=m1,epsilon=None if m0 is None else m0-m1))
    assert controls[0]['epsilon']==2 and controls[1]['m0'] is None and controls[2]['m0'] is None
    say(kind='controls',cases=controls,negative_empty_core_g=-1,unsigned_deletion_g=0)
    assert case_count==23040 and baselines=={25:20,26:16,27:7,28:2}
    say(kind='negative_case_examples',cases=worst)
    say(kind='summary',maximum_T=45,cases=case_count,root_size_histogram={str(k):v for k,v in root_sizes.items()},boundary_size_histogram={str(k):v for k,v in boundary_sizes.items()},potential_incidence_histogram={str(k):v for k,v in d_hist.items()},actual_epsilon_histogram={str(k):v for k,v in eps_hist.items()},root_constraint_shapes=len(shape),binary_topology_T=binary_topology,negative_weight_T=negative_T,negative_weight_cases=negative_cases,T_normalized_states=len(sig),baseline_histogram={str(k):v for k,v in baselines.items()},edge_branch_states=cover.cache_info().currsize,full_tau=31,maximum_centers=9,W=2821,full_ledger=5642,scope='conditional signed core identity and complete finite all45-T realization;no arbitrary-host exhaustion/universal recovery')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_all_T_core_io.py'))['run'](SELF,emit,{},'certificates')
