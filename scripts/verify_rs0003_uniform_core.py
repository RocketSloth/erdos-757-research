"""Independent named-edge exact recurrence and full zero-family/rank verification."""
from pathlib import Path
from functools import lru_cache
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_uniform_core_io import run
R=Path(__file__).resolve().parents[1];D='audits/phase28-rs0003-uniform-core'
def emit(r):print(json.dumps(r,sort_keys=True,separators=(',',':')))
def main():
    def read(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
    data=read(D+'/certificates.jsonl');source=read('audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl');m=next(r for r in source if r['kind']=='maximum_T' and r['tid']==10);setup=data[0]
    for k in ['T','vertices','residual_edges','attachment_maps']:assert setup[k]==m[k]
    E=m['residual_edges'];V=set(m['vertices']);core={0,1,2,3,6,9,12,15,18};assert setup['core']==sorted(core) and setup['domain_mask']==383 and setup['off_coordinate']==7
    def components(es):
        parent={v:v for e in es for v in e}
        def find(v):
            while parent[v]!=v:parent[v]=parent[parent[v]];v=parent[v]
            return v
        for e in es:
            for v in e:parent[find(v)]=find(e[0])
        groups={}
        for e in es:groups.setdefault(find(e[0]),[]).append(e)
        return [tuple(sorted(g)) for g in groups.values()]
    @lru_cache(None)
    def exact(es):
        assert exact.cache_info().currsize<500000
        if not es:return 0
        groups=components(es)
        if len(groups)>1:return sum(exact(g) for g in groups)
        e=min(es,key=lambda e:(len(e),e));return 1+min(exact(tuple(x for x in es if v not in x)) for v in e)
    def minimum(es,forced=()):
        fs=set(forced);edges={frozenset(e) for e in es if not fs&set(e)};minimal={e for e in edges if not any(d<e for d in edges)}
        return len(fs)+exact(tuple(sorted(tuple(sorted(e)) for e in minimal)))
    certs=[r for r in data if r['kind']=='component_certificate'];base=[r for r in certs if not r['forced']];assert len(certs)==32 and len(base)==24 and sum(r['tau'] for r in base)==26
    vs=[v for r in base for v in r['vertices']];assert len(vs)==len(set(vs)) and set(vs)==V and all(any(set(e)<=set(r['vertices']) for r in base) for e in E)
    for r in certs:
        assert r['edges']==[e for e in E if set(e)<=set(r['vertices'])] and set(r['forced'])<=set(r['cover'])<=set(r['vertices']) and len(r['cover'])==len(set(r['cover']))==r['tau'] and all(set(e)&set(r['cover']) for e in r['edges'])
        flat=[v for e in r['packing'] for v in e];assert len(flat)==len(set(flat)) and all(e in r['edges'] and not set(e)&set(r['forced']) for e in r['packing']) and r['tau']==len(set(r['forced']))+len(r['packing'])==minimum(r['edges'],r['forced'])
    for v in [4,7,10,14,17,19,22]:
        r=next(r for r in certs if r['label']=='unsupported-'+str(v));b=next(b for b in base if v in b['vertices']);assert r['forced']==[v] and r['tau']==b['tau']+1
    assert not any(v in e for e in E for v in [4,22])
    path=next(r for r in certs if r['label']=='paid21-path');assert path['forced']==[30,31] and path['tau']==3 and next(r for r in base if 30 in r['vertices'])['tau']==2
    outside=setup['outside_cover'];assert len(outside)==len(set(outside))==23 and set(outside)<=V-core and all(set(e)&set(outside) for e in E if not set(e)<=core)
    pairs=lambda s:[x['pair'] for i,a in enumerate(m['attachment_maps']) if s&(2**i) for x in a['incident']]
    forcing=[r for r in data if r['kind']=='free_forcing'];assert len(forcing)==6 and {r['coordinate'] for r in forcing}==set(range(6))
    for r in forcing:
        i=r['coordinate'];assert r['center']==m['T'][i] and r['leaf']==[3,6,9,12,15,18][i] and r['unsupported']==[4,7,10,14,17,19][i] and r['forcing_pair']==[r['leaf'],r['unsupported']] and r['forcing_pair'] in pairs(2**i)
        other=[p for p in pairs(2**i) if p!=r['forcing_pair']];assert r['other_pairs']==other and len(other)==2 and all(set(p)<=V-core and set(p)&set(outside) for p in other)
    assert [7,30] in pairs(64) and [10,31] in pairs(64) and [4,22] in pairs(256)
    paid=next(r for r in data if r['kind']=='paid_exclusions');assert paid['mask']==320 and paid['center32_pair']==[4,22] and paid['center21_forcing']==[[7,30],[10,31]]
    domain={s for s in range(512) if s&~383==0};inherited={r['mask']:r['cost'] for r in read('audits/phase28-rs0003-extension-minima/certificates.jsonl') if r['kind']=='minimum' and r['tid']==10};assert set(inherited)==domain
    costs={};mismatches=[]
    for s in sorted(domain):
        tau=minimum(E+pairs(s));costs[s]=tau-26;assert costs[s]==inherited[s]
        predicted=not s&320 and s.bit_count()<=2 and all((s&g).bit_count()<=1 for g in [3,12,48])
        if predicted!=(tau==26):mismatches.append(s)
        emit(dict(kind='fresh_minimum',mask=s,tau=tau,cost=costs[s],predicted_zero=predicted))
    assert not mismatches;zeros={s for s,v in costs.items() if v==0};witnesses=[r for r in data if r['kind']=='zero_witness'];assert len(witnesses)==len(zeros)==19 and {r['mask'] for r in witnesses}==zeros
    for r in witnesses:
        s=r['mask'];C=r['residual_cover'];assert len(C)==len(set(C))==26 and set(C)<=V and all(set(e)&set(C) for e in E+pairs(s)) and r['core_cover']==sorted(set(C)&core) and r['outside_cover']==outside and set(C)-core==set(outside)
        forced=[v for i,v in enumerate([3,6,9,12,15,18]) if s>>i&1];assert r['forced_leaves']==forced and set(forced)<=set(C)
        full=sorted(set(C)|(set(m['T'])-{v for i,v in enumerate(m['T']) if s>>i&1}));assert r['full_cover']==full and all(set(e)&set(full) for e in source[0]['full_edges'])
    avail=[r for r in data if r['kind']=='availability'];assert len(avail)==256 and {r['mask'] for r in avail}==domain
    for r in avail:
        choices=[s for s in zeros if s&r['mask']==s];rank=max(s.bit_count() for s in choices);assert r['rank']==rank==min(2,sum(bool(r['mask']&g) for g in [3,12,48])) and r['attainers']==sorted(s for s in choices if s.bit_count()==rank)
    controls=[r for r in data if r['kind']=='failure_control'];assert len(controls)==2 and controls[0]['mask']==21 and costs[21]==1 and all(costs[s]==0 for s in [5,17,20])
    assert controls[1]['appended_demand']==[4,22] and costs[1]==0 and minimum(E+pairs(1)+[[4,22]])>26
    emit(dict(kind='independent_summary',fresh_minima=256,zero_choices=19,availability_states=256,component_certificates=32,zero_mismatches=mismatches,exact_recurrence_cached_states=exact.cache_info().currsize,rank=2,geometry='Inherited,not rerun',universal_recovery=False))
if __name__=='__main__':run('scripts/verify_rs0003_uniform_core.py',main,{'audits/phase28-rs0003-uniform-core/certificates.jsonl':'aafba95c4b7320242c87d2101820dce881c6886fe279fe6f2b7d87fa7c160563'},'independent')
