#!/usr/bin/env python3
"""Named forced-cover enumeration and pinned independent global recurrence."""
from pathlib import Path
from hashlib import sha256
from itertools import combinations,product
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_shared_payment.py';ALL='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';CERT='audits/phase28-rs0003-shared-payment-corrected/certificates.jsonl';CP='9e3e9b1a439179e812f8eea6747e94a86a61a0ea31394132bd161fc3228814c4';PRIOR='scripts/verify_rs0003_cover_mechanism.py'
def say(**r):print(json.dumps(r,sort_keys=True))
def number(S):return sum(2**v for v in S)
def selected(s):return frozenset(i for i in range(9) if (s//2**i)%2)
def forced_minimum(V,E,F):
    rest=sorted(set(V)-F);es=list(map(frozenset,E))
    for k in range(len(rest)+1):
        cc=[sorted(F|frozenset(C)) for C in combinations(rest,k) if all((F|frozenset(C))&e for e in es)]
        if cc:return len(F)+k,sorted(cc)
def emit():
    prior=runpy.run_path(str(ROOT/PRIOR));exact,normal=prior['exact'],prior['normal'];src=[json.loads(s) for s in (ROOT/ALL).read_bytes().splitlines()];cert=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];E=src[0]['full_edges'];T=next(r for r in src if r['kind']=='maximum_T' and r['tid']==14);cases={r['bits']:r for r in src if r['kind']=='case' and r['tid']==14};TT=T['T'];assert TT==[5,8,11,21,25,26,27,28,32];res=[e for e in E if not set(e)&set(TT)];assert T['vertices']==sorted(set(range(101))-set(TT)) and res==T['residual_edges'] and all(len(set(e)&set(TT))<=1 for e in E);maps=[dict(center=v,incident=[dict(edge_index=i,edge=e,pair=sorted(u for u in e if u!=v)) for i,e in enumerate(E) if v in e]) for v in TT];assert maps==T['attachment_maps'] and all(len(m['incident'])==3 for m in maps);parent={v:v for v in T['vertices']}
    def root(v):
        while parent[v]!=v:v=parent[v]
        return v
    for e in res:
        for v in e:parent[root(v)]=root(e[0])
    groups={}
    for v in T['vertices']:groups.setdefault(root(v),[]).append(v)
    cc=sorted(groups.values(),key=lambda V:V[0]);assert len(cc)==24;ports=set(v for i in [1,2,3] for q in maps[i]['incident'] for v in q['pair']);tables=[];baseline=entries=enumerated=cursor=0
    def check(**r):
        nonlocal cursor
        assert cursor<len(cert) and cert[cursor]==r,(cursor,r.get('kind'));cursor+=1
    check(kind='setup',tid=14,T=TT,vertices=T['vertices'],residual_edges=res,full_edges=E,attachment_maps=maps,components=cc,active_center_indices=[1,2,3],slice_masks=[0,2,4,6,8,10,12,14])
    for j,V in enumerate(cc):
        es=[e for e in res if set(e)<=set(V)];ps=sorted(set(V)&ports);rows=[]
        for Ftuple in [C for k in range(len(ps)+1) for C in combinations(ps,k)]:
            F=frozenset(Ftuple);u=number(i for i,v in enumerate(ps) if v in F);tau,covers=forced_minimum(V,es,F);rows.append(dict(forced_mask=u,forced=sorted(F),tau=tau,minimum_covers=covers))
        rows.sort(key=lambda r:r['forced_mask']);baseline+=rows[0]['tau'];entries+=len(rows);enumerated+=2**len(V);r=dict(kind='physical_component',index=j,vertices=V,edges=es,ports=ps,forced_tables=rows,exhaustive_masks=2**len(V));tables.append(r);check(**r)
    assert baseline==T['base_tau']==27 and entries==43 and enumerated==33228;owner={v:j for j,V in enumerate(cc) for v in V};A=tables[owner[6]];D7=tables[owner[7]];D10=tables[owner[10]];P=tables[owner[30]];assert A['ports']==[6,9] and [r['tau'] for r in A['forced_tables']]==[4,5,5,6] and len(A['forced_tables'][0]['minimum_covers'])==5;assert D7['ports']==[7,23] and D10['ports']==[10,24] and [r['tau'] for r in D7['forced_tables']]==[1,2,2,3] and [r['tau'] for r in D10['forced_tables']]==[1,2,2,3];assert D7['forced_tables'][0]['minimum_covers']==[[36]] and D10['forced_tables'][0]['minimum_covers']==[[40]];assert not any({30,31}<=set(C) for C in P['forced_tables'][0]['minimum_covers'])
    routed=0;costs=[];witnesses={}
    for s in [0,2,4,6,8,10,12,14]:
        active=[dict(center=TT[i],edge_index=q['edge_index'],edge=q['edge'],pair=q['pair']) for i in sorted(selected(s)) for q in maps[i]['incident']];pairs=[a['pair'] for a in active];route=[];routecovers={}
        for decisions in product([0,1],repeat=len(pairs)):
            bits=number(i for i,b in enumerate(decisions) if b);F=frozenset(p[b] for p,b in zip(pairs,decisions));C=[];total=0
            for r in tables:
                u=number(i for i,v in enumerate(r['ports']) if v in F);tab=r['forced_tables'][u];C+=tab['minimum_covers'][0];total+=tab['tau']
            assert all(set(C)&set(e) for e in res+pairs);route.append([bits,number(F),total]);routecovers[bits]=sorted(C);routed+=1
        route.sort();best=min(row[2] for row in route);attaining=[row[0] for row in route if row[2]==best];r=cases[s];C=frozenset(r['residual_cover']);FC=frozenset(r['full_cover']);omitted={TT[i] for i in selected(s)};constraints=res+pairs;key=normal(constraints);pin=sha256((json.dumps(list(key),separators=(',',':'))+'\n').encode()).hexdigest();assert exact(key)==best==r['tau']==len(C)==len(r['residual_cover']) and C<=frozenset(T['vertices']) and all(C&frozenset(e) for e in constraints) and FC==C|(frozenset(TT)-omitted) and len(FC)==len(r['full_cover'])==9+27-r['credit'] and all(FC&frozenset(e) for e in E) and pin==r['constraints_sha256_lf'] and r['extra']==best-27 and r['credit']==len(selected(s))-r['extra'];costs.append(r['extra']);witnesses[s]=set(C)
        check(kind='slice_case',mask=s,selected_indices=sorted(selected(s)),selected_centers=sorted(omitted),activated_pairs=active,all_endpoint_routes=route,attaining_route_masks=attaining,canonical_routed_cover=routecovers[attaining[0]],tau=best,cost=r['extra'],credit=r['credit'],constraints_sha256_lf=pin,saved_residual_cover=r['residual_cover'],saved_full_cover=r['full_cover'],component_extra=[len(C&frozenset(v['vertices']))-v['forced_tables'][0]['tau'] for v in tables])
    assert costs==[0,1,1,2,1,1,1,2] and routed==729
    for before,after in [(8,10),(8,12),(2,10),(4,12),(10,14),(12,14),(6,14)]:
        C,D=witnesses[before],witnesses[after];check(kind='cover_exchange',before=before,after=after,remove=sorted(C-D),add=sorted(D-C),cost_before=cases[before]['extra'],cost_after=cases[after]['extra'],credit_before=cases[before]['credit'],credit_after=cases[after]['credit'],component_size_changes=[len(D&set(r['vertices']))-len(C&set(r['vertices'])) for r in tables])
    assert witnesses[8]==witnesses[10] and witnesses[2]-witnesses[10]=={6} and witnesses[10]-witnesses[2]=={7};assert witnesses[8]-witnesses[12]=={7,31,53} and witnesses[12]-witnesses[8]=={10,30,55};assert witnesses[4]-witnesses[12]=={9,31,53} and witnesses[12]-witnesses[4]=={10,30,55};assert witnesses[14]-witnesses[10]=={9} and not witnesses[10]-witnesses[14]
    assert {7,33,39}<=witnesses[10] and {10,34,37}<=witnesses[12] and {29,30,10}<=witnesses[12]
    states=[]
    for s in [10,12,14]:
        aa=sorted(v for v in cases if selected(v)<=selected(s));q=max(len(selected(v))-cases[v]['extra'] for v in aa);z=max(len(selected(v)) for v in aa if cases[v]['extra']==0);qa=[v for v in aa if len(selected(v))-cases[v]['extra']==q];za=[v for v in aa if cases[v]['extra']==0 and len(selected(v))==z];assert (q,z)==(1,0);states.append(dict(mask=s,Q=q,rZ=z,Q_attainers=qa,rZ_attainers=za))
    assert states[-1]['Q_attainers']==[10,12,14] and all(r['rZ_attainers']==[0] for r in states);check(kind='controls_and_availability',states=states,individual_costs=[cases[s]['extra'] for s in [2,4,8]],sharing_pair_costs=[cases[s]['extra'] for s in [10,12]],nonsharing_pair_cost=cases[6]['extra'],triple_cost=cases[14]['extra'],pairwise_sharing_does_not_imply_one_payment_triple=True,type0_zero_catch_up_imported=False,geometric_symmetry_claimed=False)
    summary=dict(kind='summary',physical_components=24,baseline=baseline,forced_port_table_entries=entries,component_exhaustive_masks=enumerated,endpoint_orientations=routed,recertified_slice_minima=8,slice_masks=[0,2,4,6,8,10,12,14],slice_costs=costs,saved_cover_checks=8,cover_exchanges=7,minimal_paid_pairs_explained=2,other_component_explanations_open=14,full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='exact finite physical-component shared-payment mechanism;not universal recovery');check(**summary);assert cursor==len(cert)==42;say(kind='independent_method',literal_records_checked=cursor,global_exact_minima=8,exact_recurrence_source=PRIOR,exact_recurrence_cache=exact.cache_info()._asdict(),algorithm='union-find/named forced subsets/Cartesian endpoint choices/pinned independent global hitting-set recurrence',source_pin_verified_by='six-input gate before run_path');say(**summary)
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_shared_payment_io.py'))['run'](SELF,emit,{CERT:CP},'independent')
