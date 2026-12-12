#!/usr/bin/env python3
"""Primal/disjoint-edge certificates for the actual common paid-pair kernel."""
from pathlib import Path
from hashlib import sha256
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_common_kernel.py';ALL='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';MODELS=[(14,[0,2,8,10]),(35,[0,1,32,33]),(39,[0,1,4,5])]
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
        chosen=[e for i,e in enumerate(E) if s>>i&1]
        if len(chosen)>len(best) and sum(map(len,chosen))==len(set().union(*map(set,chosen))):best=chosen
    return best
def emit():
    src=[json.loads(s) for s in (ROOT/ALL).read_bytes().splitlines()];E=src[0]['full_edges'];ts={r['tid']:r for r in src if r['kind']=='maximum_T'};cases={(r['tid'],r['bits']):r for r in src if r['kind']=='case'};totalcomponents=packings=enumerated=0;baselines=[];largest=[];hitting=[]
    say(kind='setup',models=[dict(tid=t,slice_masks=ss) for t,ss in MODELS],full_edges=E,parameters=dict(x=8,y=21,u=6,v=7,w=10,p=30,q=31))
    for t,ss in MODELS:
        T=ts[t];TT=T['T'];res=[e for e in E if not set(e)&set(TT)];maps=[dict(center=v,incident=[dict(edge_index=i,edge=e,pair=sorted(set(e)-{v})) for i,e in enumerate(E) if v in e]) for v in TT];assert res==T['residual_edges'] and maps==T['attachment_maps'] and T['vertices']==sorted(set(range(101))-set(TT)) and all(len(m['incident'])==3 for m in maps) and all(len(set(e)&set(TT))<=1 for e in E);cc=components(T['vertices'],res);assert len(cc)==24;base=set(cases[t,0]['residual_cover']);pair=set(cases[t,ss[-1]]['residual_cover']);assert pair==base|{7};comp=[]
        for j,V in enumerate(cc):
            es=[e for e in res if set(e)<=set(V)];M=packing(es);C=sorted(base&set(V));assert len(M)==len(C) and all(set(C)&set(e) for e in es);enumerated+=1<<len(es);totalcomponents+=1;packings+=1;comp.append(dict(index=j,vertices=V,edges=es,packing=M,source_edge_indices=[E.index(e) for e in M],minimum_cover=C,tau=len(C)))
        baseline=sum(r['tau'] for r in comp);assert baseline==T['base_tau'];baselines.append(baseline);largest.append(max(map(len,cc)));forced=[]
        for F in [{6},{7},{10},{30,31}]:
            j=next(j for j,V in enumerate(cc) if F<=set(V));r=comp[j];es=[e for e in r['edges'] if not set(e)&F];M=packing(es);lower=len(F)+len(M);assert lower==r['tau']+1;packings+=1;enumerated+=1<<len(es);forced.append(dict(forced=sorted(F),component=j,packing=M,source_edge_indices=[E.index(e) for e in M],forced_lower=lower,baseline=r['tau']))
        active=[dict(center=m['center'],edge_index=q['edge_index'],edge=q['edge'],pair=q['pair']) for m in maps if m['center'] in [8,21] for q in m['incident']];assert [a['pair'] for a in active]==[[6,7],[22,33],[24,39],[4,29],[7,30],[10,31]];unhit=[a['pair'] for a in active if not base&set(a['pair'])];assert unhit==[[6,7],[7,30]];hits=[dict(center=a['center'],pair=a['pair'],hitting_vertices=sorted(pair&set(a['pair']))) for a in active];hitting.append(hits);owner7=next(j for j,V in enumerate(cc) if 7 in V);assert cc[owner7]==[7,23,36,61,62] and comp[owner7]['minimum_cover']==[36] and sorted(pair&set(cc[owner7]))==[7,36]
        say(kind='model',tid=t,T=TT,vertices=T['vertices'],residual_edges=res,attachment_maps=maps,components=comp,baseline=baseline,largest_component=max(map(len,cc)),forced_exclusion_certificates=forced,all_pair_constraints=active,baseline_cover=sorted(base),paid_pair_cover=sorted(pair),baseline_unhit_pairs=unhit,pair_hits=hits,paid_component=owner7,component_extra=[len(pair&set(r['vertices']))-r['tau'] for r in comp])
        for s in ss:
            r=cases[t,s];chosen={TT[i] for i in selected(s)};pairs=[q['pair'] for m in maps if m['center'] in chosen for q in m['incident']];constraints=res+pairs;ints=sorted(set(mask(e) for e in constraints));ints=[a for a in ints if not any(b!=a and b&a==b for b in ints)];digest=sha256((json.dumps(ints,separators=(',',':'))+'\n').encode()).hexdigest();C=set(r['residual_cover']);FC=set(r['full_cover']);f=0 if s==0 else 1;assert r['extra']==f and r['tau']==baseline+f==len(C)==len(r['residual_cover']) and C<=set(T['vertices']) and all(C&set(e) for e in constraints) and digest==r['constraints_sha256_lf'] and r['credit']==len(chosen)-f and FC==C|(set(TT)-chosen) and len(FC)==len(r['full_cover'])==9+baseline-r['credit'] and all(FC&set(e) for e in E)
            say(kind='slice_case',tid=t,mask=s,selected_centers=sorted(chosen),activated_pairs=pairs,tau=r['tau'],cost=f,credit=r['credit'],residual_cover=r['residual_cover'],full_cover=r['full_cover'],constraints_sha256_lf=digest,lower_reason='component primal-packing baseline' if not s else 'CK1 blocked ports and P forced-pair obstruction')
        for b,a in [(ss[1],ss[3]),(ss[2],ss[3])]:
            C=set(cases[t,b]['residual_cover']);D=set(cases[t,a]['residual_cover']);say(kind='exchange',tid=t,before=b,after=a,remove=sorted(C-D),add=sorted(D-C),residual_cost_change=len(D)-len(C),credit_gain=cases[t,a]['credit']-cases[t,b]['credit'])
    assert baselines==[27,25,27] and largest==[15,19,25] and hitting[0]==hitting[1]==hitting[2];controlcover=sorted(set(cases[14,10]['residual_cover'])|{101});say(kind='outside_compatibility_countercontrol',source_tid=14,abstract_fresh_isolates=[101,102],extra_required_pair=[101,102],old_excess=1,extended_excess_lower=2,extended_excess_upper=2,attaining_cover=controlcover,blocked_port_hypotheses_retained=True,outside_compatible_cover_hypothesis_fails=True,scope='abstract extra-demand extension;not degree-three/arithmetic host')
    say(kind='summary',models=3,physical_component_occurrences=totalcomponents,packing_certificates=packings,edge_subset_candidates=enumerated,baselines=baselines,largest_components=largest,comparison_minima_recertified=12,new_type35_39_minima=8,cost_table=[0,1,1,1],forced_exclusion_certificates=12,saved_cover_checks=12,actual_exchanges=6,new_minimal_coalition_mechanisms=2,other_component_explanations_open=12,residual_isomorphism_claimed=False,full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='conditional common physical kernel and exact three-residual comparison;not universal recovery')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_common_kernel_io.py'))['run'](SELF,emit,{},'certificates')
