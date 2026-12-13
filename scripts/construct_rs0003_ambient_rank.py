"""Local two-block rank guard, one-payment impossibility and a higher-order control."""
from pathlib import Path
from itertools import combinations
from hashlib import sha256
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_ambient_rank_io import run
R=Path(__file__).resolve().parents[1]
def emit(r):print(json.dumps(r,sort_keys=True,separators=(',',':')))
def main():
    rows=[json.loads(s) for s in (R/'audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl').read_bytes().splitlines()];full=rows[0]['full_edges'];model=next(r for r in rows if r['kind']=='maximum_T' and r['tid']==10);cases={r['bits']:r for r in rows if r['kind']=='case' and r['tid']==10};T=model['T']
    old=[json.loads(s) for s in (R/'audits/phase28-rs0003-repair-template/certificates.jsonl').read_bytes().splitlines()];target=old[80];assert (target['tid'],target['minimal_mask'],target['availability_mask'],target['selected_mask'])==(10,67,79,71)
    groups=[{v} for v in model['vertices']]
    for edge in model['residual_edges']:
        hit=[g for g in groups if g&set(edge)];new=set().union(*hit);groups=[g for g in groups if not g&set(edge)]+[new]
    groups.sort(key=lambda g:min(g));certificates=[];cover_candidates=0;packing_candidates=0
    def cert(vs,edges,F,label):
        nonlocal cover_candidates,packing_candidates
        vs=sorted(vs);F=set(F);best=None
        for n in range(len(F),len(vs)+1):
            for c in combinations(vs,n):
                cover_candidates+=1
                if F<=set(c) and all(set(e)&set(c) for e in edges):best=list(c);break
            if best is not None:break
        rem=[e for e in edges if not set(e)&F];packing=[]
        for mask in range(1<<len(rem)):
            packing_candidates+=1;es=[e for i,e in enumerate(rem) if mask>>i&1];flat=[v for e in es for v in e]
            if len(flat)==len(set(flat)) and len(es)>len(packing):packing=es
        assert len(best)==len(F)+len(packing)
        r=dict(kind='lower_certificate',label=label,vertices=vs,edges=edges,forced=sorted(F),cover=best,packing=packing,tau=len(best));certificates.append(r);emit(r);return r
    emit(dict(kind='setup',tid=10,T=T,vertices=model['vertices'],residual_edges=model['residual_edges'],attachment_maps=model['attachment_maps'],full_edges=full,source_base='a132f4d129e3ec4daf57bd5a6e7117a3175ebbb6',target=dict(M=67,S=71,A=79),geometry='Inherited PR87,not rerun'))
    base=[]
    for i,vs in enumerate(groups):base.append(cert(vs,[e for e in model['residual_edges'] if set(e)<=vs],[],f'component-{i}'))
    assert len(base)==24 and sum(r['tau'] for r in base)==26
    def at(v):return next((i,g) for i,g in enumerate(groups) if v in g)
    queries=[('unsupported4',4,[4],1),('unsupported7',7,[7],2),('unsupported10',10,[10],2),('unsupported14',14,[14],2),('unsupported17',17,[17],2),('core3-6',3,[3,6],4),('core9-12',9,[9,12],4),('path30-31',30,[30,31],3),('core3-6-9-12',3,[3,6,9,12],5),('core6-9-12',6,[6,9,12],4),('core3-9-12',3,[3,9,12],4),('core3-6-12',3,[3,6,12],4),('core3-6-9',3,[3,6,9],4),('core3-9-15',3,[3,9,15],4)]
    for label,v,F,value in queries:
        i,vs=at(v);r=cert(vs,[e for e in model['residual_edges'] if set(e)<=vs],F,label);assert r['tau']==value
    assert len({at(v)[0] for v in [4,7,10,14]})==4 and all(at(v)[0]!=at(3)[0] for v in [4,7,10,14])
    def pairs(s):return [x['pair'] for i,a in enumerate(model['attachment_maps']) if s>>i&1 for x in a['incident']]
    assert [3,4] in pairs(1) and [6,7] in pairs(2) and [9,10] in pairs(4) and [12,14] in pairs(8) and [7,30] in pairs(64) and [10,31] in pairs(64) and [15,17] in pairs(16)
    emit(dict(kind='local_hypotheses',blocked_baseline_points=[4,7,10,14],forced_free_points=[3,6,9,12],free_forcing_pairs=[[3,4],[6,7],[9,10],[12,14]],pair_obstructions=[3,12],paid_singleton=64,quartet_mask=15,quartet_zero_outside_budget_core_lower=5,quartet_one_outside_payment_core_lowers=[4,4,4,4],zero_upper_masks=[5,6,9,10],one_paid_maximal_upper_masks=[71,75,77,78],two_paid_full_upper_mask=79))
    # Under excess<=1, either all outside components are baseline or only one
    # unsupported endpoint may be paid;the forced core costs exclude both cases.
    assert next(r for r in certificates if r['label']=='core3-6-9-12')['tau']==5
    for label in ['core6-9-12','core3-9-12','core3-6-12','core3-6-9']:assert next(r for r in certificates if r['label']==label)['tau']==4
    masks=sorted({s for s in range(512) if s&~79==0}|{s for s in range(512) if s&~21==0});cost={}
    for s in masks:
        r=cases[s];cost[s]=r['extra'];cover=r['residual_cover'];selected=[v for i,v in enumerate(T) if s>>i&1]
        assert r['tau']==26+r['extra'] and r['credit']==s.bit_count()-r['extra'] and len(cover)==len(set(cover))==r['tau'] and set(cover)<=set(model['vertices']) and all(set(e)&set(cover) for e in model['residual_edges']+pairs(s))
        assert r['full_cover']==sorted(set(cover)|(set(T)-set(selected))) and all(set(e)&set(r['full_cover']) for e in full)
        es=sorted(set(sum(1<<v for v in e) for e in model['residual_edges']+pairs(s)));minimal=[e for e in es if not any(d!=e and d&e==d for d in es)];assert sha256((json.dumps(minimal,separators=(',',':'))+'\n').encode()).hexdigest()==r['constraints_sha256_lf']
        if s&~79==0:
            predicted=2 if s&15==15 else int(bool(s&64) or s&3==3 or s&12==12);assert cost[s]==predicted
        emit(dict(kind='minimum',mask=s,selected_centers=selected,tau=r['tau'],cost=cost[s],credit=r['credit'],residual_cover=cover,full_cover=r['full_cover'],constraints_sha256_lf=r['constraints_sha256_lf'],domain='A79' if s&~79==0 else 'higher-order-control21'))
    for A in [s for s in masks if s&~79==0]:
        ss=[s for s in masks if s&A==s];q=max(s.bit_count()-cost[s] for s in ss);z=max(s.bit_count() for s in ss if cost[s]==0)
        emit(dict(kind='availability',mask=A,Q=q,rZ=z,Q_attainers=[s for s in ss if s.bit_count()-cost[s]==q],rZ_attainers=[s for s in ss if cost[s]==0 and s.bit_count()==z]))
    circuits=[s for s in masks if s&~79==0 and cost[s]>0 and all(cost[q]==0 for q in masks if q&s==q and q!=s)];assert circuits==[3,12,64] and [s for s in masks if s&~79==0 and cost[s]==0 and s.bit_count()==2]==[5,6,9,10]
    assert cost[71]==1 and cost[79]==2 and cases[71]['residual_cover']==target['new_cover']
    selected=cases[71]['residual_cover'];miss=[p for p in pairs(8) if not set(p)&set(selected)];assert miss==[[12,14]]
    emit(dict(kind='availability_selection_distinction',availability=79,selected=71,unused=8,selected_cover=selected,selected_full_cover=cases[71]['full_cover'],selected_cost=1,all_available_selected_cost=2,unused_demands_not_required=miss))
    assert cost[13]==1 and cost[5]==cost[17]==cost[20]==0 and cost[21]==1
    emit(dict(kind='incomplete_pair_guard_failure',omitted_blocker=12,candidate_zero_mask=13,actual_cost=1,reason='Avoids singleton21 and pair5,8,but contains pair11,13'))
    emit(dict(kind='higher_order_control',tid=10,mask=21,centers=[5,11,16],all_pair_masks=[5,17,20],pair_costs=[cost[s] for s in [5,17,20]],triple_cost=cost[21],baseline_blocked_points=[4,10,17],forced_core_points=[3,9,15],core_lower=4,core_baseline=3,scope='Actual separate slice;pairwise-only conflict model fails here,not in A79'))
    emit(dict(kind='summary',ambient_domain=79,ambient_slice_minima=32,higher_order_slice_minima=8,distinct_fresh_minima=len(masks),physical_components=24,forced_queries=len(queries),primal_packing_certificates=len(certificates),cover_candidates=cover_candidates,packing_candidates=packing_candidates,availability_states=32,minimal_positive_masks=circuits,zero_rank=2,zero_rank_attainers=[5,6,9,10],optional_credit=3,Q_attainers=[71,75,77,78,79],full_selected_cost=2,selected71_cost=1,higher_order_controls=1,incomplete_guard_failures=1,geometry='Inherited,not rerun',universal_recovery=False,assignments_complete=False))
if __name__=='__main__':run('scripts/construct_rs0003_ambient_rank.py',main,{},'certificates')
