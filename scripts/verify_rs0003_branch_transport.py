#!/usr/bin/env python3
"""Independent incidence-image checks, target partitions and weighted raw covers."""
from pathlib import Path
from functools import cache
from itertools import combinations
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_branch_transport.py';SYMBOLIC='audits/phase28-rs0003-symbolic-root/certificates.jsonl';ALL='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';CERT='audits/phase28-rs0003-branch-transport/certificates.jsonl';CERT_PIN='a403aab2063005f865471423984ea4a8581253a60010485c96b9286d95779eb5'
def say(**r):print(json.dumps(r,sort_keys=True))
@cache
def search(E,A,Z):
    if not E:return 0,()
    if any(set(e)<=set(A) for e in E):return None
    freq=Counter(v for e in E for v in e if v not in A);v=min(freq,key=lambda v:(-freq[v],v));a=search(tuple(e for e in E if v not in e),A,Z);b=search(E,tuple(sorted((*A,v))),Z);choices=[]
    if a is not None:choices.append((a[0]+int(v not in Z),tuple(sorted((*a[1],v)))))
    if b is not None:choices.append(b)
    return min(choices) if choices else None
def raw(E,R=(),A=(),Z=()):
    if set(R)&set(A):return None
    x=search(tuple(sorted(tuple(sorted(set(e))) for e in E if not set(e)&set(R))),tuple(sorted(A)),tuple(sorted(Z)));return None if x is None else (sum(v not in Z for v in R)+x[0],tuple(sorted((*R,*x[1]))))
def subsets(V):
    for k in range(len(V)+1):yield from combinations(V,k)
