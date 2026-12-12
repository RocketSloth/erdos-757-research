#!/usr/bin/env python3
"""Primal-packing proof and actual compatible cover for the final two representative type10 quadruples."""
from pathlib import Path
from hashlib import sha256
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_final_quadruples.py';ALL='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl'
def say(**r):print(json.dumps(r,sort_keys=True))
def mask(S):return sum(1<<v for v in S)
def selected(s):return [i for i in range(9) if s>>i&1]
def components(V,E):
    todo=set(V);out=[]
    while todo:
        C={min(todo)}
        while True:
            D=C|set().union(*(set(e) for e in E if C&set(e)))
            if C==D:break
            C=D
        todo-=C;out.append(sorted(C))
    return out
def packing(E):
    best=[]
    for s in range(1<<len(E)):
        aa=[e for i,e in enumerate(E) if s>>i&1]
        if len(aa)>len(best) and sum(map(len,aa))==len(set().union(*map(set,aa))):best=aa
    return best
def one(free_centers,free_bits,s,payment,forcing,prepared_source,swap,expected_hits,certificate_rows=None):
    quad=s;block=sum(free_bits);SLICE=[v for v in range(512) if v&quad==v];free_pairs=sorted(block-b for b in free_bits)
    src=[json.loads(s) for s in (ROOT/ALL).read_bytes().splitlines()];E=src[0]['full_edges'];T=next(r for r in src if r['kind']=='maximum_T' and r['tid']==10);cases={r['bits']:r for r in src if r['kind']=='case' and r['tid']==10};TT=T['T'];assert TT==[5,8,11,13,16,20,21,28,32];assert len(free_bits)==len(set(free_bits))==3 and all(v>0 and v&(v-1)==0 and v!=64 for v in free_bits) and quad==block+64 and free_centers==[TT[v.bit_length()-1] for v in free_bits];res=[e for e in E if not set(e)&set(TT)];maps=[dict(center=v,incident=[dict(edge_index=i,edge=e,pair=sorted(set(e)-{v})) for i,e in enumerate(E) if v in e]) for v in TT];assert res==T['residual_edges'] and maps==T['attachment_maps'] and T['vertices']==sorted(set(range(101))-set(TT)) and all(len(m['incident'])==3 for m in maps) and all(len(set(e)&set(TT))<=1 for e in E);cc=components(T['vertices'],res);assert len(cc)==24;base=set(cases[0]['residual_cover']);prepared=(set(cases[prepared_source]['residual_cover'])-({31,53} if swap else set()))|({30,55} if swap else set());paid=prepared|{payment};assert paid==set(cases[s]['residual_cover']) and len(prepared)==len(base)==26;comp=[];count=enumerated=0
    for j,V in enumerate(cc):
        es=[e for e in res if set(e)<=set(V)];M=packing(es);C=sorted(prepared&set(V));assert len(M)==len(C) and all(set(C)&set(e) for e in es);count+=1;enumerated+=1<<len(es);comp.append(dict(index=j,vertices=V,edges=es,packing=M,source_edge_indices=[E.index(e) for e in M],minimum_cover=C,tau=len(C)))
    assert sum(r['tau'] for r in comp)==T['base_tau']==26;forced=[]
    for F in forcing:
        j=next(j for j,V in enumerate(cc) if F<=set(V));es=[e for e in comp[j]['edges'] if not set(e)&F];M=packing(es);lower=len(F)+len(M);assert lower==comp[j]['tau']+1;count+=1;enumerated+=1<<len(es);forced.append(dict(forced=sorted(F),component=j,packing=M,source_edge_indices=[E.index(e) for e in M],forced_lower=lower,baseline=comp[j]['tau']))
    active=[dict(center=m['center'],edge_index=q['edge_index'],edge=q['edge'],pair=q['pair']) for m in maps if m['center'] in free_centers+[21] for q in m['incident']];unhit=[a['pair'] for a in active if not prepared&set(a['pair'])];hits=[dict(center=a['center'],pair=a['pair'],hitting_vertices=sorted(paid&set(a['pair']))) for a in active];assert unhit==([[6,7],[7,30]] if payment==7 else [[9,10],[10,31]]) and [h['hitting_vertices'] for h in hits]==expected_hits
    alternate=None;transport=None
    A=(set(cases[34]['residual_cover'])-{31,53})|{30,55};B=A|{10};source_pairs=[q['pair'] for m in maps if m['center'] in [8,11,20,21] for q in m['incident']];failed=[q['pair'] for q in active if not B&set(q['pair'])];assert len(A)==26 and len(B)==27 and all(A&set(e) for e in res) and all(B&set(e) for e in res+source_pairs)
    if quad==102:
        assert not failed;alternate=dict(prepared=sorted(A),paid_cover=sorted(B),paid_point=10,source_free_pair=34,remove_from_saved=sorted(set(paid)-B),add_to_saved=sorted(B-set(paid)),hits=[dict(pair=q['pair'],hitting_vertices=sorted(B&set(q['pair']))) for q in active])
    else:
        assert quad==106 and failed==[[12,14]];transport=dict(source_input=ALL,source_free_pair=34,source_quadruple=102,target_quadruple=106,cover=sorted(B),residual_feasible=True,source_demands_feasible=True,unhit_target_pairs=failed)
    say(kind='model',tid=10,T=TT,vertices=T['vertices'],residual_edges=res,full_edges=E,attachment_maps=maps,components=comp,baseline=26,forced_obstruction_certificates=forced,all_quadruple_constraints=active,free_pair_covers={str(v):cases[v]['residual_cover'] for v in free_pairs},alternate_upper=alternate,retained_failed_transport=transport,prepared_baseline=sorted(prepared),paid_quadruple_cover=sorted(paid),baseline_path_swap=dict(before_mask=prepared_source,remove=[31,53] if swap else [],add=[30,55] if swap else []),prepared_unhit_pairs=unhit,quadruple_hits=hits)
    costs=[]
    for s in SLICE:
        r=cases[s];chosen={TT[i] for i in selected(s)};pairs=[q['pair'] for m in maps if m['center'] in chosen for q in m['incident']];constraints=res+pairs;ints=sorted(set(mask(e) for e in constraints));ints=[a for a in ints if not any(b!=a and b&a==b for b in ints)];digest=sha256((json.dumps(ints,separators=(',',':'))+'\n').encode()).hexdigest();C=set(r['residual_cover']);FC=set(r['full_cover']);f=int(bool(s&64) or s==block);assert r['tau']==26+f==len(C)==len(r['residual_cover']) and r['extra']==f and r['credit']==len(chosen)-f and C<=set(T['vertices']) and all(C&set(e) for e in constraints) and digest==r['constraints_sha256_lf'] and FC==C|(set(TT)-chosen) and len(FC)==len(r['full_cover'])==35-r['credit'] and all(FC&set(e) for e in E);costs.append(f);say(kind='slice_case',mask=s,selected_centers=sorted(chosen),activated_pairs=pairs,tau=r['tau'],cost=f,credit=r['credit'],residual_cover=r['residual_cover'],full_cover=r['full_cover'],constraints_sha256_lf=digest)
    for s in SLICE:
        aa=[a for a in SLICE if a&s==a];q=max(a.bit_count()-cases[a]['extra'] for a in aa);z=max(a.bit_count() for a in aa if cases[a]['extra']==0);qa=[a for a in aa if a.bit_count()-cases[a]['extra']==q];za=[a for a in aa if cases[a]['extra']==0 and a.bit_count()==z];assert q-z==int(s==quad);say(kind='availability',mask=s,available_centers=[TT[i] for i in selected(s)],Q=q,rZ=z,Q_attainers=qa,rZ_attainers=za,Q_attainer_centers=[[TT[i] for i in selected(a)] for a in qa],rZ_attainer_centers=[[TT[i] for i in selected(a)] for a in za])
    for before in [v for v in SLICE if v!=quad and cases[v]['extra']==1]:
        C=set(cases[before]['residual_cover']);assert len(C)==len(paid)==27;say(kind='exchange',before=before,after=quad,remove=sorted(C-paid),add=sorted(paid-C),residual_cost_change=0,credit_gain=cases[quad]['credit']-cases[before]['credit'])
    candidates=[('missing-paid-point',prepared),('wrong-free-pair',set(cases[34]['residual_cover'])|{7}),('z-only-source',set(cases[64]['residual_cover']))]
    for label,C in candidates:
        failed=[a['pair'] for a in active if not C&set(a['pair'])];assert failed;say(kind='retained_failed_cover',label=label,cover=sorted(C),residual_feasible=all(C&set(e) for e in res),unhit_quadruple_pairs=failed)
    summary=dict(kind='summary',components=24,baseline=26,packing_certificates=count,edge_subset_candidates=enumerated,forced_queries=len(forcing),slice_masks=SLICE,slice_costs=costs,recertified_slice_minima=16,saved_cover_checks=16,availability_states=16,quadruple_Q=3,quadruple_rZ=2,quadruple_Q_attainers=[quad],quadruple_rZ_attainers=free_pairs,baseline_path_swaps=int(swap),exact_exchanges=8,retained_failed_covers=3,retained_failed_transports=int(quad==106),alternate_upper_covers=int(quad==102),new_minimal_coalition_mechanisms=1,other_component_explanations_open=0,full_tau=31,maximumT=9,W=2821,full_ledger=5642,free_centers=free_centers,paid_point=payment,scope='conditional free-block criterion and two literal type10 quadruples;not universal recovery')
    say(**summary);return summary

