#!/usr/bin/env python3
"""Physical forced-port tables and exhaustive labeled endpoint routing."""
from pathlib import Path
from hashlib import sha256
from itertools import product
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_shared_payment.py';ALL='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl'
def say(**r):print(json.dumps(r,sort_keys=True))
def mask(C):return sum(1<<v for v in C)
def chosen(s):return [i for i in range(9) if s>>i&1]
def components(V,E):
    todo=set(V);out=[]
    while todo:
        C={min(todo)}
        while True:
            D=C|set().union(*(set(e) for e in E if set(e)&C))
            if C==D:break
            C=D
        todo-=C;out.append(sorted(C))
    return out
def emit():
    src=[json.loads(s) for s in (ROOT/ALL).read_bytes().splitlines()];E=src[0]['full_edges'];T=next(r for r in src if r['kind']=='maximum_T' and r['tid']==14);cases={r['bits']:r for r in src if r['kind']=='case' and r['tid']==14};TT=T['T'];assert TT==[5,8,11,21,25,26,27,28,32];res=[e for e in E if not set(e)&set(TT)];maps=[dict(center=v,incident=[dict(edge_index=i,edge=e,pair=sorted(set(e)-{v})) for i,e in enumerate(E) if v in e]) for v in TT];assert res==T['residual_edges'] and maps==T['attachment_maps'] and all(len(r['incident'])==3 for r in maps) and all(len(set(e)&set(TT))<=1 for e in E);cc=components(T['vertices'],res);assert len(cc)==24;allpairs=[q['pair'] for i in [1,2,3] for q in maps[i]['incident']];ports=set().union(*map(set,allpairs));owner={v:j for j,V in enumerate(cc) for v in V};tables=[];baseline=entries=enumerated=0
    say(kind='setup',tid=14,T=TT,vertices=T['vertices'],residual_edges=res,full_edges=E,attachment_maps=maps,components=cc,active_center_indices=[1,2,3],slice_masks=[0,2,4,6,8,10,12,14])
    for j,V in enumerate(cc):
        es=[e for e in res if set(e)<=set(V)];ps=sorted(set(V)&ports);local=[mask([V.index(v) for v in e]) for e in es];best=[len(V)+1]*(1<<len(ps));covers=[[] for u in best]
        for s in range(1<<len(V)):
            if not all(s&e for e in local):continue
            C=[v for i,v in enumerate(V) if s>>i&1];present=mask([i for i,v in enumerate(ps) if v in C]);u=present
            while True:
                if len(C)<best[u]:best[u]=len(C);covers[u]=[C]
                elif len(C)==best[u]:covers[u].append(C)
                if not u:break
                u=(u-1)&present
        rows=[dict(forced_mask=u,forced=[v for i,v in enumerate(ps) if u>>i&1],tau=best[u],minimum_covers=sorted(covers[u])) for u in range(len(best))];assert all(r['minimum_covers'] for r in rows);baseline+=best[0];entries+=len(rows);enumerated+=1<<len(V);record=dict(kind='physical_component',index=j,vertices=V,edges=es,ports=ps,forced_tables=rows,exhaustive_masks=1<<len(V));tables.append(record);say(**record)
    assert baseline==T['base_tau']==27
    A=tables[owner[6]];D7=tables[owner[7]];D10=tables[owner[10]];P=tables[owner[30]];assert A['ports']==[6,9] and [r['tau'] for r in A['forced_tables']]==[4,5,5,6] and D7['forced_tables'][0]['minimum_covers']==[[36]] and D10['forced_tables'][0]['minimum_covers']==[[40]] and not any({30,31}<=set(C) for C in P['forced_tables'][0]['minimum_covers']);routescount=0;costs=[];witnesses={}
    for s in [0,2,4,6,8,10,12,14]:
        active=[dict(center=TT[i],edge_index=q['edge_index'],edge=q['edge'],pair=q['pair']) for i in chosen(s) for q in maps[i]['incident']];pairs=[q['pair'] for q in active];route=[];best=1000;attaining=[];bestcover=None
        for bits in range(1<<len(pairs)):
            F={p[(bits>>i)&1] for i,p in enumerate(pairs)};total=0;C=[]
            for r in tables:
                u=mask([i for i,v in enumerate(r['ports']) if v in F]);row=r['forced_tables'][u];total+=row['tau'];C+=row['minimum_covers'][0]
            C=sorted(C);assert all(set(C)&set(e) for e in res+pairs);route.append([bits,mask(F),total]);routescount+=1
            if total<best:best=total;attaining=[bits];bestcover=C
            elif total==best:attaining.append(bits)
        r=cases[s];C=set(r['residual_cover']);FC=set(r['full_cover']);selected={TT[i] for i in chosen(s)};constraints=res+pairs;ints=sorted(set(mask(e) for e in constraints));ints=[e for e in ints if not any(d!=e and d&e==d for d in ints)];pin=sha256((json.dumps(ints,separators=(',',':'))+'\n').encode()).hexdigest();assert best==r['tau']==len(C)==len(r['residual_cover']) and C<=set(T['vertices']) and all(C&set(e) for e in constraints) and FC==C|(set(TT)-selected) and len(FC)==len(r['full_cover'])==9+27-r['credit'] and all(FC&set(e) for e in E) and pin==r['constraints_sha256_lf'] and r['extra']==best-27 and r['credit']==s.bit_count()-r['extra'];costs.append(r['extra']);witnesses[s]=C
        say(kind='slice_case',mask=s,selected_indices=chosen(s),selected_centers=sorted(selected),activated_pairs=active,all_endpoint_routes=route,attaining_route_masks=attaining,canonical_routed_cover=bestcover,tau=best,cost=r['extra'],credit=r['credit'],constraints_sha256_lf=pin,saved_residual_cover=r['residual_cover'],saved_full_cover=r['full_cover'],component_extra=[len(C&set(v['vertices']))-v['forced_tables'][0]['tau'] for v in tables])
    assert costs==[0,1,1,2,1,1,1,2] and routescount==729
    for before,after in [(8,10),(8,12),(2,10),(4,12),(10,14),(12,14),(6,14)]:
        C,D=witnesses[before],witnesses[after];say(kind='cover_exchange',before=before,after=after,remove=sorted(C-D),add=sorted(D-C),cost_before=cases[before]['extra'],cost_after=cases[after]['extra'],credit_before=cases[before]['credit'],credit_after=cases[after]['credit'],component_size_changes=[len(D&set(r['vertices']))-len(C&set(r['vertices'])) for r in tables])
    availability=[]
    for s in [10,12,14]:
        allowed=[v for v in cases if v&s==v];q=max(v.bit_count()-cases[v]['extra'] for v in allowed);z=max(v.bit_count() for v in allowed if cases[v]['extra']==0);qa=sorted(v for v in allowed if v.bit_count()-cases[v]['extra']==q);za=sorted(v for v in allowed if cases[v]['extra']==0 and v.bit_count()==z);assert (q,z)==(1,0);availability.append(dict(mask=s,Q=q,rZ=z,Q_attainers=qa,rZ_attainers=za))
    assert availability[-1]['Q_attainers']==[10,12,14];say(kind='controls_and_availability',states=availability,individual_costs=[cases[s]['extra'] for s in [2,4,8]],sharing_pair_costs=[cases[s]['extra'] for s in [10,12]],nonsharing_pair_cost=cases[6]['extra'],triple_cost=cases[14]['extra'],pairwise_sharing_does_not_imply_one_payment_triple=True,type0_zero_catch_up_imported=False,geometric_symmetry_claimed=False)
    say(kind='summary',physical_components=24,baseline=baseline,forced_port_table_entries=entries,component_exhaustive_masks=enumerated,endpoint_orientations=routescount,recertified_slice_minima=8,slice_masks=[0,2,4,6,8,10,12,14],slice_costs=costs,saved_cover_checks=8,cover_exchanges=7,minimal_paid_pairs_explained=2,other_component_explanations_open=14,full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='exact finite physical-component shared-payment mechanism;not universal recovery')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_shared_payment_io.py'))['run'](SELF,emit,{},'certificates')
