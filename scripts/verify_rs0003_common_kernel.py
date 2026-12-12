#!/usr/bin/env python3
"""Check primal/packing certificates and independently solve all exact costs."""
from pathlib import Path
from hashlib import sha256
from functools import lru_cache
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_common_kernel.py';ALL='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';CERT='audits/phase28-rs0003-common-kernel/certificates.jsonl';CP='8d4fa609e84a75dcefef601f7abc1f65b0b0c126cbe5d204ffabfb6e9f99aeef';MODELS=[(14,[0,2,8,10]),(35,[0,1,32,33]),(39,[0,1,4,5])]
def say(**r):print(json.dumps(r,sort_keys=True))
def number(S):return sum(2**v for v in S)
def selected(s):return frozenset(i for i in range(9) if (s//2**i)%2)
def canon(E):
    ss=set(map(frozenset,E));return tuple(sorted(number(e) for e in ss if not any(d<e for d in ss)))
@lru_cache(None)
def exact(key):
    if not key:return 0
    assert 0 not in key and exact.cache_info().currsize<500000
    remaining=set(key);groups=[]
    while remaining:
        group={min(remaining)};bits=min(remaining)
        while True:
            more={e for e in remaining if e&bits}
            if more<=group:break
            group|=more
            for e in more:bits|=e
        remaining-=group;groups.append(tuple(sorted(group)))
    if len(groups)>1:return sum(exact(g) for g in groups)
    edge=min(key,key=lambda e:(e.bit_count(),e));return 1+min(exact(tuple(e for e in key if not e&(1<<v))) for v in range(edge.bit_length()) if edge&(1<<v))
def emit():
    src=[json.loads(s) for s in (ROOT/ALL).read_bytes().splitlines()];cert=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];E=src[0]['full_edges'];ts={r['tid']:r for r in src if r['kind']=='maximum_T'};cases={(r['tid'],r['bits']):r for r in src if r['kind']=='case'};cursor=componentscount=packings=enumerated=0;baselines=[];largest=[];hitsall=[]
    def take(kind):
        nonlocal cursor
        row=cert[cursor];assert row['kind']==kind,(cursor,kind);cursor+=1;return row
    assert take('setup')==dict(kind='setup',models=[dict(tid=t,slice_masks=ss) for t,ss in MODELS],full_edges=E,parameters=dict(x=8,y=21,u=6,v=7,w=10,p=30,q=31))
    for t,ss in MODELS:
        T=ts[t];TT=T['T'];res=[e for e in E if not set(e)&set(TT)];assert res==T['residual_edges'] and T['vertices']==sorted(set(range(101))-set(TT)) and all(len(set(e)&set(TT))<=1 for e in E);maps=[dict(center=v,incident=[dict(edge_index=i,edge=e,pair=sorted(u for u in e if u!=v)) for i,e in enumerate(E) if v in e]) for v in TT];assert maps==T['attachment_maps'] and all(len(m['incident'])==3 for m in maps);parent={v:v for v in T['vertices']}
        def root(v):
            while parent[v]!=v:v=parent[v]
            return v
        for e in res:
            for v in e:parent[root(v)]=root(e[0])
        groups={}
        for v in T['vertices']:groups.setdefault(root(v),[]).append(v)
        cc=sorted(groups.values(),key=lambda V:V[0]);assert len(cc)==24;record=take('model');base=frozenset(cases[t,0]['residual_cover']);pair=frozenset(cases[t,ss[-1]]['residual_cover']);assert pair==base|{7};comp=record['components'];assert len(comp)==24
        for j,V in enumerate(cc):
            r=comp[j];es=[e for e in res if set(e)<=set(V)];M=r['packing'];C=sorted(base&frozenset(V));assert r==dict(index=j,vertices=V,edges=es,packing=M,source_edge_indices=[E.index(e) for e in M],minimum_cover=C,tau=len(C));assert all(e in es for e in M) and sum(map(len,M))==len(set().union(*map(set,M))) and len(M)==len(C) and all(set(C)&set(e) for e in es);assert exact(canon(es))==len(C);enumerated+=2**len(es);componentscount+=1;packings+=1
        baseline=sum(r['tau'] for r in comp);assert baseline==T['base_tau'];baselines.append(baseline);largest.append(max(map(len,cc)));forced=record['forced_exclusion_certificates'];assert len(forced)==4
        for F,r in zip([{6},{7},{10},{30,31}],forced):
            j=next(j for j,V in enumerate(cc) if F<=set(V));M=r['packing'];es=[e for e in comp[j]['edges'] if not set(e)&F];lower=len(F)+len(M);assert r==dict(forced=sorted(F),component=j,packing=M,source_edge_indices=[E.index(e) for e in M],forced_lower=lower,baseline=comp[j]['tau']);assert all(e in es for e in M) and sum(map(len,M))==len(set().union(*map(set,M))) and lower==comp[j]['tau']+1 and exact(canon(comp[j]['edges']+[[v] for v in F]))==lower;enumerated+=2**len(es);packings+=1
        active=[dict(center=m['center'],edge_index=q['edge_index'],edge=q['edge'],pair=q['pair']) for m in maps if m['center'] in [8,21] for q in m['incident']];assert [a['pair'] for a in active]==[[6,7],[22,33],[24,39],[4,29],[7,30],[10,31]];unhit=[a['pair'] for a in active if not base&frozenset(a['pair'])];assert unhit==[[6,7],[7,30]];hits=[dict(center=a['center'],pair=a['pair'],hitting_vertices=sorted(pair&frozenset(a['pair']))) for a in active];assert all(h['hitting_vertices'] for h in hits);hitsall.append(hits);paid=next(j for j,V in enumerate(cc) if 7 in V);assert cc[paid]==[7,23,36,61,62] and comp[paid]['minimum_cover']==[36] and sorted(pair&frozenset(cc[paid]))==[7,36]
        assert record==dict(kind='model',tid=t,T=TT,vertices=T['vertices'],residual_edges=res,attachment_maps=maps,components=comp,baseline=baseline,largest_component=max(map(len,cc)),forced_exclusion_certificates=forced,all_pair_constraints=active,baseline_cover=sorted(base),paid_pair_cover=sorted(pair),baseline_unhit_pairs=unhit,pair_hits=hits,paid_component=paid,component_extra=[len(pair&frozenset(r['vertices']))-r['tau'] for r in comp])
        for s in ss:
            r=cases[t,s];chosen={TT[i] for i in selected(s)};pairs=[q['pair'] for m in maps if m['center'] in chosen for q in m['incident']];constraints=res+pairs;key=canon(constraints);digest=sha256((json.dumps(list(key),separators=(',',':'))+'\n').encode()).hexdigest();C=frozenset(r['residual_cover']);FC=frozenset(r['full_cover']);f=0 if not s else 1;assert exact(key)==baseline+f==r['tau']==len(C)==len(r['residual_cover']) and r['extra']==f and r['credit']==len(chosen)-f and C<=frozenset(T['vertices']) and all(C&frozenset(e) for e in constraints) and FC==C|(frozenset(TT)-chosen) and len(FC)==len(r['full_cover'])==9+baseline-r['credit'] and all(FC&frozenset(e) for e in E) and digest==r['constraints_sha256_lf'];assert take('slice_case')==dict(kind='slice_case',tid=t,mask=s,selected_centers=sorted(chosen),activated_pairs=pairs,tau=r['tau'],cost=f,credit=r['credit'],residual_cover=r['residual_cover'],full_cover=r['full_cover'],constraints_sha256_lf=digest,lower_reason='component primal-packing baseline' if not s else 'CK1 blocked ports and P forced-pair obstruction')
        for before,after in [(ss[1],ss[3]),(ss[2],ss[3])]:
            C=set(cases[t,before]['residual_cover']);D=set(cases[t,after]['residual_cover']);assert take('exchange')==dict(kind='exchange',tid=t,before=before,after=after,remove=sorted(C-D),add=sorted(D-C),residual_cost_change=len(D)-len(C),credit_gain=cases[t,after]['credit']-cases[t,before]['credit']);assert len(C)==len(D)
    assert baselines==[27,25,27] and largest==[15,19,25] and hitsall[0]==hitsall[1]==hitsall[2];T=ts[14];rs=[e for e in E if not set(e)&set(T['T'])];pairs=[set(e)-{v} for v in [8,21] for e in E if v in e];controlcover=sorted(set(cases[14,10]['residual_cover'])|{101});assert exact(canon(rs+pairs+[[101,102]]))==29 and len(controlcover)==29 and all(set(controlcover)&set(e) for e in rs+pairs+[[101,102]]);assert take('outside_compatibility_countercontrol')==dict(kind='outside_compatibility_countercontrol',source_tid=14,abstract_fresh_isolates=[101,102],extra_required_pair=[101,102],old_excess=1,extended_excess_lower=2,extended_excess_upper=2,attaining_cover=controlcover,blocked_port_hypotheses_retained=True,outside_compatible_cover_hypothesis_fails=True,scope='abstract extra-demand extension;not degree-three/arithmetic host')
    summary=dict(kind='summary',models=3,physical_component_occurrences=componentscount,packing_certificates=packings,edge_subset_candidates=enumerated,baselines=baselines,largest_components=largest,comparison_minima_recertified=12,new_type35_39_minima=8,cost_table=[0,1,1,1],forced_exclusion_certificates=12,saved_cover_checks=12,actual_exchanges=6,new_minimal_coalition_mechanisms=2,other_component_explanations_open=12,residual_isomorphism_claimed=False,full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='conditional common physical kernel and exact three-residual comparison;not universal recovery');assert take('summary')==summary and cursor==len(cert)==24;say(kind='independent_method',literal_records_checked=cursor,global_comparison_minima=12,component_minima=72,forced_queries=12,abstract_countercontrol_exact=True,exact_recurrence_cache=exact.cache_info()._asdict(),algorithm='union-find/primal-packing proof checking/separate exact hitting-set recurrence');say(**summary)
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_common_kernel_io.py'))['run'](SELF,emit,{CERT:CP},'independent')
