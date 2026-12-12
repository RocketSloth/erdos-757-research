#!/usr/bin/env python3
"""Independent exact proof checking for the type10 free-center paid triples."""
from pathlib import Path
from hashlib import sha256
from functools import lru_cache
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_type10_triples.py';ALL='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';CERT='audits/phase28-rs0003-type10-triples/certificates.jsonl';CP='e8165b93adcef7d7b88a38abdf9d8616bba89ac6166d3a6a760b48c697311a4c'
def say(**r):print(json.dumps(r,sort_keys=True))
def number(S):return sum(2**v for v in S)
def selected(s):return frozenset(i for i in range(9) if (s//2**i)%2)
def canon(E):
    ss=set(map(frozenset,E));return tuple(sorted(number(e) for e in ss if not any(d<e for d in ss)))
@lru_cache(None)
def exact(key):
    if not key:return 0
    assert 0 not in key and exact.cache_info().currsize<500000
    left=set(key);groups=[]
    while left:
        group={min(left)};bits=min(left)
        while True:
            more={e for e in left if e&bits}
            if more<=group:break
            group|=more
            for e in more:bits|=e
        left-=group;groups.append(tuple(sorted(group)))
    if len(groups)>1:return sum(exact(g) for g in groups)
    edge=min(key,key=lambda e:(e.bit_count(),e));return 1+min(exact(tuple(e for e in key if not e&(1<<v))) for v in range(edge.bit_length()) if edge&(1<<v))
def one(x,y,a,b,s,payment,forcing,prepared_source,swap,expected_hits,wrong_pairs,certificate_rows=None):
    SLICE=[0,a,b,a+b,64,64+a,64+b,s];triple=s
    src=[json.loads(s) for s in (ROOT/ALL).read_bytes().splitlines()];cert=certificate_rows;E=src[0]['full_edges'];T=next(r for r in src if r['kind']=='maximum_T' and r['tid']==10);cases={r['bits']:r for r in src if r['kind']=='case' and r['tid']==10};TT=T['T'];assert TT==[5,8,11,13,16,20,21,28,32];res=[e for e in E if not set(e)&set(TT)];maps=[dict(center=v,incident=[dict(edge_index=i,edge=e,pair=sorted(u for u in e if u!=v)) for i,e in enumerate(E) if v in e]) for v in TT];assert res==T['residual_edges'] and maps==T['attachment_maps'] and T['vertices']==sorted(set(range(101))-set(TT)) and all(len(m['incident'])==3 for m in maps) and all(len(set(e)&set(TT))<=1 for e in E);parent={v:v for v in T['vertices']}
    def root(v):
        while parent[v]!=v:v=parent[v]
        return v
    for e in res:
        for v in e:parent[root(v)]=root(e[0])
    groups={}
    for v in T['vertices']:groups.setdefault(root(v),[]).append(v)
    cc=sorted(groups.values(),key=lambda V:V[0]);assert len(cc)==24;cursor=0
    def take(kind):
        nonlocal cursor
        r=cert[cursor];assert r['kind']==kind,(cursor,kind);cursor+=1;return r
    model=take('model');comp=model['components'];assert len(comp)==24;base=frozenset(cases[0]['residual_cover']);prepared=(frozenset(cases[prepared_source]['residual_cover'])-({31,53} if swap else set()))|({30,55} if swap else set());paid=prepared|{payment};assert paid==frozenset(cases[s]['residual_cover']) and len(prepared)==len(base)==26;count=enumerated=0
    for j,V in enumerate(cc):
        r=comp[j];es=[e for e in res if set(e)<=set(V)];M=r['packing'];C=sorted(prepared&frozenset(V));assert r==dict(index=j,vertices=V,edges=es,packing=M,source_edge_indices=[E.index(e) for e in M],minimum_cover=C,tau=len(C));assert all(e in es for e in M) and sum(map(len,M))==len(set().union(*map(set,M))) and len(M)==len(C) and all(set(C)&set(e) for e in es) and exact(canon(es))==len(C);count+=1;enumerated+=2**len(es)
    assert sum(r['tau'] for r in comp)==T['base_tau']==26;forced=model['forced_obstruction_certificates'];assert len(forced)==5
    for F,r in zip(forcing,forced):
        j=next(j for j,V in enumerate(cc) if F<=set(V));M=r['packing'];es=[e for e in comp[j]['edges'] if not set(e)&F];lower=len(F)+len(M);assert r==dict(forced=sorted(F),component=j,packing=M,source_edge_indices=[E.index(e) for e in M],forced_lower=lower,baseline=comp[j]['tau']);assert all(e in es for e in M) and sum(map(len,M))==len(set().union(*map(set,M))) and lower==comp[j]['tau']+1 and exact(canon(comp[j]['edges']+[[v] for v in F]))==lower;count+=1;enumerated+=2**len(es)
    active=[dict(center=m['center'],edge_index=q['edge_index'],edge=q['edge'],pair=q['pair']) for m in maps if m['center'] in [x,y,21] for q in m['incident']];unhit=[a['pair'] for a in active if not prepared&frozenset(a['pair'])];hits=[dict(center=a['center'],pair=a['pair'],hitting_vertices=sorted(paid&frozenset(a['pair']))) for a in active];assert unhit==([[6,7],[7,30]] if payment==7 else [[9,10],[10,31]]) and [h['hitting_vertices'] for h in hits]==expected_hits;assert all(prepared&frozenset(e) for e in res) and all(paid&frozenset(e) for e in res+[a['pair'] for a in active]);assert model==dict(kind='model',tid=10,T=TT,vertices=T['vertices'],residual_edges=res,full_edges=E,attachment_maps=maps,components=comp,baseline=26,forced_obstruction_certificates=forced,all_triple_constraints=active,free_singleton_covers={str(s):cases[s]['residual_cover'] for s in [a,b]},prepared_baseline=sorted(prepared),paid_triple_cover=sorted(paid),baseline_path_swap=dict(before_mask=prepared_source,remove=[31,53] if swap else [],add=[30,55] if swap else []),prepared_unhit_pairs=unhit,triple_hits=hits)
    costs=[]
    for s in SLICE:
        r=cases[s];chosen={TT[i] for i in selected(s)};pairs=[q['pair'] for m in maps if m['center'] in chosen for q in m['incident']];constraints=res+pairs;key=canon(constraints);digest=sha256((json.dumps(list(key),separators=(',',':'))+'\n').encode()).hexdigest();C=frozenset(r['residual_cover']);FC=frozenset(r['full_cover']);f=int(s not in [0,a,b]);assert exact(key)==26+f==r['tau']==len(C)==len(r['residual_cover']) and r['extra']==f and r['credit']==len(chosen)-f and C<=frozenset(T['vertices']) and all(C&frozenset(e) for e in constraints) and FC==C|(frozenset(TT)-chosen) and len(FC)==len(r['full_cover'])==35-r['credit'] and all(FC&frozenset(e) for e in E) and digest==r['constraints_sha256_lf'];costs.append(f);assert take('slice_case')==dict(kind='slice_case',mask=s,selected_centers=sorted(chosen),activated_pairs=pairs,tau=r['tau'],cost=f,credit=r['credit'],residual_cover=r['residual_cover'],full_cover=r['full_cover'],constraints_sha256_lf=digest)
    for s in SLICE:
        aa=[a for a in SLICE if selected(a)<=selected(s)];q=max(len(selected(a))-cases[a]['extra'] for a in aa);z=max(len(selected(a)) for a in aa if cases[a]['extra']==0);qa=[a for a in aa if len(selected(a))-cases[a]['extra']==q];za=[a for a in aa if cases[a]['extra']==0 and len(selected(a))==z];assert q-z==int(s==triple);assert take('availability')==dict(kind='availability',mask=s,available_centers=[TT[i] for i in sorted(selected(s))],Q=q,rZ=z,Q_attainers=qa,rZ_attainers=za,Q_attainer_centers=[[TT[i] for i in sorted(selected(a))] for a in qa],rZ_attainer_centers=[[TT[i] for i in sorted(selected(a))] for a in za]);
        if s==triple:assert (q,z,qa,za)==(2,1,[triple],[a,b])
    for before in [a+b,64+a,64+b,64]:
        C=frozenset(cases[before]['residual_cover']);assert len(C)==len(paid)==27;assert take('exchange')==dict(kind='exchange',before=before,after=triple,remove=sorted(C-paid),add=sorted(paid-C),residual_cost_change=0,credit_gain=cases[triple]['credit']-cases[before]['credit'])
    expected=[('missing-paid-point',prepared,[[6,7],[7,30]]),('wrong-free-baseline',frozenset(cases[b]['residual_cover'])|{7},[[3,4]]),('z-only-source',frozenset(cases[64]['residual_cover']),[[3,4]])] if payment==7 else [('missing-path-swap',frozenset(cases[b]['residual_cover'])|{10},[[7,30]]),('wrong-free-baseline',(frozenset(cases[a]['residual_cover'])-{31,53})|{30,55,10},[[12,14]]),('z-only-source',frozenset(cases[64]['residual_cover']),[[9,10],[12,14]])]
    for label,C,expected_unhit in expected:
        failed=[a['pair'] for a in active if not C&frozenset(a['pair'])];assert failed==expected_unhit and all(C&frozenset(e) for e in res);assert take('retained_failed_cover')==dict(kind='retained_failed_cover',label=label,cover=sorted(C),residual_feasible=True,unhit_triple_pairs=failed)
    assert count==29;summary=dict(kind='summary',components=24,baseline=26,packing_certificates=count,edge_subset_candidates=enumerated,forced_queries=5,slice_masks=SLICE,slice_costs=costs,recertified_slice_minima=8,saved_cover_checks=8,availability_states=8,triple_Q=2,triple_rZ=1,triple_Q_attainers=[triple],triple_rZ_attainers=[a,b],baseline_path_swaps=int(swap),exact_exchanges=4,retained_failed_covers=3,new_minimal_coalition_mechanisms=1,other_component_explanations_open=6,full_tau=31,maximumT=9,W=2821,full_ledger=5642,free_centers=[x,y],paid_point=payment,scope='conditional FT1 and two literal type10 mechanisms;not universal recovery');assert take('summary')==summary and cursor==len(cert)==25;say(kind='independent_method',literal_records_checked=cursor,component_minima=24,forced_queries=5,full_slice_minima=8,availability_states=8,failed_candidates_checked=3,exact_recurrence_cache=exact.cache_info()._asdict(),algorithm='named union-find/primal-packing proof checker/separate exact hitting-set recurrence');say(**summary);return summary

def emit():
    cert=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];assert len(cert)==51
    rows=[one(5,8,1,2,67,7,[{4},{7},{10},{30,31},{3,6}],1,False,[[3],[35],[38],[7],[33],[39],[29],[7],[31]],[[3,4]],cert[:25]),one(11,13,4,8,76,10,[{10},{14},{7},{30,31},{9,12}],8,True,[[10],[34],[37],[12],[41],[44],[29],[30],[10]],[[12,14]],cert[25:50])]
    summary=combined(rows);assert cert[-1]==summary;say(**summary)


def combined(rows):
    assert [r['free_centers'] for r in rows]==[[5,8],[11,13]]
    return dict(kind='combined_summary',triples=2,comparison_occurrences=sum(len(r['slice_masks']) for r in rows),distinct_recertified_minima=len(set().union(*(set(r['slice_masks']) for r in rows))),component_occurrences=sum(r['components'] for r in rows),packing_certificates=sum(r['packing_certificates'] for r in rows),edge_subset_candidates=sum(r['edge_subset_candidates'] for r in rows),forced_queries=sum(r['forced_queries'] for r in rows),availability_occurrences=16,exact_exchanges=8,retained_failed_covers=6,new_minimal_coalition_mechanisms=2,other_component_explanations_open=6,paid_points=[7,10],baseline=26,full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='two literal type10 FT1 instances;remaining six quadruple mechanisms prospective')

if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_type10_triples_io.py'))['run'](SELF,emit,{CERT:CP},'independent')
