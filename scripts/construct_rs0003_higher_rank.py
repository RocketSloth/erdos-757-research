"""One local higher-order rank guard with physical primal/packing/budget certificates."""
from pathlib import Path
from itertools import combinations
from hashlib import sha256
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_higher_rank_io import run
R=Path(__file__).resolve().parents[1]
def emit(r):print(json.dumps(r,sort_keys=True,separators=(',',':')))
def main():
    inp=json.loads((R/'audits/phase28-rs0003-ambient-rank/next-higher-rank-inputs.json').read_bytes());assert inp['first_higher_order_target']['tid']==10 and inp['first_higher_order_target']['availability_mask']==87
    rows=[json.loads(s) for s in (R/'audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl').read_bytes().splitlines()];full=rows[0]['full_edges'];model=next(r for r in rows if r['kind']=='maximum_T' and r['tid']==10);cases={r['bits']:r for r in rows if r['kind']=='case' and r['tid']==10};T=model['T']
    groups=[{v} for v in model['vertices']]
    for e in model['residual_edges']:
        hit=[g for g in groups if g&set(e)];new=set().union(*hit);groups=[g for g in groups if not g&set(e)]+[new]
    groups.sort(key=lambda g:min(g));certificates=[];cover_candidates=0;packing_candidates=0
    def cert(vs,edges,F,label):
        nonlocal cover_candidates,packing_candidates
        vs=sorted(vs);F=set(F);cover=None
        for n in range(len(F),len(vs)+1):
            for c in combinations(vs,n):
                cover_candidates+=1
                if F<=set(c) and all(set(e)&set(c) for e in edges):cover=list(c);break
            if cover is not None:break
        rem=[e for e in edges if not set(e)&F];packing=[]
        for s in range(1<<len(rem)):
            packing_candidates+=1;es=[e for i,e in enumerate(rem) if s>>i&1];flat=[v for e in es for v in e]
            if len(flat)==len(set(flat)) and len(es)>len(packing):packing=es
        assert cover is not None and len(cover)==len(F)+len(packing)
        r=dict(kind='lower_certificate',label=label,vertices=vs,edges=edges,forced=sorted(F),cover=cover,packing=packing,tau=len(cover));certificates.append(r);emit(r);return r
    emit(dict(kind='setup',tid=10,T=T,vertices=model['vertices'],residual_edges=model['residual_edges'],attachment_maps=model['attachment_maps'],full_edges=full,source_base='5903f443cb68badc1edf48636abed84c396c5fdb',target=dict(M=67,S=71,A=87,unused=16),geometry='Inherited PR87,not rerun'))
    base=[]
    for i,vs in enumerate(groups):base.append(cert(vs,[e for e in model['residual_edges'] if set(e)<=vs],[],f'component-{i}'))
    assert len(base)==24 and sum(r['tau'] for r in base)==26
    def at(v):return next((i,g) for i,g in enumerate(groups) if v in g)
    queries=[('unsupported4',4,[4],1),('unsupported7',7,[7],2),('unsupported10',10,[10],2),('unsupported17',17,[17],2),('core3-6',3,[3,6],4),('core3-9-15',3,[3,9,15],4),('core6-9-15',6,[6,9,15],4),('path30-31',30,[30,31],3),('core3-6-9-15',3,[3,6,9,15],5),('core3-6-15',3,[3,6,15],4),('core3-6-9',3,[3,6,9],4)]
    for label,v,F,value in queries:
        i,vs=at(v);r=cert(vs,[e for e in model['residual_edges'] if set(e)<=vs],F,label);assert r['tau']==value
    assert len({at(v)[0] for v in [4,7,10,17]})==4 and all(at(v)[0]!=at(3)[0] for v in [4,7,10,17])
    def pairs(s):return [x['pair'] for i,a in enumerate(model['attachment_maps']) if s>>i&1 for x in a['incident']]
    for s,p in [(1,[3,4]),(2,[6,7]),(4,[9,10]),(16,[15,17]),(64,[7,30]),(64,[10,31])]:assert p in pairs(s)
    emit(dict(kind='local_hypotheses',blocked_baseline_points=[4,7,10,17],forcing_pairs=[[3,4],[6,7],[9,10],[15,17]],pair_circuit=3,triple_circuits=[21,22],paid_singleton=64,zero_pair_upper_masks=[5,6,17,18,20],one_paid_maximal_upper_masks=[71,83,85,86],quartet_mask=23,full_mask=87,quartet_zero_outside_core_lower=5,quartet_one_outside_core_lowers=[4,4,4,4]))
    masks=[s for s in range(512) if s&~87==0];cost={}
    for s in masks:
        src=cases[s];cost[s]=src['extra'];pred=2 if s&23==23 else int(bool(s&64) or s&3==3 or s&21==21 or s&22==22);assert cost[s]==pred and src['tau']==26+pred and src['credit']==s.bit_count()-pred
        cover=src['residual_cover'];selected=[v for i,v in enumerate(T) if s>>i&1];assert len(cover)==len(set(cover))==src['tau'] and set(cover)<=set(model['vertices']) and all(set(e)&set(cover) for e in model['residual_edges']+pairs(s))
        assert src['full_cover']==sorted(set(cover)|(set(T)-set(selected))) and all(set(e)&set(src['full_cover']) for e in full)
        es=sorted(set(sum(1<<v for v in e) for e in model['residual_edges']+pairs(s)));minimal=[e for e in es if not any(d!=e and d&e==d for d in es)];assert sha256((json.dumps(minimal,separators=(',',':'))+'\n').encode()).hexdigest()==src['constraints_sha256_lf']
        emit(dict(kind='minimum',mask=s,selected_centers=selected,tau=src['tau'],cost=cost[s],credit=src['credit'],residual_cover=cover,full_cover=src['full_cover'],constraints_sha256_lf=src['constraints_sha256_lf']))
    for A in masks:
        ss=[s for s in masks if s&A==s];q=max(s.bit_count()-cost[s] for s in ss);z=max(s.bit_count() for s in ss if cost[s]==0)
        emit(dict(kind='availability',mask=A,Q=q,rZ=z,Q_attainers=[s for s in ss if s.bit_count()-cost[s]==q],rZ_attainers=[s for s in ss if cost[s]==0 and s.bit_count()==z]))
    circuits=[s for s in masks if cost[s]>0 and all(cost[q]==0 for q in masks if q&s==q and q!=s)];assert circuits==[3,21,22,64]
    assert [s for s in masks if cost[s]==0 and s.bit_count()==2]==[5,6,17,18,20] and cost[71]==1 and cost[87]==2
    for s,ps,F in [(21,[5,17,20],[3,9,15]),(22,[6,18,20],[6,9,15])]:
        assert cost[s]==1 and all(cost[p]==0 for p in ps);emit(dict(kind='pairwise_zero_failure',mask=s,centers=[v for i,v in enumerate(T) if s>>i&1],all_pair_masks=ps,pair_costs=[cost[p] for p in ps],actual_cost=1,forced_core=F,forced_core_lower=4,baseline_core=3))
    assert cost[20]==0;emit(dict(kind='inapplicable_transferred_pair_blocker',candidate_blocker=20,centers=[11,16],actual_cost=0,witness=cases[20]['residual_cover'],reason='A79 blocker11,13 cannot be relabeled as11,16 without checking its hypothesis'))
    miss=[p for p in pairs(16) if not set(p)&set(cases[71]['residual_cover'])];assert miss==[[15,17]]
    emit(dict(kind='availability_selection_distinction',availability=87,selected=71,unused=16,selected_cover=cases[71]['residual_cover'],selected_full_cover=cases[71]['full_cover'],unused_pairs_not_required=miss,selected_cost=1,full_selected_cost=2))
    emit(dict(kind='summary',ambient_domain=87,physical_components=24,forced_queries=len(queries),primal_packing_certificates=len(certificates),cover_candidates=cover_candidates,packing_candidates=packing_candidates,fresh_minima=32,availability_states=32,minimal_positive_masks=circuits,zero_rank=2,zero_rank_attainers=[5,6,17,18,20],optional_credit=3,Q_attainers=[71,83,85,86,87],full_selected_cost=2,selected71_cost=1,pairwise_zero_failures=2,inapplicable_pair_blockers=1,geometry='Inherited,not rerun',universal_recovery=False,assignments_complete=False))
if __name__=='__main__':run('scripts/construct_rs0003_higher_rank.py',main,{},'certificates')
