"""Independent exact named-edge minima and local conflict/budget certificate checker."""
from pathlib import Path
from functools import lru_cache
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_ambient_rank_io import run
R=Path(__file__).resolve().parents[1];D='audits/phase28-rs0003-ambient-rank'
def emit(r):print(json.dumps(r,sort_keys=True,separators=(',',':')))
def main():
    def read(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
    data=read(D+'/certificates.jsonl');rows=read('audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl');model=next(r for r in rows if r['kind']=='maximum_T' and r['tid']==10);cases={r['bits']:r for r in rows if r['kind']=='case' and r['tid']==10};setup=data[0]
    for k in ['T','vertices','residual_edges','attachment_maps']:assert setup[k]==model[k]
    assert setup['full_edges']==rows[0]['full_edges']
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
    def solve(edges):
        assert solve.cache_info().currsize<500000
        if not edges:return 0
        gs=groups(edges)
        if len(gs)>1:return sum(solve(g) for g in gs)
        e=min(edges,key=lambda e:(len(e),e));return 1+min(solve(tuple(d for d in edges if v not in d)) for v in e)
    def exact(edges,F=()):
        es={frozenset(e) for e in edges if not set(e)&set(F)};minimal={e for e in es if not any(d<e for d in es)};return len(set(F))+solve(tuple(sorted(tuple(sorted(e)) for e in minimal)))
    certs=[r for r in data if r['kind']=='lower_certificate'];base=[r for r in certs if r['label'].startswith('component-')];assert len(certs)==38 and len(base)==24 and sum(r['tau'] for r in base)==26
    vertices=[v for r in base for v in r['vertices']];assert len(vertices)==len(set(vertices)) and set(vertices)==set(model['vertices']) and all(any(set(e)<=set(r['vertices']) for r in base) for e in model['residual_edges'])
    for r in certs:
        assert r['edges']==[e for e in model['residual_edges'] if set(e)<=set(r['vertices'])] and len(r['cover'])==len(set(r['cover']))==r['tau'] and set(r['forced'])<=set(r['cover'])<=set(r['vertices']) and all(set(e)&set(r['cover']) for e in r['edges'])
        assert all(e in r['edges'] and not set(e)&set(r['forced']) for e in r['packing']);flat=[v for e in r['packing'] for v in e];assert len(flat)==len(set(flat)) and r['tau']==len(r['forced'])+len(r['packing'])==exact(r['edges'],r['forced'])
    b={r['label']:r for r in certs}
    for label,F,tau in [('unsupported4',[4],1),('unsupported7',[7],2),('unsupported10',[10],2),('unsupported14',[14],2),('unsupported17',[17],2),('core3-6',[3,6],4),('core9-12',[9,12],4),('path30-31',[30,31],3),('core3-6-9-12',[3,6,9,12],5),('core6-9-12',[6,9,12],4),('core3-9-12',[3,9,12],4),('core3-6-12',[3,6,12],4),('core3-6-9',[3,6,9],4),('core3-9-15',[3,9,15],4)]:assert b[label]['forced']==F and b[label]['tau']==tau
    for v in [4,7,10,14]:assert next(r for r in base if v in r['vertices'])['tau']+1==b['unsupported'+str(v)]['tau']
    assert len({tuple(next(r for r in base if v in r['vertices'])['vertices']) for v in [4,7,10,14]})==4
    def pairs(s):return [x['pair'] for i,a in enumerate(model['attachment_maps']) if s&(2**i) for x in a['incident']]
    for s,pair in [(1,[3,4]),(2,[6,7]),(4,[9,10]),(8,[12,14]),(64,[7,30]),(64,[10,31]),(16,[15,17])]:assert pair in pairs(s)
    mins=[r for r in data if r['kind']=='minimum'];wanted={s for s in range(512) if s&~79==0 or s&~21==0};assert len(mins)==len(wanted)==36 and {r['mask'] for r in mins}==wanted;cost={}
    for r in mins:
        s=r['mask'];tau=exact(model['residual_edges']+pairs(s));src=cases[s];assert tau==r['tau']==src['tau'] and r['cost']==tau-26==src['extra'] and r['credit']==s.bit_count()-r['cost'] and r['selected_centers']==[v for i,v in enumerate(model['T']) if s&(2**i)]
        assert r['residual_cover']==src['residual_cover'] and r['full_cover']==src['full_cover'] and len(r['residual_cover'])==tau and all(set(e)&set(r['residual_cover']) for e in model['residual_edges']+pairs(s)) and all(set(e)&set(r['full_cover']) for e in setup['full_edges']);cost[s]=r['cost'];emit(dict(kind='fresh_minimum',mask=s,tau=tau,cost=cost[s]))
    av=[r for r in data if r['kind']=='availability'];assert len(av)==32 and {r['mask'] for r in av}=={s for s in wanted if s&~79==0}
    for r in av:
        choices=[s for s in cost if s&r['mask']==s];q=max(s.bit_count()-cost[s] for s in choices);z=max(s.bit_count() for s in choices if cost[s]==0);assert r['Q']==q and r['rZ']==z and r['Q_attainers']==sorted(s for s in choices if s.bit_count()-cost[s]==q) and r['rZ_attainers']==sorted(s for s in choices if cost[s]==0 and s.bit_count()==z)
    A=next(r for r in av if r['mask']==79);assert A['Q']==3 and A['rZ']==2 and A['Q_attainers']==[71,75,77,78,79] and A['rZ_attainers']==[5,6,9,10]
    circuits=[s for s in cost if s&~79==0 and cost[s]>0 and all(cost[t]==0 for t in cost if t&s==t and t!=s)];assert sorted(circuits)==[3,12,64]
    for s in cost:
        if s&~79==0:assert cost[s]==(2 if s&15==15 else int(bool(s&64) or s&3==3 or s&12==12))
    distinction=next(r for r in data if r['kind']=='availability_selection_distinction');assert distinction['selected_cover']==cases[71]['residual_cover'] and distinction['selected_full_cover']==cases[71]['full_cover'] and distinction['unused_demands_not_required']==[p for p in pairs(8) if not set(p)&set(distinction['selected_cover'])]==[[12,14]] and cost[71]==1 and cost[79]==2
    fail=next(r for r in data if r['kind']=='incomplete_pair_guard_failure');assert fail['candidate_zero_mask']==13 and cost[13]==1 and not 13&64 and 13&3!=3 and 13&12==12
    higher=next(r for r in data if r['kind']=='higher_order_control');assert higher['mask']==21 and higher['centers']==[5,11,16] and higher['all_pair_masks']==[5,17,20] and all(cost[s]==0 for s in [5,17,20]) and cost[21]==1
    emit(dict(kind='independent_summary',ambient_slice_minima=32,higher_order_slice_minima=8,distinct_fresh_minima=36,component_minima=24,forced_queries=14,primal_packing_certificates=38,availability_states=32,exact_recurrence_cached_states=solve.cache_info().currsize,zero_rank=2,optional_credit=3,higher_order_controls=1,incomplete_pair_guard_failures=1,geometry='Inherited,not rerun',universal_recovery=False))
if __name__=='__main__':run('scripts/verify_rs0003_ambient_rank.py',main,{'audits/phase28-rs0003-ambient-rank/certificates.jsonl':'f4937eb88218d0ae00ab0ac6f2bfe8d3a035424ef190dae8f8a2d618f7a3959e'},'independent')
