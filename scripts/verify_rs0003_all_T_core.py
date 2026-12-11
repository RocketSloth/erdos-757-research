#!/usr/bin/env python3
"""Independent maximum-center census, lowlink blocks and signed vertex branching."""
from pathlib import Path
from functools import cache
from collections import Counter
from itertools import product
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_all_T_core.py';SOURCE='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';CERT='audits/phase28-rs0003-all-T-core/certificates.jsonl';CERT_PIN='014bbf49dfb051ec03a9492781a1980d12882e9e12836c33fa9c14948124973c'
def say(**r):print(json.dumps(r,sort_keys=True))
def simplify(es):
    ss={tuple(sorted(set(e))) for e in es};return tuple(sorted(e for e in ss if not any(set(f)<set(e) for f in ss)))
def request(es,ws):
    es=simplify(es);used={v for e in es for v in e};return branch(es,tuple((v,w) for v,w in ws if v in used or w<0))
@cache
def branch(es,ws):
    if () in es:return None
    w=dict(ws)
    if not es:
        C=tuple(v for v in w if w[v]<0);return sum(w[v] for v in C),C
    forced={e[0] for e in es if len(e)==1}
    if forced:
        value=request([e for e in es if not set(e)&forced],[(v,c) for v,c in ws if v not in forced])
        if value is None:return None
        return value[0]+sum(w[v] for v in forced),tuple(sorted(set(value[1])|forced))
    freq=Counter(v for e in es for v in e);negative=[v for v in w if w[v]<0];v=min(negative) if negative else min(freq,key=lambda v:(w[v]>0,-freq[v],v));left=[(u,c) for u,c in ws if u!=v]
    take=request([e for e in es if v not in e],left);ban=request([tuple(u for u in e if u!=v) for e in es],left);choices=[]
    if take is not None:choices.append((take[0]+w[v],tuple(sorted((*take[1],v)))))
    if ban is not None:choices.append(ban)
    return min(choices,key=lambda r:(r[0],len(r[1]),r[1])) if choices else None
def unit(es):
    used=sorted({v for e in es for v in e});return request(es,[(v,1) for v in used])
def graph(V,es):
    adj={v:set() for v in V}
    for e in es:
        for v in e:adj[v]|=set(e)-{v}
    return adj
def parts(V,adj):
    todo=set(V);out=[]
    while todo:
        seen={min(todo)};front=list(seen)
        while front:
            v=front.pop();new=(adj[v]&V)-seen;seen|=new;front.extend(new)
        todo-=seen;out.append(seen)
    return out
def tarjan(adj):
    disc={};low={};clock=[0];stack=[];bags=[]
    def dfs(v,parent):
        disc[v]=low[v]=clock[0];clock[0]+=1
        for w in sorted(adj[v]):
            if w not in disc:
                stack.append((v,w));dfs(w,v);low[v]=min(low[v],low[w])
                if low[w]>=disc[v]:
                    B=set()
                    while True:
                        e=stack.pop();B.update(e)
                        if e==(v,w):break
                    bags.append(tuple(sorted(B)))
            elif w!=parent and disc[w]<disc[v]:stack.append((v,w));low[v]=min(low[v],disc[w])
    dfs(min(adj),None);assert len(disc)==len(adj) and not stack;return sorted(bags)
