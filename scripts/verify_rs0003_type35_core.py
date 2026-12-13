"""Separate exact recurrence and exhaustive size-five core classification check."""
from pathlib import Path
from functools import lru_cache
from itertools import combinations
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_type35_core_io import run
R=Path(__file__).resolve().parents[1];D='audits/phase28-rs0003-type35-core'
def emit(r):print(json.dumps(r,sort_keys=True,separators=(',',':')))
def main():
    def read(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
    data=read(D+'/certificates.jsonl');source=read('audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl');m=next(r for r in source if r['kind']=='maximum_T' and r['tid']==35);setup=data[0]
    for k in ['T','vertices','residual_edges','attachment_maps']:assert setup[k]==m[k]
    E=m['residual_edges'];V=set(m['vertices']);core=set(setup['core']);assert len(core)==19 and setup['domain_mask']==447 and setup['off_coordinate']==6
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
        gs=components(es)
        if len(gs)>1:return sum(exact(g) for g in gs)
        e=min(es,key=lambda e:(len(e),e));return 1+min(exact(tuple(x for x in es if v not in x)) for v in e)
    def minimum(es,F=()):
        fs=set(F);edges={frozenset(e) for e in es if not fs&set(e)};minimal={e for e in edges if not any(d<e for d in edges)};return len(fs)+exact(tuple(sorted(tuple(sorted(e)) for e in minimal)))
    certs=[r for r in data if r['kind']=='component_certificate'];base=[r for r in certs if not r['forced']];assert len(certs)==41 and len(base)==24 and sum(r['tau'] for r in base)==25
    vs=[v for r in base for v in r['vertices']];assert len(vs)==len(set(vs)) and set(vs)==V and all(any(set(e)<=set(r['vertices']) for r in base) for e in E)
    for r in certs:
        assert r['edges']==[e for e in E if set(e)<=set(r['vertices'])] and set(r['forced'])<=set(r['cover'])<=set(r['vertices']) and len(r['cover'])==len(set(r['cover']))==r['tau'] and all(set(e)&set(r['cover']) for e in r['edges'])
        flat=[v for e in r['packing'] for v in e];assert len(flat)==len(set(flat)) and all(e in r['edges'] and not set(e)&set(r['forced']) for e in r['packing']) and r['tau']==len(set(r['forced']))+len(r['packing'])==minimum(r['edges'],r['forced'])
    for v in [4,5,6,7,10,14,17,19,22,23]:
        q=next(r for r in certs if r['label']=='unsupported-'+str(v));b=next(r for r in base if v in r['vertices']);assert q['forced']==[v] and q['tau']==b['tau']+1
    path=next(r for r in certs if r['label']=='paid21-path');assert path['forced']==[30,31] and path['tau']==3 and next(r for r in base if 30 in r['vertices'])['tau']==2
    for a,b in combinations([9,12,15,18],2):q=next(r for r in certs if r['label']==f'port-pair-{a}-{b}');assert q['forced']==[a,b] and q['tau']==6
    ce=[e for e in E if set(e)<=core];assert next(r for r in base if 0 in r['vertices'])['vertices']==sorted(core) and minimum(ce)==5
    count=0;actual=[]
    for c in combinations(sorted(core),5):
        count+=1
        if all(set(e)&set(c) for e in ce):actual.append(list(c))
    assert count==11628 and actual==setup['core_covers'] and len(actual)==5
    flat=[v for e in setup['core_packing'] for v in e];assert len(setup['core_packing'])==5 and len(flat)==len(set(flat)) and all(e in ce for e in setup['core_packing'])
    assert {tuple(sorted(set(c)&{9,12,15,18})) for c in actual}=={(),(9,),(12,),(15,),(18,)} and all(not set(c)&{4,5,6,10} for c in actual)
    outside=setup['outside_cover'];assert len(outside)==len(set(outside))==20 and set(outside)<=V-core and all(set(e)&set(outside) for e in E if not set(e)<=core)
    pairs=lambda s:[x['pair'] for i,a in enumerate(m['attachment_maps']) if s&(2**i) for x in a['incident']]
    forcing=[r for r in data if r['kind']=='free_forcing'];assert len(forcing)==4 and {r['coordinate'] for r in forcing}=={1,2,3,4}
    for r in forcing:
        i=r['coordinate'];assert (r['leaf'],r['unsupported'])==[(9,10),(12,14),(15,17),(18,19)][i-1] and r['center']==m['T'][i] and r['forcing_pair']==[r['leaf'],r['unsupported']] and r['forcing_pair'] in pairs(2**i)
        other=[p for p in pairs(2**i) if p!=r['forcing_pair']];assert r['other_pairs']==other and len(other)==2 and all(set(p)<=V-core and set(p)&set(outside) for p in other)
    paid=next(r for r in data if r['kind']=='paid_exclusions');assert paid['mask']==417
    for s,p in [(1,[6,7]),(32,[7,30]),(32,[10,31]),(128,[4,22]),(256,[5,23])]:assert p in pairs(s)
    domain={s for s in range(512) if s&~447==0};inherited={r['mask']:r['cost'] for r in read('audits/phase28-rs0003-extension-minima/certificates.jsonl') if r['kind']=='minimum' and r['tid']==35};assert set(inherited)==domain;cost={};mismatches=[]
    for s in sorted(domain):
        tau=minimum(E+pairs(s));cost[s]=tau-25;assert cost[s]==inherited[s];predicted=not s&417 and s.bit_count()<=1
        if predicted!=(tau==25):mismatches.append(s)
        emit(dict(kind='fresh_minimum',mask=s,tau=tau,cost=cost[s],predicted_zero=predicted))
    assert not mismatches;zeros={s for s in cost if cost[s]==0};assert zeros=={0,2,4,8,16};witnesses=[r for r in data if r['kind']=='zero_witness'];assert len(witnesses)==5 and {r['mask'] for r in witnesses}==zeros
    for r in witnesses:
        s=r['mask'];C=r['residual_cover'];assert len(C)==len(set(C))==25 and set(C)<=V and all(set(e)&set(C) for e in E+pairs(s)) and r['core_cover']==sorted(set(C)&core) and r['outside_cover']==outside and set(C)-core==set(outside)
        full=sorted(set(C)|(set(m['T'])-{v for i,v in enumerate(m['T']) if s>>i&1}));assert r['full_cover']==full and all(set(e)&set(full) for e in source[0]['full_edges'])
    av=[r for r in data if r['kind']=='availability'];assert len(av)==256 and {r['mask'] for r in av}==domain
    for r in av:
        choices=[s for s in zeros if s&r['mask']==s];rank=max(s.bit_count() for s in choices);assert r['rank']==rank==int(bool(r['mask']&30)) and r['attainers']==sorted(s for s in choices if s.bit_count()==rank)
    failures=[r for r in data if r['kind']=='failed_transport'];assert len(failures)==2 and failures[0]['mask']==10 and cost[10]==1 and cost[2]==cost[8]==0 and len(failures[0]['positive_upper_cover'])==26 and all(set(e)&set(failures[0]['positive_upper_cover']) for e in E+pairs(10))
    old=json.loads((R/'audits/phase28-rs0003-uniform-core/certificates.jsonl').read_bytes().splitlines()[0])['outside_cover'];assert failures[1]['old_cover']==old and failures[1]['invalid_residual_points']==sorted(set(old)-V)==[35]
    emit(dict(kind='independent_summary',fresh_minima=256,zero_choices=5,availability_states=256,component_certificates=41,core_five_subset_candidates=count,core_minimum_covers=5,zero_mismatches=mismatches,exact_recurrence_cached_states=exact.cache_info().currsize,rank=1,geometry='Inherited,not rerun',universal_recovery=False))
if __name__=='__main__':run('scripts/verify_rs0003_type35_core.py',main,{'audits/phase28-rs0003-type35-core/certificates.jsonl':'28de9bbcf65230ab73f1f28ed6e846b178e3f31acc7af848916da09a98dada61'},'independent')