def canonical(E):return {frozenset(e) for e in E}
def emit():
    data=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];setup=data[0];maps={r['tid']:r for r in data if r['kind']=='map'};newbranches={(r['tid'],r['boundary']):r for r in data if r['kind']=='branch'};cases={(r['tid'],r['source_bits']):r for r in data if r['kind']=='case'};targets={r['tid']:r for r in data if r['kind']=='target_summary'};summary=data[-1];src=[json.loads(s) for s in (ROOT/SYMBOLIC).read_bytes().splitlines()];base=src[0];branches={r['boundary']:r for r in src if r['kind']=='branch'};sourcecases={r['bits']:r for r in src if r['kind']=='case'};criterion=next(r for r in src if r['kind']=='zero_criterion');old=[json.loads(s) for s in (ROOT/ALL).read_bytes().splitlines()];ts={r['tid']:r for r in old if r['kind']=='maximum_T'};oldcases={(r['tid'],r['bits']):r for r in old if r['kind']=='case'};oldsummaries={r['tid']:r for r in old if r['kind']=='T_summary'};ids=sorted(tid for tid,r in oldsummaries.items() if r['exchange_counterexample'] is not None);assert ids==[5,6,7,8] and set(maps)==set(targets)==set(ids) and len(ts)==45 and len(oldcases)==23040;full=base['source_full_edges'];T=base['T'];rootV=base['root_vertices'];boundary=base['boundary'];assert setup['source_tid']==8 and setup['source_T']==T and setup['full_edges']==full==old[0]['full_edges'] and setup['root_vertices']==rootV and setup['boundary']==boundary and setup['root_support']==base['root_support'];conditional=checked=polyterms=0;usedcases=set();usedbranches=set();allhist={};zero_total=0
    prescribed={5:[28,27,26,25],6:[27,28,25,26],7:[26,25,28,27],8:[25,26,27,28]};nodes=[25,26,27,28];connectors=[13,14,16,17,19,20];degrees=Counter(v for e in full for v in e);pairs={v:tuple(c for c in nodes if any(v in e and c in e for e in full)) for v in connectors};assert setup['connector_pairs']=={str(v):list(p) for v,p in pairs.items()};pendants=[]
    for e in full:
        cc=set(e)&set(nodes);pp=set(e)&set(connectors)
        if len(cc)==len(pp)==1:
            leaf=next(v for v in e if v not in cc|pp);ends=next(sorted(v for v in f if v!=leaf) for f in full if leaf in f and all(degrees[v]==1 for v in f if v!=leaf));pendants.append(dict(center=next(iter(cc)),connector=next(iter(pp)),point=leaf,completion=ends))
    assert sorted(pendants,key=lambda p:(p['center'],p['connector']))==setup['pendants'] and len(pendants)==12
    for tid in ids:
        r=maps[tid];pi=r['point_map'];assert len(pi)==101 and set(pi)==set(range(101)) and [pi[v] for v in nodes]==prescribed[tid] and all(pi[v]==v for v in rootV) and r['root_fixed_pointwise'];target=ts[tid];TT=target['T'];assert sorted(pi[t] for t in T)==TT and setup['targets'][ids.index(tid)]==dict(tid=tid,T=TT,base_tau=target['base_tau']);assert r['center_map']=={str(t):pi[t] for t in T} and r['bit_permutation']==[TT.index(pi[t]) for t in T]
        for v in connectors:assert tuple(sorted(pi[c] for c in pairs[v]))==pairs[pi[v]]
        fullimages=[]
        for i,e in enumerate(full):
            image=frozenset(pi[v] for v in e);indices=[j for j,f in enumerate(full) if frozenset(f)==image];assert len(indices)==1 and indices[0]==r['full_edge_map'][i];fullimages.append(indices[0])
        assert set(fullimages)==set(range(61));source_res=ts[8]['residual_edges'];res=target['residual_edges'];assert canonical([pi[v] for v in e] for e in source_res)==canonical(res)
        for i,e in enumerate(source_res):assert frozenset(pi[v] for v in e)==frozenset(res[r['residual_edge_map'][i]])
        demands=[dict(center=a['center'],**q) for a in target['attachment_maps'] for q in a['incident']];source_demands=[dict(center=a['center'],**q) for a in ts[8]['attachment_maps'] for q in a['incident']];assert len(r['attachment_maps'])==27
        for q,a in zip(r['attachment_maps'],source_demands,strict=True):
            targeta=next(b for b in demands if b['center']==pi[a['center']] and b['edge_index']==fullimages[a['edge_index']]);assert q==dict(center=a['center'],target_center=pi[a['center']],edge_index=a['edge_index'],target_edge_index=targeta['edge_index'],pair=a['pair'],target_pair=targeta['pair']) and sorted(pi[v] for v in a['pair'])==targeta['pair']
        outside=set(target['vertices'])-set(rootV);potential=[*res,*(q['pair'] for q in demands)];adj={v:set() for v in outside}
        for e in potential:
            ee=set(e)&outside
            for v in ee:adj[v].update(ee-{v})
        todo=set(outside);partition={v:set() for v in boundary}
        while todo:
            seen={min(todo)};stack=list(seen)
            while stack:
                v=stack.pop()
                for w in sorted(adj[v]):
                    if w not in seen:seen.add(w);stack.append(w)
            todo-=seen;neighbors={v for e in potential if set(e)&seen for v in e if v in rootV};assert len(neighbors)==1;partition[next(iter(neighbors))]|=seen
        for v in boundary:
            q=newbranches[tid,v];usedbranches.add((tid,v));vv=sorted(partition[v]|{v});es=[e for e in res if set(e)<=set(vv)];dd=[a for a in demands if set(a['pair'])<=set(vv)];sr=branches[v];assert vv==q['vertices']==sorted(pi[w] for w in sr['vertices']) and q['residual_edges']==es and q['demands']==dd and sum(v in e for e in [*es,*(a['pair'] for a in dd)])==1;rows={a['source_bits']:a for a in q['profiles']};assert set(rows)==set(range(512)) and len(rows)==len(q['profiles'])
            for S in subsets(T):
                s=sum(1<<T.index(t) for t in S);S2={pi[t] for t in S};s2=sum(1<<TT.index(t) for t in S2);E=[*es,*(a['pair'] for a in dd if a['center'] in S2)];ban=raw(E,A=(v,));forced=raw(E,R=(v,));assert ban is not None and forced is not None;a=rows[s];m0,m1=ban[0],forced[0]-1;assert a['target_bits']==s2 and (a['m0'],a['m1'],a['epsilon'])==(m0,m1,m0-m1) and (m0,m1)==(sr['profiles'][s]['m0'],sr['profiles'][s]['m1']);C0=a['cover0'];C1=a['cover1_excluding_boundary'];assert len(C0)==len(set(C0))==m0 and v not in C0 and set(C0)<=set(vv) and all(set(e)&set(C0) for e in E);assert len(C1)==len(set(C1))==m1 and v not in C1 and set(C1)<=set(vv) and all(set(e)&(set(C1)|{v}) for e in E);conditional+=2
                for field in ['m0','m1','epsilon']:assert sum(term['coefficient'] for term in q['polynomials'][field] if set(term['centers'])<=S2)==a[field]
            for field,terms in sr['polynomials'].items():assert q['polynomials'][field]==[dict(centers=sorted(pi[t] for t in term['centers']),coefficient=term['coefficient']) for term in terms] and q['dependencies'][field]==sorted(pi[t] for t in sr['dependencies'][field]);polyterms+=len(terms)
            say(kind='branch_checked',tid=tid,boundary=v,profiles=512)
        hist=Counter();zero=[];param=set()
        for S in subsets(T):
            s=sum(1<<T.index(t) for t in S);S2={pi[t] for t in S};s2=sum(1<<TT.index(t) for t in S2);r=cases[tid,s];usedcases.add((tid,s));assert r['target_bits']==s2;active=[*res,*(q['pair'] for q in demands if q['center'] in S2)];sourceactive=[*source_res,*(q['pair'] for q in source_demands if q['center'] in S)];assert canonical(active)==canonical([pi[v] for v in e] for e in sourceactive);a=sum(1<<j for j,t in enumerate(base['root_support']) if t in S2);Z={v for v in boundary if newbranches[tid,v]['profiles'][s]['epsilon']};z=sum(1<<j for j,v in enumerate(boundary) if v in Z);K=sum(newbranches[tid,v]['profiles'][s]['m0'] for v in boundary);rootE=[*base['root_residual_edges'],*(e for t in base['root_support'] if t in S2 for e in base['root_demands'][str(t)])];rootopt=raw(rootE,Z=tuple(Z));assert rootopt is not None;rho=rootopt[0];tau=K+rho;oldcase=oldcases[tid,s2];srcase=sourcecases[s];assert r['activation']==a and r['zero_mask']==z and r['K']==K and r['rho']==rho and r['tau']==tau==oldcase['tau']==srcase['tau'] and r['extra']==tau-26==oldcase['extra']==srcase['extra'] and r['credit']==len(S2)-(tau-26)==oldcase['credit']==srcase['credit']
            for field in ['residual_cover','mapped_source_residual_cover']:
                C=r[field];assert len(C)==len(set(C))==tau and set(C)<=set(target['vertices']) and all(set(e)&set(C) for e in active)
            assert r['mapped_source_residual_cover']==sorted(pi[v] for v in srcase['residual_cover']) and r['mapped_source_full_cover']==sorted(pi[v] for v in srcase['full_cover'])
            for field in ['full_cover','mapped_source_full_cover']:
                C=r[field];assert len(C)==len(set(C))==9-len(S2)+tau and all(set(e)&set(C) for e in full)
            assert r['full_cover']==sorted(set(r['residual_cover'])|(set(TT)-S2));hist[tau-26]+=1;checked+=1;param.add((a,z))
            if tau==26:zero.append(s2)
        tr=targets[tid];clauses=[sorted(pi[t] for t in C) for C in criterion['minimal_forbidden']];masks=[sum(1<<TT.index(t) for t in C) for C in clauses];maxzero=sorted(sum(1<<TT.index(pi[T[j]]) for j in range(9) if s>>j&1) for s in criterion['maximal_zero_masks']);assert tr['zero_masks']==sorted(zero)==oldsummaries[tid]['zero_masks'] and tr['minimal_forbidden']==clauses and sorted(masks)==oldsummaries[tid]['minimal_costly_masks'] and tr['maximal_zero_masks']==maxzero==oldsummaries[tid]['maximal_zero_masks'] and tr['actual_parameter_pairs']==len(param)==128 and tr['extra_histogram']=={str(k):v for k,v in hist.items()};assert tr['exchange']==dict(I=[pi[7]],J=sorted([pi[5],pi[10]])) and tr['pairwise_failure']==sorted(pi[t] for t in [5,10,17]) and tr['singleton29_extra']==2
        for s in range(512):assert (oldcases[tid,s]['extra']==0)==(not any(s&b==b for b in masks))
        assert len(zero)==72 and len(clauses)==len(maxzero)==11;zero_total+=len(zero);allhist[str(tid)]={str(k):v for k,v in hist.items()};say(kind='target_checked',tid=tid,cases=512,zero_masks=72,clauses=11,base_tau=26)
    group=next(r for r in data if r['kind']=='group');assert group['identity_tid']==8 and len(group['composition'])==16
    for a in ids:
        for b in ids:
            c=group['composition'][str((a,b))];assert c in ids and all(maps[c]['point_map'][v]==maps[a]['point_map'][maps[b]['point_map'][v]] for v in range(101))
    controls=[r for r in data if r['kind']=='control'];assert len(controls)==6
    for r in controls:
        if r['name']=='shared-exterior-rejection':
            value=raw(r['E']);assert value is not None and r['actual_tau']==value[0]==1 and r['invalid_independent_message_tau']==2 and r['shared_exterior']==[2];continue
        assert len(r['cases'])==2
        for q in r['cases']:
            for prefix in ['old','new']:
                E=q[prefix+'_edges'];ban=raw(E,A=(0,));force=raw(E,R=(0,));assert force is not None and q[prefix+'_messages']==[None if ban is None else ban[0],force[0]-1];whole=[*q['core'],*E];vertices=sorted({v for e in whole for v in e});best=None
                for C in subsets(vertices):
                    if all(set(e)&set(C) for e in whole):best=(len(C),C);break
                exact=raw(whole);assert best is not None and exact is not None and q[prefix+'_tau']==exact[0]==best[0];C=q[prefix+'_cover'];assert len(C)==len(set(C))==best[0] and all(set(e)&set(C) for e in whole)
        oldextra=r['cases'][1]['old_tau']-r['cases'][0]['old_tau'];newextra=r['cases'][1]['new_tau']-r['cases'][0]['new_tau'];assert (oldextra,newextra)==(r['old_extra'],r['new_extra'])
        if r['name'] in ['common-offset','degree-two-common-offset']:assert oldextra==newextra==1 and all(q['new_tau']-q['old_tau']==1 for q in r['cases'])
        if r['name']=='unequal-state-offsets':assert (oldextra,newextra)==(1,0)
        if r['name']=='activation-dependent-offset':assert (oldextra,newextra)==(1,2)
        if r['name']=='degree-two-common-offset':assert r['cases'][0]['old_messages']==[2,0] and r['cases'][0]['new_messages']==[3,1]
        if r['name']=='singleton-infeasible':assert all(q['old_messages'][0] is None for q in r['cases'])
    assert usedcases==set(cases) and usedbranches==set(newbranches) and checked==2048 and conditional==32768 and zero_total==288 and summary['extra_histograms']==allhist;say(kind='summary',targets=4,point_map_entries=404,full_edge_images=244,attachment_pair_images=108,global_cases=checked,branch_conditional_minima=conditional,transported_polynomial_terms=polyterms,zero_masks_total=zero_total,minimal_forbidden_total=44,group_compositions=16,controls=6,weighted_raw_cover_states=search.cache_info().currsize,extra_histograms=allhist,full_tau=31,base_tau=26,maximumT=9,W=2821,full_ledger=5642,scope='independent literal incidence/partition/raw-cover transport and concrete subset-control audit;not affine/arithmetic extension/global recovery/human/formal approval')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_branch_transport_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
