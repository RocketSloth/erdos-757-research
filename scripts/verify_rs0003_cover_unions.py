#!/usr/bin/env python3
"""Independent vertex optimal-family unions and boundary-rooted source maps."""
from pathlib import Path
from functools import cache
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_cover_unions.py';PRIOR='audits/phase28-rs0003-all-T-core/certificates.jsonl';CERT='audits/phase28-rs0003-minimum-cover-unions/certificates.jsonl';CERT_PIN='17e2689331686eee204b4f8d455bfad22634f26b42c6bf60d068d50a73221e69'
def say(**r):print(json.dumps(r,sort_keys=True))
def clean(es):
    ss={tuple(sorted(set(e))) for e in es};return tuple(sorted(e for e in ss if not any(set(f)<set(e) for f in ss)))
@cache
def optimum(es):
    if not es:return 0,(),()
    if () in es:return None
    F={e[0] for e in es if len(e)==1}
    if F:
        r=optimum(clean(e for e in es if not set(e)&F))
        if r is None:return None
        return len(F)+r[0],tuple(sorted(F|set(r[1]))),tuple(sorted(F|set(r[2])))
    freq=Counter(v for e in es for v in e);v=min(freq,key=lambda w:(-freq[w],w));yes=optimum(clean(e for e in es if v not in e));no=optimum(clean(set(e)-{v} for e in es));choices=[]
    if yes is not None:choices.append((1+yes[0],tuple(sorted((*yes[1],v))),tuple(sorted((*yes[2],v)))))
    if no is not None:choices.append(no)
    if not choices:return None
    cost=min(r[0] for r in choices);best=[r for r in choices if r[0]==cost];C=min(r[1] for r in best);U=tuple(sorted(set().union(*(set(r[2]) for r in best))));return cost,C,U
def valid(C,es,V):return len(C)==len(set(C)) and set(C)<=set(V) and all(set(e)&set(C) for e in es)
def components(V,es):
    todo=set(V);out=[]
    while todo:
        seen={min(todo)};front=list(seen)
        while front:
            v=front.pop();new=set().union(*(set(e)&V for e in es if v in e))-seen;seen|=new;front.extend(new)
        todo-=seen;out.append(seen)
    return out
