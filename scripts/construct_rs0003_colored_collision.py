#!/usr/bin/env python3
"""Degree/coedge invariant; bitmask reconstruction of the two activation cubes."""
from pathlib import Path
from collections import Counter
from hashlib import sha256
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_colored_collision.py';ALL='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl'
def say(**r):print(json.dumps(r,sort_keys=True))
def mask(V):return sum(1<<v for v in set(V))
def digest(value):return sha256((json.dumps(value,separators=(',',':'))+'\n').encode()).hexdigest()
def normal(E):
    out=[]
    for e in sorted(set(E),key=lambda e:(e.bit_count(),e)):
        if not any(e&f==f for f in out):out.append(e)
    return tuple(sorted(out))
def profile(E,n):
    deg=Counter(v for e in E for v in e)
    rows=[dict(vertex=v,degree=deg[v],leaf_coedges=[i for i,e in enumerate(E) if v in e and any(u!=v and deg[u]==1 for u in e)]) for v in range(n)]
    return rows,[r['vertex'] for r in rows if r['degree']==3 and r['leaf_coedges']]
def components(E,n):
    todo=set(range(n));out=[]
    while todo:
        seen={min(todo)};front=list(seen)
        while front:
            v=front.pop();new={u for e in E if v in e for u in e}-seen;seen|=new;front.extend(new)
        out.append(sorted(seen));todo-=seen
    return out
def emit():
    src=[json.loads(s) for s in (ROOT/ALL).read_bytes().splitlines()];E=src[0]['full_edges'];assert len(E)==61 and len(set(map(frozenset,E)))==61 and all(len(e)==3 for e in E) and set(v for e in E for v in e)==set(range(101))
    rows,P=profile(E,101);assert P==[29];ts={r['tid']:r for r in src if r['kind']=='maximum_T'};summaries={r['tid']:r for r in src if r['kind']=='T_summary'};cases={(r['tid'],r['bits']):r for r in src if r['kind']=='case'};assert len(ts)==45 and len(cases)==23040
    expected={34:[7,22,24,25,26,27,28,29,35],44:[11,21,24,25,26,27,28,32,35]};say(kind='incidence',points=101,full_edges=E,point_profiles=rows,degree_histogram=dict(Counter(r['degree'] for r in rows)),P=P,anchor_incident=[dict(edge_index=i,edge=e,degrees=[rows[v]['degree'] for v in e]) for i,e in enumerate(E) if 29 in e])
    models={};constraints={}
    for tid,T in expected.items():
        r=ts[tid];assert r['T']==T and len(T)==9 and all(rows[t]['degree']==3 for t in T) and all(len(set(e)&set(T))<=1 for e in E)
        res=[e for e in E if not set(e)&set(T)];a=[dict(center=t,incident=[dict(edge_index=i,edge=e,pair=sorted(set(e)-{t})) for i,e in enumerate(E) if t in e]) for t in T];assert res==r['residual_edges'] and a==r['attachment_maps'] and len(res)==34 and r['vertices']==sorted(set(range(101))-set(T)) and r['base_tau']==28 and summaries[tid]['k']==6
        say(kind='model',tid=tid,T=T,intersection=sorted(set(T)&set(P)),residual_edges=res,attachment_maps=a,base_tau=28,k=6)
        models[tid]=[]
        for bits in range(512):
            S={t for j,t in enumerate(T) if bits>>j&1};F=normal([*(mask(e) for e in res),*(mask(q['pair']) for m in a if m['center'] in S for q in m['incident'])]);q=cases[tid,bits];C=mask(q['residual_cover']);FC=mask(q['full_cover']);assert digest(F)==q['constraints_sha256_lf'] and C.bit_count()==q['tau'] and C&mask(T)==0 and all(e&C for e in F) and FC==C|mask(set(T)-S) and FC.bit_count()==q['tau']+9-len(S) and all(mask(e)&FC for e in E) and q['extra']==q['tau']-28 and q['credit']==len(S)-q['extra'] and q['extra']==summaries[tid]['costs'][bits]
            models[tid].append([q['tau'],q['extra'],q['credit']]);constraints[tid,bits]=digest(F)
    assert models[34]==models[44] and set(expected[34])&set(P)=={29} and not set(expected[44])&set(P)
    for bits in range(512):say(kind='paired_case',bits=bits,tau=models[34][bits][0],extra=models[34][bits][1],credit=models[34][bits][2],constraint_hashes={str(t):constraints[t,bits] for t in expected})
    relabeled=[[100-v for v in e] for e in E];rp,rP=profile(relabeled,101);assert rP==[71] and all(rp[100-v]['degree']==rows[v]['degree'] for v in range(101));counts=[len({100-v for v in T}&set(rP)) for T in expected.values()];assert counts==[1,0]
    C6=[[i,(i+1)%6] for i in range(6)];triangles=[[0,1],[1,2],[2,0],[3,4],[4,5],[5,3]];assert profile(C6,6)[1]==profile(triangles,6)[1]==[] and len(components(C6,6))==1 and len(components(triangles,6))==2;say(kind='controls',relabel_map=[100-v for v in range(101)],relabeled_P=rP,selected_counts=counts,cycle_edges=C6,triangle_edges=triangles,component_counts=[1,2],scope='graph-only controls')
    say(kind='summary',P=P,selected_counts=[1,0],colored_isomorphic=False,models=2,paired_cases=512,activation_systems=1024,base_tau=28,k=6,source_minima='inherited,not re-optimized',full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='CC1 general invariant and finite colored nonisomorphism;not full automorphism-group enumeration or universal recovery')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_colored_collision_io.py'))['run'](SELF,emit,{},'certificates')
