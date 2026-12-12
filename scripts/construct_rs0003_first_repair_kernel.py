"""Literal one-point core exchange, primal/packing lower certificates and the16-state slice."""
from pathlib import Path
from itertools import combinations
from hashlib import sha256
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_first_repair_kernel_io import run
R=Path(__file__).resolve().parents[1];ALL='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl'
def out(r):print(json.dumps(r,sort_keys=True,separators=(',',':')))
def read(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
def main():
    rows=read(ALL);full=rows[0]['full_edges'];model=next(r for r in rows if r['kind']=='maximum_T' and r['tid']==10);cases={r['bits']:r for r in rows if r['kind']=='case' and r['tid']==10};T=model['T']
    source=read('audits/phase28-rs0003-extension-minima/certificates.jsonl');old=source[878];assert old['kind']=='extension' and (old['tid'],old['minimal_mask'],old['mask'])==(10,67,71)
    C=cases[67]['residual_cover'];D=cases[71]['residual_cover'];assert old['old_cover']==C and old['repair_cover']==D and old['residual_add']==[9] and old['residual_remove']==[1]
    left=[{v} for v in model['vertices']]
    for e in model['residual_edges']:
        hit=[g for g in left if g&set(e)];new=set().union(*hit);left=[g for g in left if not g&set(e)]+[new]
    comps=sorted(left,key=lambda g:min(g));certificates=[];cover_masks=0;packing_masks=0
    def cert(vs,es,F,label):
        nonlocal cover_masks,packing_masks
        vs=sorted(vs);F=set(F);best=None
        for n in range(len(F),len(vs)+1):
            for choice in combinations(vs,n):
                cover_masks+=1
                if F<=set(choice) and all(set(e)&set(choice) for e in es):best=list(choice);break
            if best is not None:break
        rem=[e for e in es if not set(e)&F];packing=[]
        for mask in range(1<<len(rem)):
            packing_masks+=1;chosen=[e for i,e in enumerate(rem) if mask>>i&1];flatten=[v for e in chosen for v in e]
            if len(flatten)==len(set(flatten)) and len(chosen)>len(packing):packing=chosen
        assert best is not None and len(best)==len(F)+len(packing)
        r=dict(kind='lower_certificate',label=label,vertices=vs,edges=es,forced=sorted(F),cover=best,packing=packing,tau=len(best),lower=len(F)+len(packing));certificates.append(r);out(r);return r
    out(dict(kind='setup',tid=10,T=T,full_edges=full,residual_edges=model['residual_edges'],vertices=model['vertices'],attachment_maps=model['attachment_maps'],source_record=878,source_base='c3aade58f1c5a4c908224379ac2d4c2a9a8892f5',geometry='Inherited PR87,not rerun',scope='one physical same-cost repair;other119 nontrivial repairs prospective'))
    baseline=[]
    for i,vs in enumerate(comps):baseline.append(cert(vs,[e for e in model['residual_edges'] if set(e)<=vs],[],f'component-{i}'))
    assert len(comps)==24 and sum(r['tau'] for r in baseline)==26
    def at(v):return next((i,g) for i,g in enumerate(comps) if v in g)
    forced=[]
    for label,v,F,expected in [('unsupported4',4,[4],1),('unsupported7',7,[7],2),('unsupported10',10,[10],2),('core-forced3-6',3,[3,6],4),('path-forced30-31',30,[30,31],3)]:
        i,vs=at(v);r=cert(vs,[e for e in model['residual_edges'] if set(e)<=vs],F,label);assert r['tau']==expected==baseline[i]['tau']+1;forced.append(r)
    core=at(1)[1];assert sorted(core)==[0,1,2,3,6,9,12,15,18]
    assert [e for e in model['residual_edges'] if set(e)<=core]==[[0,1,2],[0,3,6],[1,9,12],[2,15,18]]
    def pairs(mask):return [x['pair'] for i,a in enumerate(model['attachment_maps']) if mask>>i&1 for x in a['incident']]
    def check_cover(mask,cover):return all(set(e)&set(cover) for e in model['residual_edges']+pairs(mask))
    assert [v for i,v in enumerate(T) if 71>>i&1]==[5,8,11,21]
    assert [3,4] in pairs(1) and [6,7] in pairs(2) and [7,30] in pairs(64) and [10,31] in pairs(64)
    out(dict(kind='obstruction_hypotheses',blocked_baseline_points=[4,7,10],center5_forcing_pair=[3,4],center8_forcing_pair=[6,7],forced_core_points=[3,6],center21_forcing_pairs=[[7,30],[10,31]],forced_path_points=[30,31],zero_pair_upper_masks=[5,6],paid_upper_mask=71))
    assert sorted(set(C)&core)==[1,2,3] and sorted(set(D)&core)==[2,3,9] and D==sorted((set(C)-{1})|{9}) and len(C)==len(D)==27
    assert check_cover(67,C) and check_cover(71,D)
    critical=[e for e in model['residual_edges'] if 1 in e and not (set(e)-{1})&set(C)]
    assert critical==[[1,9,12]] and all(9 in e for e in critical)
    old_affected=[p for p in pairs(67) if 1 in p];assert old_affected==[]
    added_pairs=[x['pair'] for a in model['attachment_maps'] if a['center']==11 for x in a['incident']]
    assert added_pairs==[[9,10],[22,34],[23,37]]
    unhit=[p for p in added_pairs if not set(p)&set(C)];assert unhit==[[9,10]]
    hits=[dict(pair=p,hit=min(set(p)&set(D))) for p in pairs(71)];assert all(h['hit'] in h['pair'] and h['hit'] in D for h in hits)
    changes=[dict(component=i,old=sorted(set(C)&g),new=sorted(set(D)&g),baseline=baseline[i]['tau'],old_extra=len(set(C)&g)-baseline[i]['tau'],new_extra=len(set(D)&g)-baseline[i]['tau']) for i,g in enumerate(comps)]
    assert [r['component'] for r in changes if r['old']!=r['new']]==[at(1)[0]] and sum(r['old_extra'] for r in changes)==sum(r['new_extra'] for r in changes)==1
    assert next(r for r in changes if r['component']==at(7)[0])['new_extra']==1
    out(dict(kind='physical_exchange',from_mask=67,to_mask=71,removed_point=1,added_point=9,old_cover=C,new_cover=D,critical_residual_edges=critical,old_demands_containing_removed_point=old_affected,new_pairs=added_pairs,old_unhit_new_pairs=unhit,pair_hits=hits,component_changes=changes,old_full_cover=cases[67]['full_cover'],new_full_cover=cases[71]['full_cover']))
    masks=[s for s in range(512) if s&~71==0];cost={}
    for s in masks:
        r=cases[s];pred=int(bool(s&64) or s&3==3);cost[s]=pred;lower_reason='center21 forces30 and31 in a baseline2 path' if s&64 else 'centers5,8 force3 and6 in a baseline3 core' if s&3==3 else 'baseline26'
        assert r['extra']==pred and r['tau']==26+pred and r['credit']==s.bit_count()-pred and check_cover(s,r['residual_cover']) and len(r['residual_cover'])==26+pred
        selected=[v for i,v in enumerate(T) if s>>i&1];assert r['full_cover']==sorted(set(r['residual_cover'])|(set(T)-set(selected))) and all(set(e)&set(r['full_cover']) for e in full)
        a=sorted(set(sum(1<<v for v in e) for e in model['residual_edges']+pairs(s)));minimal=[e for e in a if not any(d!=e and d&e==d for d in a)];ch=sha256((json.dumps(minimal,separators=(',',':'))+'\n').encode()).hexdigest();assert ch==r['constraints_sha256_lf']
        out(dict(kind='slice_minimum',mask=s,selected_centers=selected,tau=r['tau'],cost=pred,credit=r['credit'],residual_cover=r['residual_cover'],full_cover=r['full_cover'],constraints_sha256_lf=ch,lower_reason=lower_reason))
    for A in masks:
        ss=[s for s in masks if s&A==s];q=max(s.bit_count()-cost[s] for s in ss);z=max(s.bit_count() for s in ss if cost[s]==0)
        out(dict(kind='availability',mask=A,Q=q,rZ=z,Q_attainers=[s for s in ss if s.bit_count()-cost[s]==q],rZ_attainers=[s for s in ss if cost[s]==0 and s.bit_count()==z]))
    assert cost[5]==cost[6]==0 and cost[3]==cost[64]==cost[71]==1
    for name,cover in [('no-exchange',C),('wrong-endpoint10',sorted((set(C)-{1})|{10})),('wrong-port12',sorted((set(C)-{1})|{12}))]:
        badR=[e for e in model['residual_edges'] if not set(e)&set(cover)];badP=[e for e in pairs(71) if not set(e)&set(cover)]
        assert badR or badP;out(dict(kind='failed_candidate',label=name,cover=cover,unhit_residual_edges=badR,unhit_demand_pairs=badP))
    rank=next(r for r in source if r['kind']=='rank_hypothesis_countercontrol');assert rank['M']==14 and rank['A']==15 and (rank['old_Q'],rank['new_Q'],rank['old_rZ'],rank['new_rZ'])==(2,2,1,2)
    out(dict(kind='inherited_rank_countercontrol',record=rank,execution='Inherited from pinned PR89;not a fresh type0 minimum computation'))
    out(dict(kind='summary',physical_repairs_explained=1,other_nontrivial_repairs_prospective=119,baseline=26,physical_components=24,forced_queries=5,primal_packing_certificates=len(certificates),cover_candidates=cover_masks,packing_candidates=packing_masks,fresh_slice_minima=16,availability_states=16,literal_pair_hits=len(hits),same_cost_swaps=1,failed_candidates=3,base_mask=67,extended_mask=71,base_Q=2,extended_Q=3,base_rZ=1,extended_rZ=2,payment=0,universal_recovery=False,assignments_complete=False))
if __name__=='__main__':run('scripts/construct_rs0003_first_repair_kernel.py',main,{},'certificates')
