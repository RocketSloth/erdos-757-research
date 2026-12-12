#!/usr/bin/env python3
"""Literal component budgets and cover exchanges for the type0 slice."""
from pathlib import Path
from hashlib import sha256
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_cover_mechanism.py';ALL='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';PF='audits/phase28-rs0003-paid-factors/certificates.jsonl'
def say(**r):print(json.dumps(r,sort_keys=True))
def mask(C):return sum(1<<v for v in C)
def indices(s):return [i for i in range(9) if s>>i&1]
def connected(V,E):
    todo=set(V);out=[]
    while todo:
        C={min(todo)}
        while True:
            D=C|set().union(*(set(e) for e in E if C&set(e)))
            if D==C:break
            C=D
        todo-=C;out.append(sorted(C))
    return out
def optimum(V,E):
    es=[sum(1<<V.index(v) for v in e) for e in E];best=len(V)+1;covers=[]
    for s in range(1<<len(V)):
        if all(s&e for e in es):
            k=s.bit_count();C=[v for j,v in enumerate(V) if s>>j&1]
            if k<best:best=k;covers=[C]
            elif k==best:covers.append(C)
    return best,sorted(covers)
def emit():
    src=[json.loads(s) for s in (ROOT/ALL).read_bytes().splitlines()];pf=[json.loads(s) for s in (ROOT/PF).read_bytes().splitlines()];E=src[0]['full_edges'];Ts={r['tid']:r for r in src if r['kind']=='maximum_T'};cases={(r['tid'],r['bits']):r for r in src if r['kind']=='case'};reps={r['tid']:r for r in pf if r['kind']=='representative'};T=Ts[0];assert T['T']==[4,7,11,13,16,20,24,28,35];assert T['residual_edges']==[e for e in E if not set(e)&set(T['T'])];maps=[dict(center=v,incident=[dict(edge_index=i,edge=e,pair=sorted(set(e)-{v})) for i,e in enumerate(E) if v in e]) for v in T['T']];assert maps==T['attachment_maps'] and all(len(r['incident'])==3 for r in maps);cc=connected(T['vertices'],T['residual_edges']);assert len(cc)==24;say(kind='setup',tid=0,T=T['T'],vertices=T['vertices'],residual_edges=T['residual_edges'],attachment_maps=maps,full_edges=E,components=cc)
    baseline=0;minimum={};component_subsets=0
    for j,V in enumerate(cc):
        es=[e for e in T['residual_edges'] if set(e)<=set(V)];tau,covers=optimum(V,es);baseline+=tau;minimum[V[0]]=(tau,covers);component_subsets+=1<<len(V);say(kind='component',index=j,vertices=V,edges=es,tau=tau,minimum_covers=covers,exhaustive_masks=1<<len(V))
    assert baseline==T['base_tau']==26;A=cc[0];B=next(V for V in cc if 10 in V);D=next(V for V in cc if 8 in V);EE=next(V for V in cc if 14 in V);assert minimum[10]==(2,[[31,53]]) and minimum[8]==(1,[[33]]) and minimum[14]==(1,[[47]]) and minimum[5]==(0,[[]]);assert not any({9,12}<=set(C) or {3,6}<=set(C) for C in minimum[0][1]);U=sorted(set(A+D+[5]));assert not set(U)&set(B)
    for label,V,pairs,base in [('B-internal',B,[[21,30]],2),('U-two-demands',U,[[3,5],[6,8]],4)]:
        es=[e for e in T['residual_edges'] if set(e)<=set(V)];tau,covers=optimum(V,es+pairs);assert tau==base+1;say(kind='budget_region',label=label,vertices=V,residual_edges=es,activated_pairs=pairs,baseline=base,tau=tau,minimum_covers=covers,exhaustive_masks=1<<len(V))
    count=0
    def witness(t,s,role,context):
        nonlocal count
        r=Ts[t];TT=r['T'];C=cases[t,s];omitted={TT[i] for i in indices(s)};res=[e for e in E if not set(e)&set(TT)];active=[dict(center=v,edge_index=i,edge=e,pair=sorted(set(e)-{v})) for v in sorted(omitted) for i,e in enumerate(E) if v in e];constraints=res+[v['pair'] for v in active];integers=sorted(set(mask(e) for e in constraints));integers=[e for e in integers if not any(d!=e and d&e==d for d in integers)];digest=sha256((json.dumps(integers,separators=(',',':'))+'\n').encode()).hexdigest();RC=set(C['residual_cover']);FC=set(C['full_cover']);assert RC<=set(r['vertices']) and len(RC)==len(C['residual_cover'])==C['tau'] and all(RC&set(e) for e in constraints) and FC==RC|(set(TT)-omitted) and len(FC)==len(C['full_cover'])==9+r['base_tau']-C['credit'] and all(FC&set(e) for e in E) and digest==C['constraints_sha256_lf'] and C['extra']==C['tau']-r['base_tau'] and C['credit']==s.bit_count()-C['extra'];count+=1;out=dict(kind='cover_witness',tid=t,mask=s,role=role,context=context,selected_indices=indices(s),selected_centers=sorted(omitted),activated_pairs=active,tau=C['tau'],cost=C['extra'],credit=C['credit'],constraints_sha256_lf=digest,residual_cover=C['residual_cover'],full_cover=C['full_cover'],minimum_status='fresh component-budget lower bound' if t==0 and s<16 else 'inherited pinned source lower bound');say(**out);return out
    costs=[]
    for s in range(16):
        a,b,c,d=[(s>>i)&1 for i in range(4)];f=b*(1+a)+(1-b)*c*d;reason=['baseline26']+(['B-internal:+1'] if b else [])+(['U-two-demands:+1,disjoint from B'] if a and b else [])+(['zero-budget contradiction:forced9,12 in A'] if not b and c and d else []);assert cases[0,s]['extra']==f;witness(0,s,'all-four-center-slice',s);costs.append(f);say(kind='slice_minimum',mask=s,cost=f,tau=26+f,lower_bound_reasons=reason)
    states=[]
    for s in [14,15]:
        aa=[v for v in range(16) if v&s==v];q=max(v.bit_count()-costs[v] for v in aa);z=max(v.bit_count() for v in aa if costs[v]==0);qa=[v for v in aa if v.bit_count()-costs[v]==q];za=[v for v in aa if costs[v]==0 and v.bit_count()==z];assert q==reps[0]['Q'][s] and z==reps[0]['rZ'][s];row=dict(kind='availability',mask=s,available_centers=[T['T'][i] for i in indices(s)],Q=q,rZ=z,Q_attainers=qa,rZ_attainers=za);states.append(row);say(**row)
    assert states[0]['Q_attainers']==[14] and states[0]['rZ_attainers']==[4,8] and states[1]['Q_attainers']==[5,9,13,14,15] and states[1]['rZ_attainers']==[5,9]
    for before,after,label in [(12,14,'paid-cost-moves-A-to-B'),(4,5,'zero-catch-up-11'),(8,9,'zero-catch-up-13')]:
        C=set(cases[0,before]['residual_cover']);D2=set(cases[0,after]['residual_cover']);outside=set(T['vertices'])-set(A)-set(B);assert C&outside==D2&outside and len(C)==len(D2)
        if before==12:assert C&set(A)=={0,2,9,12} and D2&set(A)=={2,6,12} and C&set(B)=={31,53} and D2&set(B)=={10,30,55}
        else:assert C-D2=={0} and D2-C=={3} and C&set(B)==D2&set(B)
        say(kind='cover_exchange',label=label,before=before,after=after,residual_remove=sorted(C-D2),residual_add=sorted(D2-C),A_before=sorted(C&set(A)),A_after=sorted(D2&set(A)),B_before=sorted(C&set(B)),B_after=sorted(D2&set(B)),cost_before=cases[0,before]['extra'],cost_after=cases[0,after]['extra'],credit_before=cases[0,before]['credit'],credit_after=cases[0,after]['credit'])
    coalitions=zeroocc=0
    for t,r in reps.items():
        for m in r['minimal_coalitions']:
            s=m['mask'];assert m['Q']==s.bit_count()-1 and m['rZ']==s.bit_count()-2 and [a['mask'] for a in m['Q_attainers']]==[s] and cases[t,s]['extra']==1;literal=all(v in Ts[t]['T'] for v in [4,7,11,13]);assert literal==(t==0);coalitions+=1;say(kind='coalition_scope',tid=t,mask=s,literal_type0_context=literal,explanation='CM2-CM3 literal context verified' if literal else 'actual witnesses checked;component mechanism prospective',Q=m['Q'],rZ=m['rZ'])
            for role,key in [('minimal-paid','Q_attainers'),('minimal-zero','rZ_attainers')]:
                for a in m[key]:w=witness(t,a['mask'],role,s);assert (w['cost'],w['credit'])==(a['cost'],a['credit']);zeroocc+=role=='minimal-zero'
    ctrlV=[3,4,5];ctrlE=[[3,4],[3,5]];ctau,ccovers=optimum(ctrlV,ctrlE);assert ctau==1 and ccovers==[[3]];say(kind='controls',overlapping_regions=dict(vertices=ctrlV,pairs=ctrlE,individual_costs=[1,1],joint_tau=ctau,joint_minimum_covers=ccovers,invalid_sum=2),availability_vs_selection=dict(availability=15,all_selected_cost=costs[15],zero_optimum_selections=[5,9],zero_costs=[costs[5],costs[9]]),canonical_not_support=dict(canonical_A=minimum[0][1][0],supported_port=9,alternative=[0,2,9]),scope='abstract overlap control;actual availability/canonical controls;no new host claim')
    assert coalitions==17 and zeroocc==35 and count==68;say(kind='summary',components=24,component_baseline=baseline,component_exhaustive_masks=component_subsets,region_exhaustive_masks=(1<<9)+(1<<15),slice_optima_recertified=16,slice_costs=costs,availability_masks=[14,15],optional_credit=[2,2],zero_rank=[1,2],cover_exchanges=3,minimal_coalitions=coalitions,minimal_paid_occurrences=17,minimal_zero_occurrences=zeroocc,saved_cover_checks=count,literal_mechanisms_supplied=1,other_component_explanations_open=16,maximumT=9,full_tau=31,W=2821,full_ledger=5642,scope='bounded actual cover mechanism and conditional component budgets;not arbitrary-host recovery')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_cover_mechanism_io.py'))['run'](SELF,emit,{},'certificates')
