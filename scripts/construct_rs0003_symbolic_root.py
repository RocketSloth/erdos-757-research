#!/usr/bin/env python3
"""Exact branch edge-covers, Mobius messages and zero-set matching envelopes."""
from pathlib import Path
from functools import cache
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_symbolic_root.py';SOURCE='audits/phase28-rs0003-envelope-tree-gluing/certificates.jsonl'
def say(**r):print(json.dumps(r,sort_keys=True))
def clean(E):return tuple(sorted(set(tuple(sorted(set(e))) for e in E)))
@cache
def cover(E):
    if not E:return ()
    if () in E:return None
    e=min(E,key=lambda e:(len(e),e));choices=[]
    for v in e:
        C=cover(tuple(f for f in E if v not in f))
        if C is not None:choices.append(tuple(sorted((v,*C))))
    return min(choices,key=lambda C:(len(C),C)) if choices else None
@cache
def matching(adj,s):
    if not s:return ()
    b=s&-s;i=b.bit_length()-1;t=s^b;choices=[matching(adj,t)];nn=adj[i]&t
    while nn:
        q=nn&-nn;nn-=q;j=q.bit_length()-1;choices.append(tuple(sorted(((i,j),*matching(adj,t^q)))))
    return min(choices,key=lambda M:(-len(M),M))
def components(V,adj):
    todo=set(V);out=[]
    while todo:
        seen={min(todo)};stack=list(seen)
        while stack:
            v=stack.pop();new=adj[v]-seen;seen|=new;stack.extend(new)
        todo-=seen;out.append(seen)
    return out
def polynomial(values,T):
    coefficients=list(values)
    for j in range(len(T)):
        for s in range(1<<len(T)):
            if s>>j&1:coefficients[s]-=coefficients[s^(1<<j)]
    return [dict(centers=[t for j,t in enumerate(T) if s>>j&1],coefficient=x) for s,x in enumerate(coefficients) if x]
def literal(v,x):
    if v==2:return 9+x[17]*x[20],8+x[17]+x[20]
    if v==4:return 2+x[7]*x[10]+x[29]-x[7]*x[10]*x[29],2+x[7]*x[10]
    if v==6:return 4+x[7],4
    if v==12:return 4+x[14],4
    if v in (11,23):return 1,1
    if v==37:return 1,0
    if v==98:return x[29],0
    raise AssertionError(v)
