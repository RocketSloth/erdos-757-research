#!/usr/bin/env python3
"""Named local subsets plus an independent exact global hitting-set recurrence."""
from pathlib import Path
from hashlib import sha256
from itertools import combinations
from functools import lru_cache
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_cover_mechanism.py';ALL='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';PF='audits/phase28-rs0003-paid-factors/certificates.jsonl';CERT='audits/phase28-rs0003-cover-mechanism/certificates.jsonl';CP='f91e210a7cb288698c67d90a3dc0f721af5f32b751857b65312c76fcb7b8e061'
def say(**r):print(json.dumps(r,sort_keys=True))
def number(S):return sum(2**v for v in S)
def chosen(s):return frozenset(i for i in range(9) if (s//2**i)%2)
def minimum(V,E):
    es=list(map(frozenset,E))
    for k in range(len(V)+1):
        cc=[list(C) for C in combinations(sorted(V),k) if all(frozenset(C)&e for e in es)]
        if cc:return k,cc
def normal(es):
    ss=set(map(frozenset,es));return tuple(sorted((number(e) for e in ss if not any(d<e for d in ss))))
@lru_cache(None)
def exact(key):
    if not key:return 0
    assert 0 not in key
    if exact.cache_info().currsize>500000:raise AssertionError('bounded exact recurrence exceeded500000 cached states')
    groups=[];remaining=set(key)
    while remaining:
        seed=min(remaining);group={seed};bits=seed
        while True:
            more={e for e in remaining if e&bits}
            if more<=group:break
            group|=more
            for e in more:bits|=e
        remaining-=group;groups.append(tuple(sorted(group)))
    if len(groups)>1:return sum(exact(g) for g in groups)
    edge=min(key,key=lambda e:(e.bit_count(),e));vs=[v for v in range(edge.bit_length()) if edge&(1<<v)];return 1+min(exact(tuple(e for e in key if not e&(1<<v))) for v in vs)
def emit():
    src=[json.loads(s) for s in (ROOT/ALL).read_bytes().splitlines()];pf=[json.loads(s) for s in (ROOT/PF).read_bytes().splitlines()];cert=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];E=src[0]['full_edges'];Ts={r['tid']:r for r in src if r['kind']=='maximum_T'};cases={(r['tid'],r['bits']):r for r in src if r['kind']=='case'};reps={r['tid']:r for r in pf if r['kind']=='representative'};T=Ts[0];TT=T['T'];assert TT==[4,7,11,13,16,20,24,28,35];res=[e for e in E if not frozenset(e)&frozenset(TT)];assert res==T['residual_edges'] and T['vertices']==sorted(set(range(101))-set(TT));maps=[dict(center=v,incident=[dict(edge_index=i,edge=e,pair=sorted(u for u in e if u!=v)) for i,e in enumerate(E) if v in e]) for v in TT];assert maps==T['attachment_maps'] and all(len(r['incident'])==3 for r in maps) and all(len(set(e)&set(TT))<=1 for e in E)
    parent={v:v for v in T['vertices']}
    def root(v):
        while parent[v]!=v:v=parent[v]
        return v
    for e in res:
        for v in e:parent[root(v)]=root(e[0])
    groups={}
    for v in T['vertices']:groups.setdefault(root(v),[]).append(v)
    cc=sorted(groups.values(),key=lambda C:C[0]);assert len(cc)==24;cursor=0
    def check(**r):
        nonlocal cursor
        assert cursor<len(cert) and cert[cursor]==r,(cursor,r.get('kind'));cursor+=1
    check(kind='setup',tid=0,T=TT,vertices=T['vertices'],residual_edges=res,attachment_maps=maps,full_edges=E,components=cc);local={};baseline=component_masks=0
    for j,V in enumerate(cc):
        es=[e for e in res if frozenset(e)<=frozenset(V)];tau,covers=minimum(V,es);baseline+=tau;component_masks+=2**len(V);local[V[0]]=(tau,covers);check(kind='component',index=j,vertices=V,edges=es,tau=tau,minimum_covers=covers,exhaustive_masks=2**len(V))
    assert baseline==T['base_tau']==26;A=cc[0];B=next(V for V in cc if 10 in V);D=next(V for V in cc if 8 in V);F=next(V for V in cc if 14 in V);U=sorted(set(A)|set(D)|{5});assert not set(U)&set(B);assert local[10]==(2,[[31,53]]) and local[8]==(1,[[33]]) and local[14]==(1,[[47]]) and local[5]==(0,[[]]);assert all(not {9,12}<=set(C) and not {3,6}<=set(C) for C in local[0][1]);assert [0,2,9] in local[0][1]
    active_pairs={v:[r['pair'] for m in maps if m['center']==v for r in m['incident']] for v in TT};assert [21,30] in active_pairs[7] and [3,5] in active_pairs[4] and [6,8] in active_pairs[7] and [9,10] in active_pairs[11] and [12,14] in active_pairs[13]
    for label,V,pairs,base in [('B-internal',B,[[21,30]],2),('U-two-demands',U,[[3,5],[6,8]],4)]:
        es=[e for e in res if set(e)<=set(V)];tau,covers=minimum(V,es+pairs);assert tau==base+1;assert exact(normal(es+pairs))==tau;check(kind='budget_region',label=label,vertices=V,residual_edges=es,activated_pairs=pairs,baseline=base,tau=tau,minimum_covers=covers,exhaustive_masks=2**len(V))
    count=0
    def witness(t,s,role,context):
        nonlocal count
        r=Ts[t];C=cases[t,s];omitted={r['T'][i] for i in chosen(s)};rs=[e for e in E if not set(e)&set(r['T'])];active=[dict(center=v,edge_index=i,edge=e,pair=sorted(u for u in e if u!=v)) for v in sorted(omitted) for i,e in enumerate(E) if v in e];constraints=rs+[a['pair'] for a in active];key=normal(constraints);digest=sha256((json.dumps(list(key),separators=(',',':'))+'\n').encode()).hexdigest();RC=frozenset(C['residual_cover']);FC=frozenset(C['full_cover']);assert RC<=frozenset(r['vertices']) and len(RC)==len(C['residual_cover'])==C['tau'] and all(RC&frozenset(e) for e in constraints) and FC==RC|(frozenset(r['T'])-omitted) and len(FC)==len(C['full_cover'])==9+r['base_tau']-C['credit'] and all(FC&frozenset(e) for e in E) and digest==C['constraints_sha256_lf'] and C['extra']==C['tau']-r['base_tau'] and C['credit']==len(chosen(s))-C['extra'];count+=1
        if t==0 and s<16:assert exact(key)==C['tau']
        check(kind='cover_witness',tid=t,mask=s,role=role,context=context,selected_indices=sorted(chosen(s)),selected_centers=sorted(omitted),activated_pairs=active,tau=C['tau'],cost=C['extra'],credit=C['credit'],constraints_sha256_lf=digest,residual_cover=C['residual_cover'],full_cover=C['full_cover'],minimum_status='fresh component-budget lower bound' if t==0 and s<16 else 'inherited pinned source lower bound')
    costs=[]
    for s in range(16):
        S=chosen(s);lower=baseline;reason=['baseline26']
        if 1 in S:
            lower+=1;reason.append('B-internal:+1')
            if 0 in S:lower+=1;reason.append('U-two-demands:+1,disjoint from B')
        elif {2,3}<=S:lower+=1;reason.append('zero-budget contradiction:forced9,12 in A')
        witness(0,s,'all-four-center-slice',s);assert lower==cases[0,s]['tau'];costs.append(lower-baseline);check(kind='slice_minimum',mask=s,cost=lower-baseline,tau=lower,lower_bound_reasons=reason)
    assert costs==[0,0,1,2,0,0,1,2,0,0,1,2,1,1,1,2]
    states=[]
    for s in [14,15]:
        allowed=[v for v in range(16) if chosen(v)<=chosen(s)];q=max(len(chosen(v))-costs[v] for v in allowed);z=max(len(chosen(v)) for v in allowed if costs[v]==0);qa=[v for v in allowed if len(chosen(v))-costs[v]==q];za=[v for v in allowed if costs[v]==0 and len(chosen(v))==z];assert q==reps[0]['Q'][s] and z==reps[0]['rZ'][s];check(kind='availability',mask=s,available_centers=[TT[i] for i in sorted(chosen(s))],Q=q,rZ=z,Q_attainers=qa,rZ_attainers=za);states.append((q,z,qa,za))
    assert states==[(2,1,[14],[4,8]),(2,2,[5,9,13,14,15],[5,9])]
    for before,after,label in [(12,14,'paid-cost-moves-A-to-B'),(4,5,'zero-catch-up-11'),(8,9,'zero-catch-up-13')]:
        C=set(cases[0,before]['residual_cover']);C2=set(cases[0,after]['residual_cover']);assert C-set(A)-set(B)==C2-set(A)-set(B) and len(C)==len(C2)
        if before==12:assert (C&set(A),C2&set(A),C&set(B),C2&set(B))==({0,2,9,12},{2,6,12},{31,53},{10,30,55})
        else:assert C-C2=={0} and C2-C=={3} and C&set(B)==C2&set(B)
        check(kind='cover_exchange',label=label,before=before,after=after,residual_remove=sorted(C-C2),residual_add=sorted(C2-C),A_before=sorted(C&set(A)),A_after=sorted(C2&set(A)),B_before=sorted(C&set(B)),B_after=sorted(C2&set(B)),cost_before=cases[0,before]['extra'],cost_after=cases[0,after]['extra'],credit_before=cases[0,before]['credit'],credit_after=cases[0,after]['credit'])
    coalitions=zeroocc=0
    for t,r in reps.items():
        for m in r['minimal_coalitions']:
            s=m['mask'];assert m['Q']==len(chosen(s))-1 and m['rZ']==len(chosen(s))-2 and [a['mask'] for a in m['Q_attainers']]==[s] and cases[t,s]['extra']==1;literal={4,7,11,13}<=set(Ts[t]['T']);assert literal==(t==0);coalitions+=1;check(kind='coalition_scope',tid=t,mask=s,literal_type0_context=literal,explanation='CM2-CM3 literal context verified' if literal else 'actual witnesses checked;component mechanism prospective',Q=m['Q'],rZ=m['rZ'])
            for role,key in [('minimal-paid','Q_attainers'),('minimal-zero','rZ_attainers')]:
                for a in m[key]:assert (cases[t,a['mask']]['extra'],cases[t,a['mask']]['credit'])==(a['cost'],a['credit']);witness(t,a['mask'],role,s);zeroocc+=role=='minimal-zero'
    ctau,covers=minimum([3,4,5],[[3,4],[3,5]]);assert ctau==1 and covers==[[3]] and exact(normal([[3,4],[3,5]]))==1;check(kind='controls',overlapping_regions=dict(vertices=[3,4,5],pairs=[[3,4],[3,5]],individual_costs=[1,1],joint_tau=ctau,joint_minimum_covers=covers,invalid_sum=2),availability_vs_selection=dict(availability=15,all_selected_cost=costs[15],zero_optimum_selections=[5,9],zero_costs=[costs[5],costs[9]]),canonical_not_support=dict(canonical_A=local[0][1][0],supported_port=9,alternative=[0,2,9]),scope='abstract overlap control;actual availability/canonical controls;no new host claim')
    assert (coalitions,zeroocc,count)==(17,35,68);summary=dict(kind='summary',components=24,component_baseline=baseline,component_exhaustive_masks=component_masks,region_exhaustive_masks=2**9+2**15,slice_optima_recertified=16,slice_costs=costs,availability_masks=[14,15],optional_credit=[2,2],zero_rank=[1,2],cover_exchanges=3,minimal_coalitions=coalitions,minimal_paid_occurrences=17,minimal_zero_occurrences=zeroocc,saved_cover_checks=count,literal_mechanisms_supplied=1,other_component_explanations_open=16,maximumT=9,full_tau=31,W=2821,full_ledger=5642,scope='bounded actual cover mechanism and conditional component budgets;not arbitrary-host recovery');check(**summary);assert cursor==len(cert);say(kind='independent_method',literal_records_checked=cursor,exact_recurrence_cache=exact.cache_info()._asdict(),exact_global_slice_optima=16,algorithm='union-find/named cardinality subsets/independent component-split hitting-set recurrence',scope='minimum lower bounds outside16 slice entries inherited');say(**summary)
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_cover_mechanism_io.py'))['run'](SELF,emit,{CERT:CP},'independent')
