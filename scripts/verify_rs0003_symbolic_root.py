#!/usr/bin/env python3
"""Raw weighted include/exclude covers, edge matchings and direct interpolation."""
from pathlib import Path
from functools import cache
from itertools import combinations,product
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_symbolic_root.py';SOURCE='audits/phase28-rs0003-envelope-tree-gluing/certificates.jsonl';CERT='audits/phase28-rs0003-symbolic-root/certificates.jsonl';CERT_PIN='e0aa87c08905adcd369fef247201691415704e8a19344c910afd1d0a2cec3908'
def say(**r):print(json.dumps(r,sort_keys=True))
@cache
def matching(J):
    if not J:return ()
    e=J[0];a=matching(J[1:]);b=tuple(sorted((e,*matching(tuple(f for f in J if not set(f)&set(e))))));return min((a,b),key=lambda M:(-len(M),M))
@cache
def search(E,A,Z):
    if not E:return 0,()
    if any(set(e)<=set(A) for e in E):return None
    degree=Counter(v for e in E for v in e if v not in A);v=min(degree,key=lambda v:(-degree[v],v));a=search(tuple(e for e in E if v not in e),A,Z);b=search(E,tuple(sorted((*A,v))),Z);choices=[]
    if a is not None:choices.append((a[0]+int(v not in Z),tuple(sorted((*a[1],v)))))
    if b is not None:choices.append(b)
    return min(choices) if choices else None
def raw(E,R=(),A=(),Z=()):
    if set(R)&set(A):return None
    r=search(tuple(sorted(tuple(sorted(set(e))) for e in E if not set(e)&set(R))),tuple(sorted(A)),tuple(sorted(Z)));return None if r is None else (sum(v not in Z for v in R)+r[0],tuple(sorted((*R,*r[1]))))
def subsets(V):
    for k in range(len(V)+1):yield from combinations(V,k)
