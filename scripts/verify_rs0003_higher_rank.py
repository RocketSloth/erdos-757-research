"""Independent exact named-edge check of a higher-order local rank guard."""
from pathlib import Path
from functools import lru_cache
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_higher_rank_io import run
R=Path(__file__).resolve().parents[1];D='audits/phase28-rs0003-higher-rank'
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
    certs=[r for r in data if r['kind']=='lower_certificate'];base=[r for r in certs if r['label'].startswith('component-')];assert len(certs)==35 and len(base)==24 and sum(r['tau'] for r in base)==26
    vs=[v for r in base for v in r['vertices']];assert len(vs)==len(set(vs)) and set(vs)==set(model['vertices']) and all(any(set(e)<=set(r['vertices']) for r in base) for e in model['residual_edges'])
    for r in certs:
        assert r['edges']==[e for e in model['residual_edges'] if set(e)<=set(r['vertices'])] and len(r['cover'])==len(set(r['cover']))==r['tau'] and set(r['forced'])<=set(r['cover'])<=set(r['vertices']) and all(set(e)&set(r['cover']) for e in r['edges'])
        assert all(e in r['edges'] and not set(e)&set(r['forced']) for e in r['packing']);flat=[v for e in r['packing'] for v in e];assert len(flat)==len(set(flat)) and r['tau']==len(r['forced'])+len(r['packing'])==exact(r['edges'],r['forced'])
    expected=[('unsupported4',[4],1),('unsupported7',[7],2),('unsupported10',[10],2),('unsupported17',[17],2),('core3-6',[3,6],4),('core3-9-15',[3,9,15],4),('core6-9-15',[6,9,15],4),('path30-31',[30,31],3),('core3-6-9-15',[3,6,9,15],5),('core3-6-15',[3,6,15],4),('core3-6-9',[3,6,9],4)];bylabel={r['label']:r for r in certs}
    for label,F,tau in expected:assert bylabel[label]['forced']==F and bylabel[label]['tau']==tau
    assert len({tuple(next(r for r in base if v in r['vertices'])['vertices']) for v in [4,7,10,17]})==4
    for v in [4,7,10,17]:assert next(r for r in base if v in r['vertices'])['tau']+1==bylabel['unsupported'+str(v)]['tau']
    def pairs(s):return [x['pair'] for i,a in enumerate(model['attachment_maps']) if s&(2**i) for x in a['incident']]
    for s,p in [(1,[3,4]),(2,[6,7]),(4,[9,10]),(16,[15,17]),(64,[7,30]),(64,[10,31])]:assert p in pairs(s)
    mins=[r for r in data if r['kind']=='minimum'];wanted={s for s in range(512) if s&~87==0};assert len(mins)==len(wanted)==32 and {r['mask'] for r in mins}==wanted;cost={}
    for r in mins:
        s=r['mask'];tau=exact(model['residual_edges']+pairs(s));src=cases[s];assert tau==r['tau']==src['tau'] and r['cost']==tau-26==src['extra'] and r['credit']==s.bit_count()-r['cost'] and r['selected_centers']==[v for i,v in enumerate(model['T']) if s&(2**i)]
        assert r['residual_cover']==src['residual_cover'] and r['full_cover']==src['full_cover'] and len(r['residual_cover'])==tau and all(set(e)&set(r['residual_cover']) for e in model['residual_edges']+pairs(s)) and all(set(e)&set(r['full_cover']) for e in setup['full_edges']);cost[s]=r['cost'];emit(dict(kind='fresh_minimum',mask=s,tau=tau,cost=cost[s]))
    av=[r for r in data if r['kind']=='availability'];assert len(av)==32 and {r['mask'] for r in av}==wanted
    for r in av:
        choices=[s for s in wanted if s&r['mask']==s];q=max(s.bit_count()-cost[s] for s in choices);z=max(s.bit_count() for s in choices if cost[s]==0);assert r['Q']==q and r['rZ']==z and r['Q_attainers']==sorted(s for s in choices if s.bit_count()-cost[s]==q) and r['rZ_attainers']==sorted(s for s in choices if cost[s]==0 and s.bit_count()==z)
    A=next(r for r in av if r['mask']==87);assert A['Q']==3 and A['rZ']==2 and A['Q_attainers']==[71,83,85,86,87] and A['rZ_attainers']==[5,6,17,18,20]
    circuits=sorted(s for s in wanted if cost[s]>0 and all(cost[q]==0 for q in wanted if q&s==q and q!=s));assert circuits==[3,21,22,64]
    for s in wanted:assert cost[s]==(2 if s&23==23 else int(bool(s&64) or s&3==3 or s&21==21 or s&22==22))
    controls=[r for r in data if r['kind']=='pairwise_zero_failure'];assert len(controls)==2
    for r in controls:assert r['mask'] in [21,22] and cost[r['mask']]==1 and all(cost[s]==0 for s in r['all_pair_masks'])
    transferred=next(r for r in data if r['kind']=='inapplicable_transferred_pair_blocker');assert transferred['candidate_blocker']==20 and cost[20]==0 and transferred['witness']==cases[20]['residual_cover']
    distinction=next(r for r in data if r['kind']=='availability_selection_distinction');assert distinction['selected_cover']==cases[71]['residual_cover'] and distinction['selected_full_cover']==cases[71]['full_cover'] and distinction['unused_pairs_not_required']==[p for p in pairs(16) if not set(p)&set(distinction['selected_cover'])]==[[15,17]] and cost[71]==1 and cost[87]==2
    emit(dict(kind='independent_summary',fresh_minima=32,component_minima=24,forced_queries=11,primal_packing_certificates=35,availability_states=32,exact_recurrence_cached_states=solve.cache_info().currsize,zero_rank=2,optional_credit=3,pairwise_zero_failures=2,inapplicable_pair_blockers=1,geometry='Inherited,not rerun',universal_recovery=False))
if __name__=='__main__':run('scripts/verify_rs0003_higher_rank.py',main,{'audits/phase28-rs0003-higher-rank/certificates.jsonl':'d72289a0b20ea2b2d4030c8115532962109a4aa6180fb23394bf959766c564ef'},'independent')