def emit():
    prior=[json.loads(s) for s in (ROOT/PRIOR).read_bytes().splitlines()];data=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];setups={r['tid']:r for r in prior if r['kind']=='setup'};cases={(r['tid'],r['bits']):r for r in prior if r['kind']=='case'};catalog={(r['tid'],r['boundary'],r['cid']):r for r in data if r['kind']=='component'};newcases={(r['tid'],r['bits']):r for r in data if r['kind']=='case'};summary=data[-1];excluded=[];groups={};rows=queries=0;eh=Counter();dh=Counter();sizes=Counter();low=0
    for tid,p in setups.items():
        core=set(p['root']);tagged=[(None,tuple(e)) for e in p['residual_edges']]+[(m['center'],tuple(d['pair'])) for m in p['attachment_maps'] for d in m['incident']];outside=[(c,e) for c,e in tagged if not set(e)<=core]
        for z in p['boundary']:
            seen={z};front=[z]
            while front:
                v=front.pop();new=set().union(*(set(e) for c,e in outside if v in e))-seen;assert not (new&core)-{z};seen|=new;front.extend(new)
            for V in components(seen-{z},[e for c,e in outside]):
                tag=[(c,e) for c,e in outside if set(e)&V];assert all(set(e)<=V|{z} for c,e in tag);inc=[(c,e) for c,e in tag if z in e];key=(tid,z,min(V));groups.setdefault((tid,z),[]).append(key)
                if len(inc)!=1:assert len(inc)==2 and len(V)==5;excluded.append(list(key));continue
                r=catalog[key];center,incident=inc[0];D=set(incident)-{z};support=sorted({c for c,e in tag if c is not None});assert r['vertices']==sorted(V|{z}) and r['support']==support and r['incident_center']==center and r['incident_edge']==list(incident) and Counter((c['center'],tuple(c['edge'])) for c in r['constraints'])==Counter(tag) and len(r['profiles'])==1<<len(support);sizes[len(V)+1]+=1
                for a,row in enumerate(r['profiles']):
                    S={t for j,t in enumerate(support) if a>>j&1};active=center is None or center in S;E0=clean(e for c,e in tag if z not in e and (c is None or c in S));best=optimum(E0);assert best is not None;cost,C,U=best;assert row['activation']==a and row['E0']==[list(e) for e in E0] and row['D']==sorted(D) and row['active_incident']==active and row['tau_E0']==cost and row['minimum_cover_union']==list(U) and valid(row['minimum_cover'],E0,V) and len(row['minimum_cover'])==cost
                    assert [q['point'] for q in row['forced_points']]==sorted(V)
                    for q in row['forced_points']:
                        v=q['point'];forced=optimum(clean(e for e in E0 if v not in e));assert forced is not None and q['tau_forced']==1+forced[0] and v in q['cover'] and valid(q['cover'],E0,V) and len(q['cover'])==q['tau_forced'] and (v in U)==(q['tau_forced']==cost);queries+=1
                    banned=optimum(clean([*E0,D] if active else E0));assert banned is not None;m=[banned[0],cost];epsilon=m[0]-m[1];assert epsilon==int(active and not set(U)&D) in (0,1) and row['m']==m and row['epsilon']==epsilon
                    for b,cover in enumerate(row['conditional_covers']):assert valid(cover,[e for c,e in tag if c is None or c in S],V|{z}) and (z in cover)==bool(b) and len(cover)==m[b]+b
                    maximum=max(Counter(v for e in E0 for v in e).values(),default=0);assert row['maximum_point_degree_E0']==maximum;dh[maximum]+=1;low+=maximum<=2;eh[epsilon]+=1;rows+=1
                say(kind='component_checked',tid=tid,boundary=z,cid=min(V),points=len(V)+1,activation_rows=len(r['profiles']))
    assert len(catalog)==380 and len(excluded)==10 and summary['excluded_d2']==excluded and set(cases)==set(newcases) and len(cases)==23040
    references=aggregate=negative=0;baseline=Counter(cases[tid,0]['tau'] for tid in setups)
    for key,r in cases.items():
        tid,bits=key;p=setups[tid];T=p['T'];S={t for j,t in enumerate(T) if bits>>j&1};messages=[];cc=[]
        for j,z in enumerate(p['boundary']):
            keys=groups[tid,z]
            if any(k not in catalog for k in keys):assert len(keys)==1;messages.append(r['messages'][j]);cc.append(r['conditional_covers'][j]);continue
            selected=[]
            for k in keys:
                c=catalog[k];a=sum(1<<i for i,t in enumerate(c['support']) if t in S);selected.append(c['profiles'][a]);references+=1
            m=[sum(c['m'][b] for c in selected) for b in (0,1)];assert m==r['messages'][j];messages.append(m);cc.append([sorted(set().union(*(set(c['conditional_covers'][b]) for c in selected))) for b in (0,1)]);aggregate+=1
        epsilon=[m[0]-m[1] for m in messages];K=sum(m[0] for m in messages);L=sum(max(e-1,0) for e in epsilon);tau=K-L+r['unit_core_tau'];assert epsilon==r['epsilon'] and K==r['K'] and L==r['L'] and tau==r['tau'];q=newcases[key];assert q['K']==K and q['L']==L and q['tau']==tau
        rootC=r['core_cover'];union=sorted(set(rootC).union(*(set(cc[j][int(z in rootC)]) for j,z in enumerate(p['boundary']))));active=p['residual_edges']+[d['pair'] for m in p['attachment_maps'] if m['center'] in S for d in m['incident']];assert q['residual_cover']==union and valid(union,active,p['vertices']) and len(union)==tau
        lifted=sorted(set(union)|(set(T)-S));full=p['residual_edges']+[sorted([m['center'],*d['pair']]) for m in p['attachment_maps'] for d in m['incident']];assert q['full_cover']==lifted and valid(lifted,full,range(101)) and len(lifted)==tau+9-len(S);negative+=bool(L)
    ctl=next(r for r in data if r['kind']=='controls');best=optimum(clean(ctl['E0']));banned=optimum(clean([*ctl['E0'],ctl['D']]));assert best[0]==banned[0]==1 and list(best[2])==ctl['minimum_cover_union']==[0,1] and ctl['epsilon']==0 and not set(ctl['saved_cover'])&set(ctl['D']) and set(ctl['other_cover'])&set(ctl['D']) and valid(ctl['saved_cover'],ctl['E0'],[0,1]) and valid(ctl['other_cover'],ctl['E0'],[0,1]);assert optimum(((),)) is None and ctl['singleton_banned_infeasible']
    assert references==194560==summary['global_component_references'] and aggregate==184320==summary['aggregate_message_references'] and negative==1280 and baseline=={25:20,26:16,27:7,28:2}
    for name,value in [('local_activation_rows',rows),('forced_point_queries',queries),('degree_at_most_two_rows',low)]:assert summary[name]==value
    for name,counter in [('local_epsilon_histogram',eh),('E0_max_degree_histogram',dh),('component_size_histogram',sizes)]:assert summary[name]=={str(k):v for k,v in counter.items()}
    say(kind='summary',components=380,excluded_d2=10,local_activation_rows=rows,conditional_minima=2*rows,forced_point_queries=queries,optimal_family_vertex_states=optimum.cache_info().currsize,global_component_references=references,aggregate_message_references=aggregate,reconciled_global_cases=23040,negative_cases=negative,local_epsilon_histogram={str(k):v for k,v in eh.items()},E0_max_degree_histogram={str(k):v for k,v in dh.items()},full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='independent vertex optimal-family union and source reconciliation;not fresh whole-host lower bounds/human/formal approval')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_cover_unions_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