def emit():
    src=[json.loads(s) for s in (ROOT/SOURCE).read_bytes().splitlines()];setup=src[0];T=setup['T'];root=next(r for r in src if r['kind']=='bag' and r['id']==setup['roots'][0]);V=root['vertices'];boundary=root['boundary'];support=root['support'];prior={r['bits']:r for r in src if r['kind']=='case'};res=setup['residual_edges'];demands=[dict(center=a['center'],**q) for a in setup['attachment_maps'] for q in a['incident']];potential=[*res,*(q['pair'] for q in demands)];outside=set(setup['vertices'])-set(V);adj={v:set() for v in outside}
    for e in potential:
        ee=set(e)&outside
        for v in ee:adj[v].update(ee-{v})
    groups={v:set() for v in boundary}
    for C in components(outside,adj):
        neighbors={v for e in potential if set(e)&C for v in e if v in V};assert len(neighbors)==1;v=next(iter(neighbors));assert v in groups;groups[v]|=C
    assert all(groups.values()) and sum(map(len,groups.values()))==len(outside) and not any(groups[v]&groups[w] for v in boundary for w in boundary if v<w)
    say(kind='setup',T=T,root_vertices=V,boundary=boundary,root_support=support,root_residual_edges=root['residual_edges'],root_demands=root['demands'],exterior_vertices=sorted(outside),source_full_edges=setup['full_edges'],base_tau=26)
    branches={};conditional=0
    for v in boundary:
        vertices=sorted(groups[v]|{v});es=[e for e in res if set(e)<=set(vertices)];dd=[q for q in demands if set(q['pair'])<=set(vertices)];pot=[*es,*(q['pair'] for q in dd)];incident=[e for e in pot if v in e];assert len(incident)==1 and all(set(e)&set(V)=={v} if v in e else not set(e)&set(V) for e in pot);rows=[]
        for s in range(512):
            S={t for j,t in enumerate(T) if s>>j&1};E=[*es,*(q['pair'] for q in dd if q['center'] in S)];C0=cover(clean(set(e)-{v} for e in E));C1=cover(clean(e for e in E if v not in e));assert C0 is not None and C1 is not None and v not in C0 and v not in C1;m0,m1=len(C0),len(C1);assert m0-m1 in (0,1) and (m0,m1)==literal(v,{t:int(t in S) for t in T}) and [m0,m1]==prior[s]['incoming_messages'][str(v)]
            assert all(set(e)&set(C0) for e in E) and all(set(e)&(set(C1)|{v}) for e in E);rows.append(dict(bits=s,m0=m0,m1=m1,epsilon=m0-m1,cover0=C0,cover1_excluding_boundary=C1));conditional+=2
        polys={};dependencies={};witnesses={}
        for field in ['m0','m1','epsilon']:
            values=[r[field] for r in rows];polys[field]=polynomial(values,T);dependencies[field]=sorted({t for term in polys[field] for t in term['centers']});witnesses[field]=[]
            for j,t in enumerate(T):
                changes=[s for s in range(512) if not s>>j&1 and values[s]!=values[s|(1<<j)]];assert bool(changes)==(t in dependencies[field])
                if changes:
                    s=changes[0];witnesses[field].append(dict(center=t,bits=s,values=[values[s],values[s|(1<<j)]]))
        record=dict(kind='branch',boundary=v,vertices=vertices,residual_edges=es,demands=dd,potential_boundary_incidence=len(incident),structural_support=sorted({q['center'] for q in dd}),polynomials=polys,dependencies=dependencies,dependency_witnesses=witnesses,profiles=rows);branches[v]=record;say(**record)
    assert all(sum(set(e)<=set(groups[v]|{v}) for v in boundary)==1 for e in potential if not set(e)<=set(V))
    families={};refs=0;parameters={}
    def family(E):
        if E in families:return families[E]
        m=len(E);degree=Counter(v for e in E for v in e);Q=sorted(v for v,d in degree.items() if d>=3);adj=tuple(sum(1<<j for j,f in enumerate(E) if i!=j and set(e)&set(f)) for i,e in enumerate(E));rows=[]
        for s in range(1<<len(Q)):
            F={v for j,v in enumerate(Q) if s>>j&1};B=[i for i,e in enumerate(E) if set(e)&F];M=matching(adj,((1<<m)-1)^sum(1<<i for i in B));value=len(F)+m-len(B)-len(M);C=set(F);hit=set(B)
            for i,j in M:C.add(min(set(E[i])&set(E[j])));hit|={i,j}
            for i,e in enumerate(E):
                if i not in hit:C.add(min(e))
            assert len(C)<=value and all(set(e)&C for e in E);rows.append(dict(F=sorted(F),B=B,matching=M,value=value,cover=sorted(C)))
        best=min(rows,key=lambda r:(r['value'],r['F'],r['cover']));generic=cover(E);assert len(generic)==best['value']==len(best['cover']);f=dict(kind='family',fid=len(families),E=E,Q=Q,candidates=rows,value=best['value'],cover=best['cover']);families[E]=f;say(**f);return f
    for a in range(16):
        E=[*root['residual_edges'],*(e for j,t in enumerate(support) if a>>j&1 for e in root['demands'][str(t)])]
        for z in range(256):
            Z={v for j,v in enumerate(boundary) if z>>j&1};K=clean(e for e in E if not set(e)&Z);idx={e:i for i,e in enumerate(K)};mapping=[-1 if set(e)&Z else idx[tuple(sorted(e))] for e in E];f=family(K);C=sorted(Z|set(f['cover']));assert len(set(C)-Z)==f['value'] and all(set(e)&set(C) for e in E);r=dict(kind='parameter',activation=a,zero_mask=z,Z=sorted(Z),original_map=mapping,fid=f['fid'],rho=f['value'],cover=C);parameters[a,z]=r;refs+=len(f['candidates']);say(**r)
    hist=Counter();actual_parameters=set();signatures=set();zero=[];values={}
    for s in range(512):
        S={t for j,t in enumerate(T) if s>>j&1};a=sum(1<<j for j,t in enumerate(support) if t in S);Z={v for v in boundary if branches[v]['profiles'][s]['epsilon']};z=sum(1<<j for j,v in enumerate(boundary) if v in Z);K=sum(branches[v]['profiles'][s]['m0'] for v in boundary);assert K==22+int(17 in S)*int(20 in S)+int(14 in S)+int(7 in S)+int(7 in S)*int(10 in S)+2*int(29 in S)-int(7 in S)*int(10 in S)*int(29 in S);p=parameters[a,z];C=set(p['cover'])
        for v in boundary:C.update(branches[v]['profiles'][s]['cover1_excluding_boundary' if v in C else 'cover0'])
        tau=K+p['rho'];extra=tau-26;credit=len(S)-extra;fullC=sorted(C|(set(T)-S));E=[*res,*(q['pair'] for q in demands if q['center'] in S)];assert len(C)==tau==prior[s]['tau'] and all(set(e)&C for e in E) and len(fullC)==9-len(S)+tau and all(set(e)&set(fullC) for e in setup['full_edges']);hist[extra]+=1;values[s]=extra
        if extra==0:zero.append(s)
        actual_parameters.add((a,z));signatures.add((a,tuple(tuple(prior[s]['incoming_messages'][str(v)]) for v in boundary)));say(kind='case',bits=s,activation=a,zero_mask=z,K=K,rho=p['rho'],tau=tau,extra=extra,credit=credit,residual_cover=sorted(C),full_cover=fullC)
    bad=[s for s in range(512) if values[s]>0 and all(values[s^(1<<j)]==0 for j in range(9) if s>>j&1)];expected=[[29],[5,7],[7,10],[10,14],[17,20],*[[5,10,q] for q in [17,20]],*[[5,14,q] for q in [17,20]],*[[7,14,q] for q in [17,20]]];expected_masks=sorted(sum(1<<T.index(t) for t in C) for C in expected);assert bad==expected_masks
    for s in range(512):assert (values[s]==0)==(not any(s&b==b for b in bad))
    maximal=[s for s in zero if all(values[s|(1<<j)]>0 for j in range(9) if not s>>j&1)];say(kind='zero_criterion',minimal_forbidden=[[t for j,t in enumerate(T) if s>>j&1] for s in bad],minimal_forbidden_masks=bad,maximal_zero_masks=maximal,zero_masks=zero,exchange=dict(I=[7],J=[5,10],extra_I=values[2],extra_J=values[5],extra_augmentations=[values[3],values[6]]),pairwise_failure=dict(S=[5,10,17],extra=values[21],proper_pair_extras=[values[s] for s in [5,17,20]]),singleton29_extra=values[256]);assert len(zero)==72 and values[2]==values[5]==0 and values[3]==values[6]==values[21]==1 and values[256]==2
    # Auxiliary scope controls: two incidences and a forced singleton.
    ctl=[]
    for name,E in [('degree-two',[(0,1),(0,2)]),('singleton',[(0,)])]:
        c0=cover(clean(set(e)-{0} for e in E));c1=cover(clean(e for e in E if 0 not in e));ctl.append(dict(name=name,E=E,m0=None if c0 is None else len(c0),m1=len(c1),epsilon=None if c0 is None else len(c0)-len(c1)))
    assert ctl[0]['epsilon']==2 and ctl[1]['m0'] is None;say(kind='controls',cases=ctl)
    assert conditional==8192 and len(parameters)==4096 and len(prior)==512 and len(signatures)==192;say(kind='summary',branches=8,branch_conditional_minima=conditional,root_parameters=len(parameters),actual_parameter_pairs=len(actual_parameters),unrealized_parameter_pairs=4096-len(actual_parameters),actual_message_signatures=len(signatures),global_masks=512,zero_masks=len(zero),minimal_forbidden=len(bad),maximal_zero=len(maximal),extra_histogram=dict(hist),canonical_families=len(families),unique_candidates=sum(len(f['candidates']) for f in families.values()),candidate_references=refs,matching_vertex_states=matching.cache_info().currsize,edge_cover_states=cover.cache_info().currsize,full_tau=31,base_tau=26,maximumT=9,W=2821,full_ledger=5642,scope='conditional one-incidence normalization/literal symbolic messages and complete saved-root parameter census;not universal recovery/density')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_symbolic_root_io.py'))['run'](SELF,emit,{},'certificates')