def emit():
    rows=[one([8,11,20],[2,4,32],102,7,[{7},{10},{19},{30,31},{6,9,18}],36,False,[[7],[33],[39],[9],[34],[37],[18],[46],[49],[29],[7],[31]]),one([8,13,20],[2,8,32],106,7,[{7},{10},{14},{19},{30,31},{6,12,18}],40,False,[[7],[33],[39],[12],[41],[44],[18],[46],[49],[29],[7],[31]])]
    say(**combined(rows))


def combined(rows):
    assert [r['free_centers'] for r in rows]==[[8,11,20],[8,13,20]]
    return dict(kind='combined_summary',quadruples=2,comparison_occurrences=sum(len(r['slice_masks']) for r in rows),distinct_recertified_minima=len(set().union(*(set(r['slice_masks']) for r in rows))),component_occurrences=sum(r['components'] for r in rows),packing_certificates=sum(r['packing_certificates'] for r in rows),edge_subset_candidates=sum(r['edge_subset_candidates'] for r in rows),forced_queries=sum(r['forced_queries'] for r in rows),availability_occurrences=32,exact_exchanges=16,retained_failed_covers=6,retained_failed_transports=1,alternate_upper_covers=1,new_minimal_coalition_mechanisms=2,other_component_explanations_open=0,broader_assignments_open=True,paid_points=[7,7],baseline=26,full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='final two representative type10 QD1 mechanisms;cross-atlas consistency and broader recovery remain open')

if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_final_quadruples_io.py'))['run'](SELF,emit,{},'certificates')
