#!/usr/bin/env python3
"""Exhaustive branch/component covers and Boolean finite-difference profiles."""
from pathlib import Path
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_double_incidence.py';PRIOR='audits/phase28-rs0003-all-T-core/certificates.jsonl';SOURCE='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl'
def say(**r):print(json.dumps(r,sort_keys=True))
def parts(V,es):
    adj={v:set() for v in V}
    for e in es:
        for v in set(e)&V:adj[v]|=(set(e)&V)-{v}
    todo=set(V);out=[]
    while todo:
        seen={min(todo)};front=list(seen)
        while front:
            v=front.pop();new=adj[v]-seen;seen|=new;front.extend(new)
        todo-=seen;out.append(seen)
    return out
def poly(values,support):
    c=list(values)
    for j in range(len(support)):
        for m in range(len(c)):
            if m>>j&1:c[m]-=c[m^(1<<j)]
    return [dict(centers=[v for j,v in enumerate(support) if m>>j&1],coefficient=x) for m,x in enumerate(c) if x]
def table(V,z,tagged):
    V=sorted(V);support=sorted({c for c,e in tagged if c is not None});best=[[None,None] for _ in range(1<<len(support))];res=[set(e) for c,e in tagged if c is None];dd={c:[set(e) for k,e in tagged if k==c] for c in support}
    for s in range(1<<len(V)):
        C={v for j,v in enumerate(V) if s>>j&1}
        if not all(C&e for e in res):continue
        can=sum(1<<j for j,c in enumerate(support) if all(C&e for e in dd[c]));a=can;b=int(z in C);candidate=(len(C)-b,tuple(sorted(C)))
        while True:
            if best[a][b] is None or candidate<best[a][b]:best[a][b]=candidate
            if not a:break
            a=(a-1)&can
    assert all(all(x is not None for x in row) for row in best)
    rows=[dict(activation=a,m=[r[0] for r in row],epsilon=row[0][0]-row[1][0],covers=[list(r[1]) for r in row]) for a,row in enumerate(best)]
    return dict(vertices=V,boundary=z,support=support,constraints=[dict(center=c,edge=e) for c,e in tagged],profiles=rows,polynomials={name:poly(values,support) for name,values in [('m0',[r['m'][0] for r in rows]),('m1',[r['m'][1] for r in rows]),('epsilon',[r['epsilon'] for r in rows])]},point_subsets=1<<len(V))
