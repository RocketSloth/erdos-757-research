"""Independent named-edge recurrence and physical primal/packing/exchange checker."""
from pathlib import Path
from functools import lru_cache
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_first_repair_kernel_io import run
R=Path(__file__).resolve().parents[1];D='audits/phase28-rs0003-first-repair-kernel'
def output(r):print(json.dumps(r,sort_keys=True,separators=(',',':')))
def main():
    def read(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
    data=read(D+'/certificates.jsonl');setup=data[0];src=read('audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl');model=next(r for r in src if r['kind']=='maximum_T' and r['tid']==10);cases={r['bits']:r for r in src if r['kind']=='case' and r['tid']==10}
    for k in ['T','vertices','residual_edges','attachment_maps']:assert setup[k]==model[k]
    assert setup['full_edges']==src[0]['full_edges']
    def groups(edges):
        parent={v:v for e in edges for v in e}
        def find(v):
            while parent[v]!=v:parent[v]=parent[parent[v]];v=parent[v]
            return v
        for e in edges:
            for v in e:parent[find(v)]=find(e[0])
        g={}
        for e in edges:g.setdefault(find(e[0]),[]).append(e)
        return [tuple(sorted(a)) for a in g.values()]
    @lru_cache(None)
    def minimum(edges):
        assert minimum.cache_info().currsize<500000
        if not edges:return 0
        parts=groups(edges)
        if len(parts)>1:return sum(minimum(p) for p in parts)
        e=min(edges,key=lambda x:(len(x),x));return 1+min(minimum(tuple(d for d in edges if v not in d)) for v in e)
    def exact(edges,F=()):
        remaining={frozenset(e) for e in edges if not set(e)&set(F)};minimal={e for e in remaining if not any(d<e for d in remaining)}
        return len(set(F))+minimum(tuple(sorted(tuple(sorted(e)) for e in minimal)))
    certificates=[r for r in data if r['kind']=='lower_certificate'];assert len(certificates)==29
    baseline=[r for r in certificates if r['label'].startswith('component-')];assert len(baseline)==24 and sum(r['tau'] for r in baseline)==26
    vs=[v for r in baseline for v in r['vertices']];assert len(vs)==len(set(vs)) and set(vs)==set(model['vertices'])
    assert all(any(set(e)<=set(c['vertices']) for c in baseline) for e in model['residual_edges'])
    for r in certificates:
        assert r['edges']==[e for e in model['residual_edges'] if set(e)<=set(r['vertices'])]
        assert len(r['cover'])==len(set(r['cover']))==r['tau'] and set(r['forced'])<=set(r['cover'])<=set(r['vertices']) and all(set(e)&set(r['cover']) for e in r['edges'])
        assert all(e in r['edges'] and not set(e)&set(r['forced']) for e in r['packing'])
        flat=[v for e in r['packing'] for v in e];assert len(flat)==len(set(flat)) and r['tau']==r['lower']==len(r['forced'])+len(r['packing'])==exact(r['edges'],r['forced'])
    def pairs(s):
        selected={v for i,v in enumerate(model['T']) if s&(2**i)}
        return [x['pair'] for a in model['attachment_maps'] if a['center'] in selected for x in a['incident']]
    h=next(r for r in data if r['kind']=='obstruction_hypotheses');assert h['blocked_baseline_points']==[4,7,10] and h['center5_forcing_pair']==[3,4] and h['center8_forcing_pair']==[6,7] and h['forced_core_points']==[3,6] and h['center21_forcing_pairs']==[[7,30],[10,31]] and h['forced_path_points']==[30,31]
    assert [3,4] in pairs(1) and [6,7] in pairs(2) and [7,30] in pairs(64) and [10,31] in pairs(64)
    bylabel={r['label']:r for r in certificates}
    for label,F,value in [('unsupported4',[4],1),('unsupported7',[7],2),('unsupported10',[10],2),('core-forced3-6',[3,6],4),('path-forced30-31',[30,31],3)]:assert bylabel[label]['forced']==F and bylabel[label]['tau']==value
    slices=[r for r in data if r['kind']=='slice_minimum'];assert len(slices)==16 and {r['mask'] for r in slices}=={s for s in range(512) if s&~71==0};cost={}
    for r in slices:
        s=r['mask'];value=exact(model['residual_edges']+pairs(s));assert value==r['tau']==cases[s]['tau'] and r['cost']==value-26==cases[s]['extra'] and r['credit']==s.bit_count()-r['cost']
        assert r['residual_cover']==cases[s]['residual_cover'] and r['full_cover']==cases[s]['full_cover'] and len(r['residual_cover'])==value and all(set(e)&set(r['residual_cover']) for e in model['residual_edges']+pairs(s))
        assert all(set(e)&set(r['full_cover']) for e in setup['full_edges']) and r['constraints_sha256_lf']==cases[s]['constraints_sha256_lf'];cost[s]=value-26;output(dict(kind='independent_minimum',mask=s,tau=value,cost=cost[s]))
    assert cost[5]==cost[6]==0 and cost[3]==cost[64]==cost[71]==1
    for s,c in cost.items():assert c==int(bool(s&64) or s&3==3)
    availability=[r for r in data if r['kind']=='availability'];assert len(availability)==16 and {r['mask'] for r in availability}==set(cost)
    for r in availability:
        choices=[s for s in cost if s&r['mask']==s];q=max(s.bit_count()-cost[s] for s in choices);z=max(s.bit_count() for s in choices if cost[s]==0)
        assert (q,z)==(r['Q'],r['rZ']) and r['Q_attainers']==sorted(s for s in choices if s.bit_count()-cost[s]==q) and r['rZ_attainers']==sorted(s for s in choices if cost[s]==0 and s.bit_count()==z)
    assert next(r for r in availability if r['mask']==67)['rZ']==1 and next(r for r in availability if r['mask']==71)['rZ']==2
    e=next(r for r in data if r['kind']=='physical_exchange');C=e['old_cover'];N=e['new_cover'];assert C==cases[67]['residual_cover'] and N==cases[71]['residual_cover'] and N==sorted((set(C)-{1})|{9}) and len(C)==len(N)==27
    critical=[a for a in model['residual_edges'] if not set(a)&(set(C)-{1})];assert critical==e['critical_residual_edges']==[[1,9,12]] and all(9 in a for a in critical)
    assert e['old_demands_containing_removed_point']==[a for a in pairs(67) if 1 in a]==[] and e['old_unhit_new_pairs']==[[9,10]]
    assert len(e['pair_hits'])==12 and [h['pair'] for h in e['pair_hits']]==pairs(71) and all(h['hit'] in h['pair'] and h['hit'] in N for h in e['pair_hits'])
    assert all(set(a)&set(N) for a in model['residual_edges']+pairs(71))
    assert len(e['component_changes'])==24
    for i,c in enumerate(e['component_changes']):
        vertices=set(baseline[i]['vertices']);assert c['component']==i and c['old']==sorted(set(C)&vertices) and c['new']==sorted(set(N)&vertices) and c['baseline']==baseline[i]['tau'] and c['old_extra']==len(c['old'])-c['baseline'] and c['new_extra']==len(c['new'])-c['baseline']
    failures=[r for r in data if r['kind']=='failed_candidate'];assert len(failures)==3
    for r in failures:
        cover=set(r['cover']);assert r['unhit_residual_edges']==[a for a in model['residual_edges'] if not set(a)&cover] and r['unhit_demand_pairs']==[a for a in pairs(71) if not set(a)&cover] and (r['unhit_residual_edges'] or r['unhit_demand_pairs'])
    rank=next(r for r in data if r['kind']=='inherited_rank_countercontrol')['record'];assert rank['M']==14 and rank['A']==15 and (rank['old_Q'],rank['new_Q'],rank['old_rZ'],rank['new_rZ'])==(2,2,1,2)
    output(dict(kind='independent_summary',fresh_slice_minima=16,physical_component_minima=24,forced_queries=5,primal_packing_certificates=29,availability_states=16,literal_pair_hits=12,same_cost_swaps=1,failed_candidates=3,exact_recurrence_cached_states=minimum.cache_info().currsize,geometry='Inherited,not rerun',other_nontrivial_repairs_prospective=119,universal_recovery=False))
if __name__=='__main__':run('scripts/verify_rs0003_first_repair_kernel.py',main,{'audits/phase28-rs0003-first-repair-kernel/certificates.jsonl':'0c57c32926795061eb83eb6c7a46144a946e5c0fe1efa3221a477cedcaab9ce1'},'independent')
