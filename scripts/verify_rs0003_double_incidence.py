#!/usr/bin/env python3
"""Independent boundary searches, vertex recursion and direct Boolean inversion."""
from pathlib import Path
from functools import cache
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_double_incidence.py';PRIOR='audits/phase28-rs0003-all-T-core/certificates.jsonl';SOURCE='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';CERT='audits/phase28-rs0003-double-incidence/certificates.jsonl';CERT_PIN='b20fcd33bf2207b68b94358cd561b77716bc4e64c2c3702a4072a265b2fb8c4a'
def say(**r):print(json.dumps(r,sort_keys=True))
def simplify(es):
    ss={tuple(sorted(set(e))) for e in es};return tuple(sorted(e for e in ss if not any(set(f)<set(e) for f in ss)))
@cache
def optimum(es):
    if not es:return ()
    if () in es:return None
    F={e[0] for e in es if len(e)==1}
    if F:
        C=optimum(simplify(e for e in es if not set(e)&F));return None if C is None else tuple(sorted(set(C)|F))
    freq=Counter(v for e in es for v in e);v=min(freq,key=lambda w:(-freq[w],w));take=optimum(simplify(e for e in es if v not in e));ban=optimum(simplify(set(e)-{v} for e in es));choices=[]
    if take is not None:choices.append(tuple(sorted((*take,v))))
    if ban is not None:choices.append(ban)
    return min(choices,key=lambda C:(len(C),C)) if choices else None
def direct_coeff(values,support):
    result=[]
    for mask in range(len(values)):
        value=0;sub=mask
        while True:
            value+=(-1)**((mask^sub).bit_count())*values[sub]
            if not sub:break
            sub=(sub-1)&mask
        if value:result.append(dict(centers=[v for j,v in enumerate(support) if mask>>j&1],coefficient=value))
    return result
def valid(C,es,V):return len(C)==len(set(C)) and set(C)<=set(V) and all(set(e)&set(C) for e in es)
def parts(V,es):
    adj={v:set() for v in V}
    for e in es:
        for v in set(e)&V:adj[v]|=(set(e)&V)-{v}
    todo=set(V);out=[]
    while todo:
        C={min(todo)};front=list(C)
        while front:
            v=front.pop();new=adj[v]-C;C|=new;front.extend(new)
        todo-=C;out.append(C)
    return out
def check_table(r,V,z,tagged):
    support=sorted({c for c,e in tagged if c is not None});assert r['vertices']==sorted(V) and r['boundary']==z and r['support']==support and Counter((d['center'],tuple(sorted(d['edge']))) for d in r['constraints'])==Counter((c,tuple(sorted(e))) for c,e in tagged)
    assert len(r['profiles'])==1<<len(support);values={'m0':[],'m1':[],'epsilon':[]}
    for a,row in enumerate(r['profiles']):
        S={v for j,v in enumerate(support) if a>>j&1};es=[e for c,e in tagged if c is None or c in S];c0=optimum(simplify(set(e)-{z} for e in es));c1=optimum(simplify(e for e in es if z not in e));assert c0 is not None and c1 is not None;m=[len(c0),len(c1)];assert row['activation']==a and row['m']==m and row['epsilon']==m[0]-m[1]
        for b,C in enumerate(row['covers']):assert valid(C,es,V) and (z in C)==bool(b) and len(C)==m[b]+b
        for name,value in [('m0',m[0]),('m1',m[1]),('epsilon',m[0]-m[1])]:values[name].append(value)
    for name,vv in values.items():
        coeff=direct_coeff(vv,support);assert r['polynomials'][name]==coeff
        for a,expected in enumerate(vv):
            S={v for j,v in enumerate(support) if a>>j&1};assert sum(t['coefficient'] for t in coeff if set(t['centers'])<=S)==expected
    assert r['point_subsets']==1<<len(V)
    return len(r['profiles'])