def emit():
    src=[json.loads(s) for s in (ROOT/SOURCE).read_bytes().splitlines()];prior=[json.loads(s) for s in (ROOT/PRIOR).read_bytes().splitlines()];setups=[r for r in prior if r['kind']=='setup'];qs={r['tid']:r for r in src if r['kind']=='maximum_T'};cases=[r for r in prior if r['kind']=='case'];original={(r['tid'],r['bits']):r for r in src if r['kind']=='case'};catalog={};subsets=component_subsets=profile_rows=component_rows=0;seeds=[];hist=Counter();sizehist=Counter();occurrences=[]
    for p in setups:
        q=qs[p['tid']];core=set(p['root']);tagged=[(None,tuple(e)) for e in q['residual_edges']]+[(m['center'],tuple(d['pair'])) for m in q['attachment_maps'] for d in m['incident']];outside=[(c,e) for c,e in tagged if not set(e)<=core];group={}
        for vv in parts(set(q['vertices'])-core,[e for c,e in outside]):
            ee=[(c,e) for c,e in outside if set(e)&vv];touch=set().union(*(set(e)&core for c,e in ee));assert len(touch)==1;z=touch.pop();group.setdefault(z,[]).append((vv,ee))
        for j,z in enumerate(p['boundary']):
            components=group[z];tag=[ce for vv,ee in components for ce in ee];d=sum(z in e for c,e in tag);assert d==p['potential_incidence'][j]
            if d!=2:continue
            V=set().union(*(vv for vv,ee in components))|{z};r=table(V,z,tag);r.update(kind='branch',tid=p['tid'],components=[table(vv|{z},z,ee) for vv,ee in components]);subsets+=r['point_subsets'];profile_rows+=len(r['profiles']);component_subsets+=sum(c['point_subsets'] for c in r['components']);component_rows+=sum(len(c['profiles']) for c in r['components']);sizehist[len(V)]+=1
            for a,row in enumerate(r['profiles']):
                S={v for k,v in enumerate(r['support']) if a>>k&1};terms=[c['profiles'][sum(1<<k for k,t in enumerate(c['support']) if t in S)] for c in r['components']];assert row['m']==[sum(t['m'][b] for t in terms) for b in (0,1)] and row['epsilon']==sum(t['epsilon'] for t in terms);hist[row['epsilon']]+=1
            if len(V)==6:
                residual=[set(e) for c,e in tag if c is None];assert len(residual)==1 and z in residual[0];x=next(c for c,e in tag if c is not None and z in e);y=next(c for c in r['support'] if c!=x);a=next(v for c,e in tag if c==x and z in e for v in e if v!=z);b=next(v for c,e in tag if c==y and a in e for v in e if v!=a);c=next(v for v in residual[0] if v not in (z,b));d=next(v for k,e in tag if k==y and c in e for v in e if v!=c);e=next(v for k,edge in tag if k==x and z not in edge for v in edge if v!=d);labels=dict(z=z,a=a,b=b,c=c,d=d,e=e);assert len(set(labels.values()))==6
                expected=[(None,tuple(sorted([z,b,c]))),(x,tuple(sorted([z,a]))),(x,tuple(sorted([d,e]))),(y,tuple(sorted([a,b]))),(y,tuple(sorted([c,d])))];assert Counter((k,tuple(sorted(edge))) for k,edge in tag)==Counter(expected)
                for row in r['profiles']:
                    S={v for k,v in enumerate(r['support']) if row['activation']>>k&1};xx=int(x in S);yy=int(y in S);assert row['m']==[1+2*xx+yy-xx*yy,xx+2*yy-xx*yy] and row['epsilon']==1+xx-yy
                r['seed_embedding']=dict(labels=labels,x=x,y=y);seeds.append([p['tid'],z])
            else:assert len(r['components'])==2 and max(row['epsilon'] for row in r['profiles'])<=1
            catalog[p['tid'],z]=r;occurrences.append([p['tid'],z]);say(**r)
    assert len(catalog)==30 and len(seeds)==10;reconciled=affected=negative=0;negativeT=set();basehist=Counter()
    for p in setups:
        if original[p['tid'],0]['bits']==0:basehist[original[p['tid'],0]['tau']]+=1
    for r in cases:
        p=setups[r['tid']];T=p['T'];S={t for j,t in enumerate(T) if r['bits']>>j&1};ms=list(r['messages'])
        for j,z in enumerate(p['boundary']):
            if (p['tid'],z) not in catalog:continue
            q=catalog[p['tid'],z];a=sum(1<<k for k,t in enumerate(q['support']) if t in S);row=q['profiles'][a];assert row['m']==ms[j] and row['epsilon']==r['epsilon'][j];ms[j]=row['m'];affected+=1
        eps=[m[0]-m[1] for m in ms];K=sum(m[0] for m in ms);L=sum(max(e-1,0) for e in eps);tau=K-L+r['unit_core_tau'];assert K==r['K'] and L==r['L'] and tau==r['tau']==original[r['tid'],r['bits']]['tau'];reconciled+=1
        if L:negative+=1;negativeT.add(r['tid'])
    assert reconciled==23040 and affected==15360 and negative==1280 and basehist=={25:20,26:16,27:7,28:2}
    say(kind='reconciliation',whole_cases=reconciled,affected_message_references=affected,negative_cases=negative,negative_T=sorted(negativeT),baseline_histogram={str(k):v for k,v in basehist.items()},scope='new branch tables substituted into pinned prior core/unit minima;not fresh independent whole-host minimization')
    say(kind='summary',occurrences=occurrences,branches=len(catalog),roots=len({t for t,z in catalog}),seed_embeddings=seeds,whole_branch_activation_rows=profile_rows,conditional_minima=2*profile_rows,whole_branch_point_subsets=subsets,component_activation_rows=component_rows,component_point_subsets=component_subsets,branch_size_histogram={str(k):v for k,v in sizehist.items()},local_epsilon_histogram={str(k):v for k,v in hist.items()},global_cases=reconciled,affected_message_references=affected,negative_cases=negative,full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='conditional six-point/component/Boolean identities plus complete finite30-occurrence profile audit;not arbitrary-host exhaustion')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_double_incidence_io.py'))['run'](SELF,emit,{},'certificates')