def emit():
    data=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];setup=data[0];branches={r['boundary']:r for r in data if r['kind']=='branch'};families={r['fid']:r for r in data if r['kind']=='family'};parameters={(r['activation'],r['zero_mask']):r for r in data if r['kind']=='parameter'};cases={r['bits']:r for r in data if r['kind']=='case'};criterion=next(r for r in data if r['kind']=='zero_criterion');summary=data[-1];src=[json.loads(s) for s in (ROOT/SOURCE).read_bytes().splitlines()];old=src[0];oldcases={r['bits']:r for r in src if r['kind']=='case'};oldbags=[r for r in src if r['kind']=='bag'];root=oldbags[old['roots'][0]];V=root['vertices'];boundary=root['boundary'];support=root['support'];T=[5,7,10,14,17,20,22,25,29];full=old['full_edges'];res=[e for e in full if not set(e)&set(T)];demands=[dict(center=t,edge=e,edge_index=i,pair=sorted(v for v in e if v!=t)) for t in T for i,e in enumerate(full) if t in e];assert T==setup['T']==old['T'] and setup['root_vertices']==V and setup['boundary']==boundary and setup['root_support']==support and setup['root_residual_edges']==root['residual_edges']==[e for e in res if set(e)<=set(V)] and setup['root_demands']==root['demands'] and setup['source_full_edges']==full and setup['exterior_vertices']==sorted(set(old['vertices'])-set(V)) and set(branches)==set(boundary)
    bags=old['bags'];nb={int(v):ids for v,ids in old['articulation_bags'].items()};tree={('b',i):{('v',v) for v in B if v in nb} for i,B in enumerate(bags)};tree.update({('v',v):{('b',i) for i in ids} for v,ids in nb.items()});conditional=polyterms=0;exteriors=[]
    for v in boundary:
        seen={('v',v)};stack=list(seen)
        while stack:
            n=stack.pop();new=tree[n]-seen-{('b',old['roots'][0])};seen|=new;stack.extend(new)
        verts=sorted({w for typ,i in seen if typ=='b' for w in bags[i]});assert set(verts)&set(V)=={v};exteriors.append(set(verts)-{v});r=branches[v];es=[e for e in res if set(e)<=set(verts)];dd=[q for q in demands if set(q['pair'])<=set(verts)];potential=[*es,*(q['pair'] for q in dd)];assert r['vertices']==verts and r['residual_edges']==es and r['demands']==dd and r['potential_boundary_incidence']==sum(v in e for e in potential)==1 and r['structural_support']==sorted({q['center'] for q in dd});rows={q['bits']:q for q in r['profiles']};assert set(rows)==set(range(512)) and len(rows)==len(r['profiles'])
        for S in subsets(T):
            s=sum(1<<j for j,t in enumerate(T) if t in S);E=[*es,*(q['pair'] for q in dd if q['center'] in S)];ban=raw(E,A=(v,));force=raw(E,R=(v,));assert ban is not None and force is not None;m0,m1=ban[0],force[0]-1;q=rows[s];assert (q['m0'],q['m1'],q['epsilon'])==(m0,m1,m0-m1) and m0-m1 in (0,1) and [m0,m1]==oldcases[s]['incoming_messages'][str(v)];C0=q['cover0'];C1=q['cover1_excluding_boundary'];assert len(C0)==len(set(C0))==m0 and v not in C0 and set(C0)<=set(verts) and all(set(e)&set(C0) for e in E);assert len(C1)==len(set(C1))==m1 and v not in C1 and set(C1)<=set(verts) and all(set(e)&(set(C1)|{v}) for e in E);conditional+=2
        for field in ['m0','m1','epsilon']:
            coefficients={}
            for mask in range(512):
                ids=[j for j in range(9) if mask>>j&1];coefficient=sum((-1)**(len(ids)-len(B))*rows[sum(1<<j for j in B)][field] for B in subsets(ids))
                if coefficient:coefficients[tuple(t for j,t in enumerate(T) if mask>>j&1)]=coefficient
            terms=r['polynomials'][field];assert {tuple(q['centers']):q['coefficient'] for q in terms}==coefficients and len(terms)==len(coefficients);deps=sorted({v for monomial in coefficients for v in monomial});assert deps==r['dependencies'][field];actualdeps=[]
            for j,t in enumerate(T):
                flips=[s for s in range(512) if not s>>j&1 and rows[s][field]!=rows[s|(1<<j)][field]]
                if flips:actualdeps.append(t)
            assert actualdeps==deps;witnesses={q['center']:q for q in r['dependency_witnesses'][field]};assert set(witnesses)==set(deps)
            for t,q in witnesses.items():j=T.index(t);s=q['bits'];assert not s>>j&1 and q['values']==[rows[s][field],rows[s|(1<<j)][field]] and q['values'][0]!=q['values'][1]
            for s in range(512):assert sum(c for monomial,c in coefficients.items() if all(s>>T.index(t)&1 for t in monomial))==rows[s][field]
            polyterms+=len(terms)
        say(kind='branch_checked',boundary=v,points=len(verts),profiles=512,dependencies=r['dependencies'],polynomials=r['polynomials'])
    assert set.union(*exteriors)==set(old['vertices'])-set(V) and sum(map(len,exteriors))==len(set.union(*exteriors));unique=0;used=set();references=0
    assert set(families)==set(range(len(families))) and len({tuple(map(tuple,f['E'])) for f in families.values()})==len(families)
    for fid,f in sorted(families.items()):
        E=tuple(map(tuple,f['E']));assert E==tuple(sorted(set(E))) and all(e and e==tuple(sorted(set(e))) for e in E);degree=Counter(v for e in E for v in e);Q=sorted(v for v,d in degree.items() if d>=3);assert f['Q']==Q;J=tuple((i,j) for i in range(len(E)) for j in range(i+1,len(E)) if set(E[i])&set(E[j]));rows={tuple(c['F']):c for c in f['candidates']};assert len(rows)==len(f['candidates'])==2**len(Q);values=[];opt=raw(E);assert opt is not None
        for F in subsets(Q):
            c=rows[F];B=[i for i,e in enumerate(E) if set(e)&set(F)];Jd=tuple(e for e in J if not set(e)&set(B));M=tuple(map(tuple,c['matching']));flat=[v for e in M for v in e];nu=len(matching(Jd));value=len(F)+len(E)-len(B)-nu;C=c['cover'];assert len(M)==nu and len(flat)==len(set(flat)) and all(e in Jd for e in M) and c['B']==B and c['value']==value and set(F)<=set(C) and len(C)==len(set(C))<=value and all(set(e)&set(C) for e in E) and opt[0]<=value;values.append(value);unique+=1
        assert f['value']==min(values)==opt[0] and len(f['cover'])==len(set(f['cover']))==opt[0] and all(set(e)&set(f['cover']) for e in E)
    parameterused=set()
    for activated in subsets(support):
        a=sum(1<<j for j,t in enumerate(support) if t in activated);E=[*root['residual_edges'],*(e for t in activated for e in root['demands'][str(t)])]
        for Z in subsets(boundary):
            z=sum(1<<j for j,v in enumerate(boundary) if v in Z);p=parameters[a,z];parameterused.add((a,z));K=sorted({tuple(sorted(e)) for e in E if not set(e)&set(Z)});mapping=[-1 if set(e)&set(Z) else K.index(tuple(sorted(e))) for e in E];assert p['Z']==list(Z) and p['original_map']==mapping;f=families[p['fid']];used.add(f['fid']);assert f['E']==list(map(list,K));weighted=raw(E,Z=Z);assert weighted is not None and weighted[0]==p['rho']==f['value'];C=p['cover'];assert set(Z)<=set(C)<=set(V) and len(C)==len(set(C)) and len(set(C)-set(Z))==p['rho'] and all(set(e)&set(C) for e in E);references+=len(f['candidates']);say(kind='parameter_checked',activation=a,zero_mask=z,rho=p['rho'])
    assert parameterused==set(parameters) and len(parameters)==4096 and used==set(families);hist=Counter();extra={};actualparams=set();signatures=set();caseused=set()
    for S in subsets(T):
        s=sum(1<<j for j,t in enumerate(T) if t in S);r=cases[s];caseused.add(s);a=sum(1<<j for j,t in enumerate(support) if t in S);Z=tuple(v for v in boundary if branches[v]['profiles'][s]['m0']-branches[v]['profiles'][s]['m1']==1);z=sum(1<<j for j,v in enumerate(boundary) if v in Z);K=sum(branches[v]['profiles'][s]['m0'] for v in boundary);p=parameters[a,z];tau=K+p['rho'];assert r['activation']==a and r['zero_mask']==z and r['K']==K and r['rho']==p['rho'] and r['tau']==tau==oldcases[s]['tau'] and r['extra']==tau-26 and r['credit']==len(S)-(tau-26);C=r['residual_cover'];active=[*res,*(q['pair'] for q in demands if q['center'] in S)];assert len(C)==len(set(C))==tau and set(C)<=set(old['vertices']) and all(set(e)&set(C) for e in active);fullC=sorted(set(C)|(set(T)-set(S)));assert fullC==r['full_cover'] and len(fullC)==tau+9-len(S) and all(set(e)&set(fullC) for e in full);extra[s]=tau-26;hist[tau-26]+=1;actualparams.add((a,z));signatures.add((a,tuple(tuple(oldcases[s]['incoming_messages'][str(v)]) for v in boundary)))
    assert caseused==set(cases)==set(range(512));zero=sorted(s for s,v in extra.items() if v==0);minimal=[]
    for S in subsets(T):
        s=sum(1<<T.index(t) for t in S)
        if extra[s]>0 and all(extra[sum(1<<T.index(t) for t in U)]==0 for U in subsets(S) if len(U)<len(S)):minimal.append(s)
    minimal.sort();maximal=sorted(s for s in zero if not any(s!=t and s&t==s for t in zero));assert criterion['zero_masks']==zero and criterion['minimal_forbidden_masks']==minimal and criterion['minimal_forbidden']==[[t for j,t in enumerate(T) if s>>j&1] for s in minimal] and criterion['maximal_zero_masks']==maximal and len(zero)==72 and len(minimal)==11 and len(maximal)==11
    expected=[{29},{5,7},{7,10},{10,14},{17,20},*[{5,10,q} for q in (17,20)],*[{5,14,q} for q in (17,20)],*[{7,14,q} for q in (17,20)]];assert {frozenset(c) for c in criterion['minimal_forbidden']}==set(map(frozenset,expected))
    for s in range(512):
        assert (extra[s]==0)==(not any(s&b==b for b in minimal))
        for j in range(9):
            if not s>>j&1:assert extra[s]<=extra[s|(1<<j)]
    assert criterion['exchange']==dict(I=[7],J=[5,10],extra_I=extra[2],extra_J=extra[5],extra_augmentations=[extra[3],extra[6]]) and extra[2]==extra[5]==0 and extra[3]==extra[6]==1;assert criterion['pairwise_failure']==dict(S=[5,10,17],extra=extra[21],proper_pair_extras=[extra[s] for s in [5,17,20]]) and extra[21]==1 and all(extra[s]==0 for s in [5,17,20]);assert criterion['singleton29_extra']==extra[256]==2
    ctl=next(r for r in data if r['kind']=='controls')['cases'];assert len(ctl)==2
    for r in ctl:
        x=raw(r['E'],A=(0,));y=raw(r['E'],R=(0,));assert y is not None and r['m0']==(None if x is None else x[0]) and r['m1']==y[0]-1 and r['epsilon']==(None if x is None else x[0]-(y[0]-1))
    assert ctl[0]['epsilon']==2 and ctl[1]['m0'] is None and conditional==8192 and unique==summary['unique_candidates'] and references==summary['candidate_references'] and summary['extra_histogram']=={str(k):v for k,v in hist.items()} and summary['actual_parameter_pairs']==len(actualparams) and summary['actual_message_signatures']==len(signatures)==192;say(kind='summary',branches=8,branch_conditional_minima=conditional,polynomial_terms=polyterms,root_parameters=4096,actual_parameter_pairs=len(actualparams),unrealized_parameter_pairs=4096-len(actualparams),actual_message_signatures=len(signatures),global_masks=512,zero_masks=72,minimal_forbidden=11,maximal_zero=11,extra_histogram=dict(hist),canonical_families=len(families),unique_candidates=unique,candidate_references=references,matching_edge_states=matching.cache_info().currsize,raw_weighted_cover_states=search.cache_info().currsize,full_tau=31,base_tau=26,maximumT=9,W=2821,full_ledger=5642,scope='separate weighted raw-cover/matching/interpolation/zero-clause audit;not universal recovery/human/formal certification')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_symbolic_root_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