def emit():
    src=[json.loads(s) for s in (ROOT/SOURCE).read_bytes().splitlines()];prior=[json.loads(s) for s in (ROOT/PRIOR).read_bytes().splitlines()];data=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];qs={r['tid']:r for r in src if r['kind']=='maximum_T'};setups={r['tid']:r for r in prior if r['kind']=='setup'};cases=[r for r in prior if r['kind']=='case'];old={(r['tid'],r['bits']):r for r in src if r['kind']=='case'};rows=[r for r in data if r['kind']=='branch'];catalog={(r['tid'],r['boundary']):r for r in rows};summary=data[-1];expected=[];seeds=[];checked=componentrows=subsets=componentsubsets=0;eh=Counter();sizes=Counter();no_joint=0
    for tid,p in setups.items():
        q=qs[tid];core=set(p['root']);tagged=[(None,tuple(e)) for e in q['residual_edges']]+[(m['center'],tuple(d['pair'])) for m in q['attachment_maps'] for d in m['incident']];outside=[(c,e) for c,e in tagged if not set(e)<=core]
        for j,z in enumerate(p['boundary']):
            seen={z};front=[z]
            while front:
                v=front.pop();new=set().union(*(set(e) for c,e in outside if v in e))-seen;assert not (new&core)-{z};seen|=new;front.extend(new)
            tag=[(c,e) for c,e in outside if set(e)&seen];assert all(set(e)<=seen for c,e in tag);d=sum(z in e for c,e in tag);assert d==p['potential_incidence'][j]
            if d!=2:continue
            expected.append([tid,z]);r=catalog[tid,z];checked+=check_table(r,seen,z,tag);subsets+=r['point_subsets'];sizes[len(seen)]+=1
            cs=parts(seen-{z},[e for c,e in tag]);assert len(cs)==len(r['components'])
            for V,c in zip(cs,r['components'],strict=True):
                tagged_component=[(a,e) for a,e in tag if set(e)&V];componentrows+=check_table(c,V|{z},z,tagged_component);componentsubsets+=c['point_subsets']
            for row in r['profiles']:
                S={v for k,v in enumerate(r['support']) if row['activation']>>k&1};terms=[c['profiles'][sum(1<<k for k,t in enumerate(c['support']) if t in S)] for c in r['components']];assert row['m']==[sum(t['m'][b] for t in terms) for b in (0,1)] and row['epsilon']==sum(t['epsilon'] for t in terms);eh[row['epsilon']]+=1
                if len(cs)==2:assert all(t['epsilon'] in (0,1) for t in terms) and not all(t['epsilon']==1 for t in terms);no_joint+=1
            if len(seen)==6:
                emb=r['seed_embedding'];z0,a,b,c,d0,e=[emb['labels'][name] for name in ['z','a','b','c','d','e']];x,y=emb['x'],emb['y'];assert z0==z and len({z,a,b,c,d0,e})==6
                variant=emb['variant'];assert variant in ('A','B');res=(z,b,c) if variant=='A' else (z,d0,e);pair=(d0,e) if variant=='A' else (b,c)
                canonical=[(None,tuple(sorted(res))),(x,tuple(sorted((z,a)))),(x,tuple(sorted(pair))),(y,tuple(sorted((a,b)))),(y,tuple(sorted((c,d0))))];assert Counter((k,tuple(sorted(edge))) for k,edge in tag)==Counter(canonical)
                a0=next(v for k,edge in tag if k==x and z in edge for v in edge if v!=z);b0=next(v for k,edge in tag if k==y and a0 in edge for v in edge if v!=a0);residual=next(set(edge) for k,edge in tag if k is None);assert (b0 in residual)==(variant=='A')
                for row in r['profiles']:
                    S={v for k,v in enumerate(r['support']) if row['activation']>>k&1};xx=int(x in S);yy=int(y in S);assert row['m']==[1+2*xx+yy-xx*yy,xx+2*yy-xx*yy] and row['epsilon']==1+xx-yy
                seeds.append([tid,z])
            else:assert 'seed_embedding' not in r and len(cs)==2 and max(row['epsilon'] for row in r['profiles'])<=1
            say(kind='branch_checked',tid=tid,boundary=z,points=len(seen),components=len(cs),support=r['support'],rows=len(r['profiles']),epsilon_polynomial=r['polynomials']['epsilon'])
    assert len(catalog)==len(expected)==30 and len(set(t for t,z in catalog))==20 and len(seeds)==10
    references=reconciled=negative=0;negativeT=set();basehist=Counter()
    for tid,p in setups.items():basehist[old[tid,0]['tau']]+=1
    for r in cases:
        tid=r['tid'];p=setups[tid];T=p['T'];S={t for j,t in enumerate(T) if r['bits']>>j&1};messages=[]
        for j,z in enumerate(p['boundary']):
            if (tid,z) in catalog:
                q=catalog[tid,z];a=sum(1<<k for k,t in enumerate(q['support']) if t in S);m=q['profiles'][a]['m'];assert m==r['messages'][j];references+=1
            else:m=r['messages'][j]
            messages.append(m)
        epsilon=[m[0]-m[1] for m in messages];K=sum(m[0] for m in messages);L=sum(max(e-1,0) for e in epsilon);tau=K-L+r['unit_core_tau'];assert epsilon==r['epsilon'] and K==r['K'] and L==r['L'] and tau==r['tau']==old[tid,r['bits']]['tau'];reconciled+=1
        active=qs[tid]['residual_edges']+[d['pair'] for m in qs[tid]['attachment_maps'] if m['center'] in S for d in m['incident']];C=r['residual_cover'];assert valid(C,active,p['vertices']) and len(C)==tau;lift=sorted(set(C)|(set(T)-S));assert lift==r['full_cover'] and valid(lift,src[0]['full_edges'],range(101)) and len(lift)==tau+9-len(S)
        if L:assert L==1;negative+=1;negativeT.add(tid)
    recon=next(r for r in data if r['kind']=='reconciliation');assert recon['whole_cases']==reconciled==23040 and recon['affected_message_references']==references==15360 and recon['negative_cases']==negative==1280 and recon['negative_T']==sorted(negativeT) and basehist=={25:20,26:16,27:7,28:2}
    assert summary['occurrences']==expected and summary['seed_embeddings']==seeds and summary['whole_branch_activation_rows']==checked and summary['conditional_minima']==2*checked and summary['whole_branch_point_subsets']==subsets and summary['component_activation_rows']==componentrows and summary['component_point_subsets']==componentsubsets and summary['local_epsilon_histogram']=={str(k):v for k,v in eh.items()} and summary['branch_size_histogram']=={str(k):v for k,v in sizes.items()}
    say(kind='summary',branches=30,roots=20,seed_embeddings=10,checked_activation_rows=checked,conditional_minima=2*checked,checked_component_rows=componentrows,vertex_states=optimum.cache_info().currsize,no_joint_component_saving_states=no_joint,affected_global_references=references,reconciled_global_cases=reconciled,negative_cases=negative,local_epsilon_histogram={str(k):v for k,v in eh.items()},full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='independent boundary/vertex/direct Boolean inversion and exact seed embeddings;global reconciliation uses pinned prior unit minima,not fresh whole-host lower bounds')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_double_incidence_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
