#!/usr/bin/env python3
"""Primal-packing proof and actual compatible cover for the two sibling type35 triples."""
from pathlib import Path
from hashlib import sha256
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_sibling_triples.py';ALL='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl'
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
def one(y,port,alt,b,s,outer_hits,certificate_rows=None):
    SLICE=[0,2,b,2+b,32,34,32+b,s];triple=s
    src=[json.loads(s) for s in (ROOT/ALL).read_bytes().splitlines()];E=src[0]['full_edges'];T=next(r for r in src if r['kind']=='maximum_T' and r['tid']==35);cases={r['bits']:r for r in src if r['kind']=='case' and r['tid']==35};TT=T['T'];assert TT==[8,11,13,16,20,21,28,32,35];res=[e for e in E if not set(e)&set(TT)];maps=[dict(center=v,incident=[dict(edge_index=i,edge=e,pair=sorted(set(e)-{v})) for i,e in enumerate(E) if v in e]) for v in TT];assert res==T['residual_edges'] and maps==T['attachment_maps'] and T['vertices']==sorted(set(range(101))-set(TT)) and all(len(m['incident'])==3 for m in maps) and all(len(set(e)&set(TT))<=1 for e in E);cc=components(T['vertices'],res);assert len(cc)==24;base=set(cases[0]['residual_cover']);prepared=(set(cases[b]['residual_cover'])-{31,53})|{30,55};paid=prepared|{10};assert paid==set(cases[s]['residual_cover']) and len(prepared)==len(base)==25;comp=[];count=enumerated=0
    for j,V in enumerate(cc):
        es=[e for e in res if set(e)<=set(V)];M=packing(es);C=sorted(prepared&set(V));assert len(M)==len(C) and all(set(C)&set(e) for e in es);count+=1;enumerated+=1<<len(es);comp.append(dict(index=j,vertices=V,edges=es,packing=M,source_edge_indices=[E.index(e) for e in M],minimum_cover=C,tau=len(C)))
    assert sum(r['tau'] for r in comp)==T['base_tau']==25;forced=[]
    for F in [{10},{alt},{7},{30,31},{9,port}]:
        j=next(j for j,V in enumerate(cc) if F<=set(V));es=[e for e in comp[j]['edges'] if not set(e)&F];M=packing(es);lower=len(F)+len(M);assert lower==comp[j]['tau']+1;count+=1;enumerated+=1<<len(es);forced.append(dict(forced=sorted(F),component=j,packing=M,source_edge_indices=[E.index(e) for e in M],forced_lower=lower,baseline=comp[j]['tau']))
    active=[dict(center=m['center'],edge_index=q['edge_index'],edge=q['edge'],pair=q['pair']) for m in maps if m['center'] in [11,y,21] for q in m['incident']];unhit=[a['pair'] for a in active if not prepared&set(a['pair'])];hits=[dict(center=a['center'],pair=a['pair'],hitting_vertices=sorted(paid&set(a['pair']))) for a in active];assert unhit==[[9,10],[10,31]] and [h['hitting_vertices'] for h in hits]==[[10],[34],[37],[port],[outer_hits[0]],[outer_hits[1]],[29],[30],[10]]
    say(kind='model',tid=35,T=TT,vertices=T['vertices'],residual_edges=res,full_edges=E,attachment_maps=maps,components=comp,baseline=25,forced_obstruction_certificates=forced,all_triple_constraints=active,free_singleton_covers={str(s):cases[s]['residual_cover'] for s in [2,b]},prepared_baseline=sorted(prepared),paid_triple_cover=sorted(paid),baseline_path_swap=dict(before_mask=b,remove=[31,53],add=[30,55]),prepared_unhit_pairs=unhit,triple_hits=hits)
    costs=[]
    for s in SLICE:
        r=cases[s];chosen={TT[i] for i in selected(s)};pairs=[q['pair'] for m in maps if m['center'] in chosen for q in m['incident']];constraints=res+pairs;ints=sorted(set(mask(e) for e in constraints));ints=[a for a in ints if not any(b!=a and b&a==b for b in ints)];digest=sha256((json.dumps(ints,separators=(',',':'))+'\n').encode()).hexdigest();C=set(r['residual_cover']);FC=set(r['full_cover']);f=int(s not in [0,2,b]);assert r['tau']==25+f==len(C)==len(r['residual_cover']) and r['extra']==f and r['credit']==len(chosen)-f and C<=set(T['vertices']) and all(C&set(e) for e in constraints) and digest==r['constraints_sha256_lf'] and FC==C|(set(TT)-chosen) and len(FC)==len(r['full_cover'])==34-r['credit'] and all(FC&set(e) for e in E);costs.append(f);say(kind='slice_case',mask=s,selected_centers=sorted(chosen),activated_pairs=pairs,tau=r['tau'],cost=f,credit=r['credit'],residual_cover=r['residual_cover'],full_cover=r['full_cover'],constraints_sha256_lf=digest)
    for s in SLICE:
        aa=[a for a in SLICE if a&s==a];q=max(a.bit_count()-cases[a]['extra'] for a in aa);z=max(a.bit_count() for a in aa if cases[a]['extra']==0);qa=[a for a in aa if a.bit_count()-cases[a]['extra']==q];za=[a for a in aa if cases[a]['extra']==0 and a.bit_count()==z];assert q-z==int(s==triple);say(kind='availability',mask=s,available_centers=[TT[i] for i in selected(s)],Q=q,rZ=z,Q_attainers=qa,rZ_attainers=za,Q_attainer_centers=[[TT[i] for i in selected(a)] for a in qa],rZ_attainer_centers=[[TT[i] for i in selected(a)] for a in za])
    for before in [2+b,34,32+b,32]:
        C=set(cases[before]['residual_cover']);assert len(C)==len(paid)==26;say(kind='exchange',before=before,after=triple,remove=sorted(C-paid),add=sorted(paid-C),residual_cost_change=0,credit_gain=cases[triple]['credit']-cases[before]['credit'])
    candidates=[('no-path-swap',set(cases[b]['residual_cover'])|{10}),('wrong-free-baseline',(set(cases[2]['residual_cover'])-{31,53})|{30,55,10}),('z-only-source',set(cases[32]['residual_cover']))]
    for label,C in candidates:
        failed=[a['pair'] for a in active if not C&set(a['pair'])];assert failed;say(kind='retained_failed_cover',label=label,cover=sorted(C),residual_feasible=all(C&set(e) for e in res),unhit_triple_pairs=failed)
    summary=dict(kind='summary',components=24,baseline=25,packing_certificates=count,edge_subset_candidates=enumerated,forced_queries=5,slice_masks=SLICE,slice_costs=costs,recertified_slice_minima=8,saved_cover_checks=8,availability_states=8,triple_Q=2,triple_rZ=1,triple_Q_attainers=[triple],triple_rZ_attainers=[2,b],baseline_path_swaps=1,exact_exchanges=4,retained_failed_covers=3,new_minimal_coalition_mechanisms=1,other_component_explanations_open=8,full_tau=31,maximumT=9,W=2821,full_ledger=5642,free_center=y,core_port=port,unsupported_alternative=alt,scope='conditional FT1 and finite sibling mechanism;not universal recovery')
    say(**summary);return summary

def emit():
    rows=[one(16,15,17,8,42,[42,48]),one(20,18,19,16,50,[46,49])]
    say(**combined(rows))


def combined(rows):
    assert [r['free_center'] for r in rows]==[16,20]
    return dict(kind='combined_summary',siblings=2,comparison_occurrences=16,distinct_recertified_minima=12,new_distinct_minima=8,component_occurrences=sum(r['components'] for r in rows),packing_certificates=sum(r['packing_certificates'] for r in rows),edge_subset_candidates=sum(r['edge_subset_candidates'] for r in rows),forced_queries=10,availability_occurrences=16,exact_exchanges=8,retained_failed_covers=6,new_minimal_coalition_mechanisms=2,other_component_explanations_open=8,finite_family_free_centers=[13,16,20],finite_family_core_ports=[12,15,18],family_scope='three checked literal instances of FT1;no core automorphism or arbitrary-host assertion',full_tau=31,maximumT=9,W=2821,full_ledger=5642)

if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_sibling_triples_io.py'))['run'](SELF,emit,{},'certificates')
