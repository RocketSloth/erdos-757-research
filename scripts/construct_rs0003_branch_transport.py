#!/usr/bin/env python3
"""Construct structural automorphisms and fresh target branch/root covers."""
from pathlib import Path
from functools import cache
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_branch_transport.py';SYMBOLIC='audits/phase28-rs0003-symbolic-root/certificates.jsonl';ALL='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl'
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
def emit():
    src=[json.loads(s) for s in (ROOT/SYMBOLIC).read_bytes().splitlines()];base=src[0];branches={r['boundary']:r for r in src if r['kind']=='branch'};sourcecases={r['bits']:r for r in src if r['kind']=='case'};criterion=next(r for r in src if r['kind']=='zero_criterion');old=[json.loads(s) for s in (ROOT/ALL).read_bytes().splitlines()];ts={r['tid']:r for r in old if r['kind']=='maximum_T'};oldcases={(r['tid'],r['bits']):r for r in old if r['kind']=='case'};summaries={r['tid']:r for r in old if r['kind']=='T_summary'};targetids=sorted(tid for tid,r in summaries.items() if r['exchange_counterexample'] is not None);assert targetids==[5,6,7,8] and len(ts)==45 and len(oldcases)==23040 and ts[8]['T']==base['T'];T=base['T'];full=base['source_full_edges'];assert old[0]['full_edges']==full;fullindex={tuple(sorted(e)):i for i,e in enumerate(full)};degree=Counter(v for e in full for v in e);nodes=[25,26,27,28];connectors={v:tuple(c for c in nodes if any(v in e and c in e for e in full)) for v in [13,14,16,17,19,20]};assert len(set(connectors.values()))==6 and all(len(p)==2 for p in connectors.values());inverse={tuple(sorted(p)):v for v,p in connectors.items()};pendants={}
    for e in full:
        cc=set(e)&set(nodes);pp=set(e)&set(connectors)
        if len(cc)==len(pp)==1:pendants[next(iter(cc)),next(iter(pp))]=next(iter(set(e)-cc-pp))
    assert len(pendants)==12;completions={}
    for v in pendants.values():
        candidates=[sorted(set(e)-{v}) for e in full if v in e and all(degree[w]==1 for w in e if w!=v)];assert len(candidates)==1;completions[v]=candidates[0]
    perms={5:{25:28,26:27,27:26,28:25},6:{25:27,26:28,27:25,28:26},7:{25:26,26:25,27:28,28:27},8:{v:v for v in nodes}};maps={};totalcases=conditional=0;hists={};zero_total=0
    say(kind='setup',source_tid=8,source_T=T,targets=[dict(tid=i,T=ts[i]['T'],base_tau=ts[i]['base_tau']) for i in targetids],full_edges=full,root_vertices=base['root_vertices'],boundary=base['boundary'],root_support=base['root_support'],center_nodes=nodes,connector_pairs={str(v):list(p) for v,p in connectors.items()},pendants=[dict(center=c,connector=p,point=v,completion=completions[v]) for (c,p),v in sorted(pendants.items())],all_T_domain=45,all_T_cases=23040)
    for tid in targetids:
        P=perms[tid];pi=list(range(101))
        for v in nodes:pi[v]=P[v]
        for v,pair in connectors.items():pi[v]=inverse[tuple(sorted(P[c] for c in pair))]
        for (c,p),v in pendants.items():pi[v]=pendants[P[c],pi[p]]
        for v,ends in completions.items():
            for a,b in zip(ends,completions[pi[v]],strict=True):pi[a]=b
        assert sorted(pi)==list(range(101)) and all(pi[v]==v for v in base['root_vertices']) and {tuple(sorted(pi[v] for v in e)) for e in full}==set(fullindex);target=ts[tid];TT=target['T'];assert sorted(pi[t] for t in T)==TT and target['base_tau']==26;maps[tid]=pi;edge_map=[fullindex[tuple(sorted(pi[v] for v in e))] for e in full];res=target['residual_edges'];demands=[dict(center=a['center'],**q) for a in target['attachment_maps'] for q in a['incident']];source_res=ts[8]['residual_edges'];resindex={tuple(sorted(e)):i for i,e in enumerate(res)};resmap=[resindex[tuple(sorted(pi[v] for v in e))] for e in source_res];assert len(set(resmap))==len(res)==34
        pairmaps=[]
        for a in ts[8]['attachment_maps']:
            targeta=next(q for q in target['attachment_maps'] if q['center']==pi[a['center']]);byedge={q['edge_index']:q for q in targeta['incident']}
            for q in a['incident']:
                image=byedge[edge_map[q['edge_index']]];assert sorted(pi[v] for v in q['pair'])==image['pair'];pairmaps.append(dict(center=a['center'],target_center=pi[a['center']],edge_index=q['edge_index'],target_edge_index=image['edge_index'],pair=q['pair'],target_pair=image['pair']))
        bitperm=[TT.index(pi[t]) for t in T];assert bitperm==list(range(9));say(kind='map',tid=tid,point_map=pi,center_map={str(t):pi[t] for t in T},bit_permutation=bitperm,full_edge_map=edge_map,residual_edge_map=resmap,attachment_maps=pairmaps,root_fixed_pointwise=True)
        targetbranches={};hist=Counter();zero=[];targetparams=set()
        for v,sr in sorted(branches.items()):
            vv=sorted(pi[w] for w in sr['vertices']);es=[e for e in res if set(e)<=set(vv)];dd=[q for q in demands if set(q['pair'])<=set(vv)];assert clean(es)==clean([pi[w] for w in e] for e in sr['residual_edges']);assert len([e for e in [*es,*(q['pair'] for q in dd)] if v in e])==1;rows=[]
            for s in range(512):
                S={t for j,t in enumerate(T) if s>>j&1};S2={pi[t] for t in S};s2=sum(1<<TT.index(t) for t in S2);E=[*es,*(q['pair'] for q in dd if q['center'] in S2)];C0=cover(clean(set(e)-{v} for e in E));C1=cover(clean(e for e in E if v not in e));assert C0 is not None and C1 is not None;prior=sr['profiles'][s];m0,m1=len(C0),len(C1);assert (m0,m1)==(prior['m0'],prior['m1']);conditional+=2;rows.append(dict(source_bits=s,target_bits=s2,m0=m0,m1=m1,epsilon=m0-m1,cover0=C0,cover1_excluding_boundary=C1))
            polys={field:[dict(centers=sorted(pi[t] for t in term['centers']),coefficient=term['coefficient']) for term in terms] for field,terms in sr['polynomials'].items()};deps={field:sorted(pi[t] for t in values) for field,values in sr['dependencies'].items()};record=dict(kind='branch',tid=tid,boundary=v,vertices=vv,residual_edges=es,demands=dd,polynomials=polys,dependencies=deps,profiles=rows);targetbranches[v]=record;say(**record)
        for s in range(512):
            S={t for j,t in enumerate(T) if s>>j&1};S2={pi[t] for t in S};s2=sum(1<<TT.index(t) for t in S2);active=[*res,*(q['pair'] for q in demands if q['center'] in S2)];sourceactive=[*source_res,*(q['pair'] for a in ts[8]['attachment_maps'] if a['center'] in S for q in a['incident'])];assert clean(active)==clean([pi[v] for v in e] for e in sourceactive);a=sum(1<<j for j,t in enumerate(base['root_support']) if t in S2);Z={v for v in branches if targetbranches[v]['profiles'][s]['epsilon']};z=sum(1<<j for j,v in enumerate(base['boundary']) if v in Z);K=sum(targetbranches[v]['profiles'][s]['m0'] for v in branches);rootE=[*base['root_residual_edges'],*(e for j,t in enumerate(base['root_support']) if a>>j&1 for e in base['root_demands'][str(t)])];rootC=cover(clean(e for e in rootE if not set(e)&Z));assert rootC is not None;rho=len(rootC);C=set(rootC)|Z
            for v in branches:C.update(targetbranches[v]['profiles'][s]['cover1_excluding_boundary' if v in C else 'cover0'])
            tau=K+rho;oldcase=oldcases[tid,s2];srcase=sourcecases[s];mapped=sorted(pi[v] for v in srcase['residual_cover']);fullC=sorted(C|(set(TT)-S2));mappedfull=sorted(pi[v] for v in srcase['full_cover']);assert tau==len(C)==len(mapped)==srcase['tau']==oldcase['tau'] and all(set(e)&C for e in active) and all(set(e)&set(mapped) for e in active) and len(fullC)==len(mappedfull)==9-len(S2)+tau and all(set(e)&set(fullC) for e in full) and all(set(e)&set(mappedfull) for e in full);extra=tau-26;credit=len(S2)-extra;assert extra==oldcase['extra']==srcase['extra'] and credit==oldcase['credit']==srcase['credit'];hist[extra]+=1;totalcases+=1;targetparams.add((a,z))
            if not extra:zero.append(s2)
            say(kind='case',tid=tid,source_bits=s,target_bits=s2,activation=a,zero_mask=z,K=K,rho=rho,tau=tau,extra=extra,credit=credit,residual_cover=sorted(C),full_cover=fullC,mapped_source_residual_cover=mapped,mapped_source_full_cover=mappedfull)
        clauses=[sorted(pi[t] for t in C) for C in criterion['minimal_forbidden']];clausemasks=[sum(1<<TT.index(t) for t in C) for C in clauses];assert sorted(zero)==summaries[tid]['zero_masks'] and sorted(clausemasks)==summaries[tid]['minimal_costly_masks'] and all((oldcases[tid,s]['extra']==0)==(not any(s&b==b for b in clausemasks)) for s in range(512));maxzero=[sum(1<<TT.index(pi[T[j]]) for j in range(9) if s>>j&1) for s in criterion['maximal_zero_masks']];assert sorted(maxzero)==summaries[tid]['maximal_zero_masks'];zero_total+=len(zero);hists[tid]=dict(hist);say(kind='target_summary',tid=tid,cases=512,branch_conditional_minima=8192,base_tau=26,extra_histogram=dict(hist),zero_masks=sorted(zero),minimal_forbidden=clauses,maximal_zero_masks=sorted(maxzero),actual_parameter_pairs=len(targetparams),exchange=dict(I=[pi[7]],J=sorted([pi[5],pi[10]])),pairwise_failure=sorted(pi[t] for t in [5,10,17]),singleton29_extra=oldcases[tid,1<<TT.index(pi[29])]['extra'])
    table={}
    for a in targetids:
        for b in targetids:
            composed=[maps[a][maps[b][v]] for v in range(101)];c=next(i for i in targetids if maps[i]==composed);table[str((a,b))]=c
    say(kind='group',composition=table,identity_tid=8,scope='explicit Klein-four subgroup;not full automorphism-group enumeration')
    # Concrete branch substitutions, each checked against whole constraint minima.
    for name in ['common-offset','unequal-state-offsets','activation-dependent-offset','degree-two-common-offset','singleton-infeasible']:
        rows=[]
        for s in (0,1):
            core=[[0,1]]+([[1]] if s else []);oldE=[[0,2],[0,3]] if name=='degree-two-common-offset' else [[0]] if name=='singleton-infeasible' else [[0,2]];newE=[] if name=='unequal-state-offsets' else oldE+([[4,5]] if name=='degree-two-common-offset' else [[3,4]]) if name in ['common-offset','degree-two-common-offset'] else oldE+([[3,4]] if s else []) if name=='activation-dependent-offset' else oldE;messages=[]
            for E in [oldE,newE]:
                ban=cover(clean(set(e)-{0} for e in E));forced=cover(clean(e for e in E if 0 not in e));messages.append([None if ban is None else len(ban),len(forced)])
            C0=cover(clean([*core,*oldE]));C1=cover(clean([*core,*newE]));assert C0 is not None and C1 is not None;rows.append(dict(bits=s,core=core,old_edges=oldE,new_edges=newE,old_messages=messages[0],new_messages=messages[1],old_tau=len(C0),new_tau=len(C1),old_cover=C0,new_cover=C1))
        oldextra=rows[1]['old_tau']-rows[0]['old_tau'];newextra=rows[1]['new_tau']-rows[0]['new_tau']
        if name in ['common-offset','degree-two-common-offset']:assert oldextra==newextra==1 and all(r['new_tau']-r['old_tau']==1 for r in rows)
        if name=='unequal-state-offsets':assert oldextra==1 and newextra==0
        if name=='activation-dependent-offset':assert oldextra==1 and newextra==2
        if name=='singleton-infeasible':assert all(r['old_messages'][0] is None for r in rows)
        say(kind='control',name=name,cases=rows,old_extra=oldextra,new_extra=newextra)
    E=[[0,2],[1,2]];actual=cover(clean(E));naive=min(len(C)+sum(0 if v in C else 1 for v in [0,1]) for C in [set(),{0},{1},{0,1}]);assert len(actual)==1 and naive==2;say(kind='control',name='shared-exterior-rejection',E=E,actual_tau=1,cover=actual,invalid_independent_message_tau=2,shared_exterior=[2])
    assert totalcases==2048 and conditional==32768 and zero_total==288;say(kind='summary',targets=4,point_map_entries=404,full_edge_images=244,attachment_pair_images=108,global_cases=totalcases,branch_conditional_minima=conditional,zero_masks_total=zero_total,minimal_forbidden_total=44,group_compositions=16,controls=6,edge_cover_states=cover.cache_info().currsize,extra_histograms={str(t):hist for t,hist in hists.items()},full_tau=31,base_tau=26,maximumT=9,W=2821,full_ledger=5642,scope='four exact finite host transports and conditional common-message-offset theorem;not affine/arithmetic-extension/global recovery')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_branch_transport_io.py'))['run'](SELF,emit,{},'certificates')