def valid(C,es,V):return len(C)==len(set(C)) and set(C)<=set(V) and all(set(e)&set(C) for e in es)
def emit():
    src=[json.loads(r) for r in (ROOT/SOURCE).read_bytes().splitlines()];data=[json.loads(r) for r in (ROOT/CERT).read_bytes().splitlines()];qs=[r for r in src if r['kind']=='maximum_T'];old={(r['tid'],r['bits']):r for r in src if r['kind']=='case'};full=src[0]['full_edges'];degree=Counter(v for e in full for v in e);d3=sorted(v for v,n in degree.items() if n==3);conflict=graph(d3,[sorted(set(e)&set(d3)) for e in full]);maxparts=[];enumerated=0
    for comp in parts(set(d3),conflict):
        V=sorted(comp);best=[];alpha=-1;enumerated+=1<<len(V)
        for mask in range(1<<len(V)):
            C={v for j,v in enumerate(V) if mask>>j&1}
            if any(conflict[v]&C for v in C):continue
            if len(C)>alpha:alpha=len(C);best=[C]
            elif len(C)==alpha:best.append(C)
        maxparts.append(best)
    allT={tuple(sorted(set().union(*pieces))) for pieces in product(*maxparts)};assert len(allT)==45 and {len(t) for t in allT}=={9} and allT=={tuple(q['T']) for q in qs}
    setups={r['tid']:r for r in data if r['kind']=='setup'};cases={(r['tid'],r['bits']):r for r in data if r['kind']=='case'};ts={r['tid']:r for r in data if r['kind']=='T_summary'};summary=data[-1]
    assert len(setups)==45 and len(cases)==23040 and set(cases)==set(old)
    rh=Counter();bh=Counter();dh=Counter();eh=Counter();basehist=Counter();binary=[];negativeT=[];negativecases=0;shapes=set();normalized_total=0;witness=[];savedzero=None
    for q in qs:
        tid=q['tid'];p=setups[tid];T=q['T'];V=set(q['vertices']);tagged=[(None,tuple(e)) for e in q['residual_edges']]+[(m['center'],tuple(d['pair'])) for m in q['attachment_maps'] for d in m['incident']];adj=graph(V,[e for c,e in tagged]);assert len(parts(V,adj))==1;bags=tarjan(adj);root=min(bags,key=lambda b:(-len(b),b));core=set(root);inside=[(c,e) for c,e in tagged if set(e)<=core];outside=[(c,e) for c,e in tagged if not set(e)<=core];B=sorted({v for c,e in outside for v in set(e)&core});A=sorted({c for c,e in inside if c is not None});branches={}
        multiplicity=Counter(v for b in bags for v in b);art={v for v,n in multiplicity.items() if n>1};tree={('b',i):{('v',v) for v in b if v in art} for i,b in enumerate(bags)};tree.update({('v',v):{('b',i) for i,b in enumerate(bags) if v in b} for v in art});assert len(parts(set(tree),tree))==1 and sum(map(len,tree.values()))==2*(len(tree)-1)
        assert art=={v for v in V if len(parts(V-{v},adj))>1} and all(sum(set(e)<=set(b) for b in bags)==1 for c,e in tagged)
        for z in B:
            seen={z};front=[z]
            while front:
                v=front.pop();new=set().union(*(set(e) for c,e in outside if v in e))-seen;assert not (new&core)-{z};seen|=new;front.extend(new)
            es=[(c,e) for c,e in outside if set(e)&seen];assert all(set(e)<=seen for c,e in es);branches[z]=(seen,es)
        assert sum(len(vv)-1 for vv,ee in branches.values())==92-len(core) and set().union(*(vv-core for vv,ee in branches.values()))==V-core and sum(len(ee) for vv,ee in branches.values())==len(outside)
        potential=[sum(z in e for c,e in branches[z][1]) for z in B];assert p['bags']==list(map(list,bags)) and p['root']==list(root) and p['boundary']==B and p['support']==A and p['potential_incidence']==potential and p['T']==T
        assert p['vertices']==q['vertices'] and p['residual_edges']==q['residual_edges'] and p['attachment_maps']==q['attachment_maps'] and p['root_constraints']==[dict(center=c,edge=list(e)) for c,e in inside]
        for j,z in enumerate(B):
            vv,ee=branches[z];r=p['branches'][j];assert r['boundary']==z and r['vertices']==sorted(vv-{z}) and Counter((r['center'],tuple(r['edge'])) for r in r['constraints'])==Counter(ee)
            assert r['components']==len(parts(vv-{z},adj))
        baseline=old[tid,0]['tau'];assert p['baseline']==baseline;basehist[baseline]+=1;rh[len(root)]+=1;bh[len(B)]+=1;dh.update(potential);shapes.add((root,tuple(inside)))
        if max(potential)<=1:binary.append(tid)
        localneg=0;hist=Counter();norm=set()
        for bits in range(512):
            r=cases[tid,bits];S={t for j,t in enumerate(T) if bits>>j&1};messages=[];inc=[]
            for j,z in enumerate(B):
                vv,ee=branches[z];es=[e for c,e in ee if c is None or c in S];inc.append(sum(z in e for e in es));a0=unit([set(e)-{z} for e in es]);a1=unit([e for e in es if z not in e]);assert a0 is not None and a1 is not None;m=[a0[0],a1[0]];messages.append(m);assert 0<=m[0]-m[1]<=inc[-1]
                for b,C in enumerate(r['conditional_covers'][j]):assert valid(C,es,vv) and (z in C)==bool(b) and len(C)==m[b]+b
            epsilon=[m[0]-m[1] for m in messages];K=sum(m[0] for m in messages);L=sum(max(e-1,0) for e in epsilon);weights={v:1 for v in core};weights.update({z:1-e for z,e in zip(B,epsilon,strict=True)});es=[e for c,e in inside if c is None or c in S];optimum=request(es,sorted(weights.items()));assert optimum is not None;g,indcover=optimum
            Z={z for z,e in zip(B,epsilon,strict=True) if e>=1};unweighted=unit([e for e in es if not set(e)&Z]);assert unweighted is not None and unweighted[0]-L==g
            a=sum(1<<j for j,t in enumerate(A) if t in S);tau=K+g;C=r['core_cover'];assert valid(C,es,core) and sum(weights[v] for v in C)==g and valid(indcover,es,core)
            assert r['messages']==messages and r['epsilon']==epsilon and r['K']==K and r['L']==L and r['g']==g and r['active_incidence']==inc and r['activation']==a and r['unit_core_tau']==unweighted[0] and r['tau']==tau==old[tid,bits]['tau']
            union=sorted(set(C).union(*(set(r['conditional_covers'][j][int(z in C)]) for j,z in enumerate(B))));active=[e for c,e in tagged if c is None or c in S];assert union==r['residual_cover'] and valid(union,active,V) and len(union)==tau
            lifted=sorted(set(union)|(set(T)-S));assert lifted==r['full_cover'] and valid(lifted,full,range(101)) and len(lifted)==tau+9-len(S) and r['extra']==tau-baseline and r['credit']==len(S)-(tau-baseline)
            hist[tau-baseline]+=1;norm.add((a,tuple(epsilon)));eh.update(epsilon)
            if L:localneg+=1;negativecases+=1
            if L and len(witness)<10:witness.append(r)
            say(kind='case_checked',tid=tid,bits=bits,K=K,L=L,g=g,tau=tau,negative_boundary_points=sum(e>=2 for e in epsilon))
        if localneg:negativeT.append(tid)
        assert ts[tid]['negative_cases']==localneg and ts[tid]['normalized_states']==len(norm) and ts[tid]['extra_histogram']=={str(k):v for k,v in hist.items()};normalized_total+=len(norm)
        if T==[5,7,10,14,17,20,22,25,29]:savedzero=hist[0];assert savedzero==72
        say(kind='T_checked',tid=tid,root_points=len(root),boundary=len(B),potential_incidence=potential,negative_cases=localneg,baseline=baseline)
    ctl=next(r for r in data if r['kind']=='controls')
    for r in ctl['cases']:
        U={0,1} if r['name']=='extra-ban' else {0};c0=unit([set(e)-U for e in r['edges']]);c1=unit([e for e in r['edges'] if 0 not in e]);m0=None if c0 is None else c0[0];m1=c1[0];assert r['m0']==m0 and r['m1']==m1 and r['epsilon']==(None if m0 is None else m0-m1)
    assert request([],[(0,-1)])==(-1,(0,)) and ctl['negative_empty_core_g']==-1 and unit([])[0]==ctl['unsigned_deletion_g']==0
    assert ctl['cases'][0]['epsilon']==2 and all(r['m0'] is None for r in ctl['cases'][1:]) and next(r for r in data if r['kind']=='negative_case_examples')['cases']==witness
    for key,counter in [('root_size_histogram',rh),('boundary_size_histogram',bh),('potential_incidence_histogram',dh),('actual_epsilon_histogram',eh),('baseline_histogram',basehist)]:assert summary[key]=={str(k):v for k,v in counter.items()}
    assert summary['negative_weight_cases']==negativecases and summary['negative_weight_T']==negativeT and summary['binary_topology_T']==binary and summary['root_constraint_shapes']==len(shapes) and summary['T_normalized_states']==normalized_total
    assert basehist=={25:20,26:16,27:7,28:2} and savedzero==72
    say(kind='summary',maximum_T=45,cases=23040,independent_set_states=enumerated,independent_weighted_vertex_states=branch.cache_info().currsize,root_constraint_shapes=len(shapes),negative_weight_T=negativeT,negative_weight_cases=negativecases,binary_topology_T=binary,root_size_histogram={str(k):v for k,v in rh.items()},potential_incidence_histogram={str(k):v for k,v in dh.items()},actual_epsilon_histogram={str(k):v for k,v in eh.items()},full_tau=31,maximum_centers=9,W=2821,full_ledger=5642,scope='independent full45-T inventory,lowlink/tree/ownership,unit exterior and direct signed weighted core verification;not human/formal approval')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_all_T_core_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
