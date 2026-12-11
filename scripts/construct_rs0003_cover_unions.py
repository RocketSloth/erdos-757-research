#!/usr/bin/env python3
"""Uncovered-edge minima and complete forced-point certificates for cover unions."""
from pathlib import Path
from functools import cache
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_cover_unions.py';PRIOR='audits/phase28-rs0003-all-T-core/certificates.jsonl'
def say(**r):print(json.dumps(r,sort_keys=True))
def clean(es):return tuple(sorted(set(tuple(sorted(e)) for e in es)))
@cache
def cover(es):
    if not es:return ()
    if () in es:return None
    edge=min(es,key=lambda e:(len(e),e));choices=[]
    for v in edge:
        C=cover(tuple(e for e in es if v not in e))
        if C is not None:choices.append(tuple(sorted((*C,v))))
    return min(choices,key=lambda C:(len(C),C)) if choices else None
def parts(V,edges):
    adj={v:set() for v in V}
    for e in edges:
        for v in set(e)&V:adj[v]|=(set(e)&V)-{v}
    todo=set(V);out=[]
    while todo:
        C={min(todo)};front=list(C)
        while front:
            v=front.pop();new=adj[v]-C;C|=new;front.extend(new)
        todo-=C;out.append(C)
    return out
def emit():
    prior=[json.loads(s) for s in (ROOT/PRIOR).read_bytes().splitlines()];setups={r['tid']:r for r in prior if r['kind']=='setup'};cases=[r for r in prior if r['kind']=='case'];catalog={};groups={};excluded=[];rows=forced=0;epshist=Counter();degreehist=Counter();branchsizes=Counter();lowdegree=0
    for tid,p in setups.items():
        core=set(p['root']);tagged=[(None,tuple(e)) for e in p['residual_edges']]+[(m['center'],tuple(d['pair'])) for m in p['attachment_maps'] for d in m['incident']];outside=[(c,e) for c,e in tagged if not set(e)<=core]
        for V in parts(set(p['vertices'])-core,[e for c,e in outside]):
            tag=[(c,e) for c,e in outside if set(e)&V];touch=set().union(*(set(e)&core for c,e in tag));assert len(touch)==1;z=touch.pop();cid=min(V);assert all(set(e)<=V|{z} for c,e in tag);inc=[(c,e) for c,e in tag if z in e];key=(tid,z,cid);groups.setdefault((tid,z),[]).append(key)
            if len(inc)!=1:assert len(inc)==2 and len(V)==5;excluded.append(list(key));continue
            center,edge=inc[0];D=set(edge)-{z};assert D;support=sorted({c for c,e in tag if c is not None});profiles=[];branchsizes[len(V)+1]+=1
            for a in range(1<<len(support)):
                S={t for j,t in enumerate(support) if a>>j&1};active=center is None or center in S;E0=clean(e for c,e in tag if z not in e and (c is None or c in S));C=cover(E0);assert C is not None;tau=len(C);pointrows=[];U=set()
                for v in sorted(V):
                    cv=cover(tuple(e for e in E0 if v not in e));assert cv is not None;chosen=sorted((*cv,v));minimum=len(chosen);assert minimum>=tau
                    if minimum==tau:U.add(v)
                    pointrows.append(dict(point=v,tau_forced=minimum,cover=chosen));forced+=1
                c0=cover(clean([*E0,D] if active else E0));assert c0 is not None;m=[len(c0),tau];epsilon=int(active and not U&D);assert m[0]-m[1]==epsilon
                degree=Counter(v for e in E0 for v in e);maximum=max(degree.values(),default=0);degreehist[maximum]+=1;lowdegree+=maximum<=2
                profiles.append(dict(activation=a,active_incident=active,E0=[list(e) for e in E0],D=sorted(D),tau_E0=tau,minimum_cover=list(C),minimum_cover_union=sorted(U),forced_points=pointrows,m=m,epsilon=epsilon,conditional_covers=[list(c0),sorted((*C,z))],maximum_point_degree_E0=maximum));epshist[epsilon]+=1;rows+=1
            q=dict(kind='component',tid=tid,boundary=z,cid=cid,vertices=sorted(V|{z}),support=support,constraints=[dict(center=c,edge=e) for c,e in tag],incident_center=center,incident_edge=list(edge),profiles=profiles);catalog[key]=q;say(**q)
    assert len(catalog)==380 and len(excluded)==10;references=aggregate=reconciled=negative=0;baseline=Counter()
    for tid,p in setups.items():baseline[next(r for r in cases if r['tid']==tid and r['bits']==0)['tau']]+=1
    for r in cases:
        p=setups[r['tid']];T=p['T'];S={t for j,t in enumerate(T) if r['bits']>>j&1};messages=[];chosen=[]
        for j,z in enumerate(p['boundary']):
            keys=groups[r['tid'],z]
            if any(k not in catalog for k in keys):assert len(keys)==1;messages.append(r['messages'][j]);chosen.append(r['conditional_covers'][j]);continue
            selected=[]
            for k in keys:
                c=catalog[k];a=sum(1<<i for i,t in enumerate(c['support']) if t in S);selected.append(c['profiles'][a]);references+=1
            m=[sum(c['m'][b] for c in selected) for b in (0,1)];assert m==r['messages'][j];messages.append(m);chosen.append([sorted(set().union(*(set(c['conditional_covers'][b]) for c in selected))) for b in (0,1)]);aggregate+=1
        epsilon=[m[0]-m[1] for m in messages];K=sum(m[0] for m in messages);L=sum(max(e-1,0) for e in epsilon);tau=K-L+r['unit_core_tau'];assert epsilon==r['epsilon'] and K==r['K'] and L==r['L'] and tau==r['tau'];C=r['core_cover'];union=sorted(set(C).union(*(set(chosen[j][int(z in C)]) for j,z in enumerate(p['boundary']))));assert len(union)==tau
        active=p['residual_edges']+[d['pair'] for m in p['attachment_maps'] if m['center'] in S for d in m['incident']];assert all(set(e)&set(union) for e in active);lift=sorted(set(union)|(set(T)-S));full=p['residual_edges']+[sorted([m['center'],*d['pair']]) for m in p['attachment_maps'] for d in m['incident']];assert len(lift)==tau+9-len(S) and all(set(e)&set(lift) for e in full)
        say(kind='case',tid=r['tid'],bits=r['bits'],K=K,L=L,tau=tau,residual_cover=union,full_cover=lift);reconciled+=1;negative+=bool(L)
    assert references==194560 and aggregate==184320 and reconciled==23040 and negative==1280 and baseline=={25:20,26:16,27:7,28:2}
    controls=dict(kind='controls',E0=[[0,1]],D=[0],saved_cover=[1],other_cover=[0],minimum_cover_union=[0,1],minimum_cover_intersection=[],m=[1,1],epsilon=0,singleton_banned_infeasible=cover(((),)) is None,scope='auxiliary unit constraints,not arithmetic/source-host claims');say(**controls)
    say(kind='summary',components=380,excluded_d2=excluded,local_activation_rows=rows,conditional_minima=2*rows,forced_point_queries=forced,local_epsilon_histogram={str(k):v for k,v in epshist.items()},E0_max_degree_histogram={str(k):v for k,v in degreehist.items()},degree_at_most_two_rows=lowdegree,component_size_histogram={str(k):v for k,v in branchsizes.items()},global_component_references=references,aggregate_message_references=aggregate,reconciled_global_cases=reconciled,negative_cases=negative,edge_branch_states=cover.cache_info().currsize,full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='conditional minimum-cover-union criterion plus complete finite one-incidence domain;global reconciliation uses pinned prior core minima')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_cover_unions_io.py'))['run'](SELF,emit,{},'certificates')
