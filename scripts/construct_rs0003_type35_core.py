"""Physical complete core-support classification and uniform named zero family."""
from pathlib import Path
from itertools import combinations
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_type35_core_io import run
R=Path(__file__).resolve().parents[1]
def emit(r):print(json.dumps(r,sort_keys=True,separators=(',',':')))
def main():
    rows=[json.loads(s) for s in (R/'audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl').read_bytes().splitlines()];m=next(r for r in rows if r['kind']=='maximum_T' and r['tid']==35);E=m['residual_edges'];T=m['T'];cases={r['bits']:r for r in rows if r['kind']=='case' and r['tid']==35};groups=[{v} for v in m['vertices']]
    for e in E:
        hit=[g for g in groups if g&set(e)];groups=[g for g in groups if g not in hit]+[set().union(*hit)]
    groups.sort(key=lambda g:min(g));core=next(g for g in groups if 0 in g);base=[];cover_candidates=packing_candidates=0
    outside=[29,31,33,34,36,37,39,41,42,43,44,45,46,47,48,49,50,51,52,53];covers=[[1,2,3,38,40],[1,3,15,38,40],[1,3,18,38,40],[2,3,9,38,40],[2,3,12,38,40]];cp=[[3,4,5],[1,9,12],[2,15,18],[38,65,66],[40,69,70]]
    emit(dict(kind='setup',tid=35,domain_mask=447,off_coordinate=6,T=T,vertices=m['vertices'],residual_edges=E,attachment_maps=m['attachment_maps'],core=sorted(core),core_covers=covers,core_packing=cp,outside_cover=outside,source_base='bc608e6727a2deffb7b250ff3260352ed338f1b9',geometry='Inherited PR87,not rerun'))
    def cert(vs,F,label):
        nonlocal cover_candidates,packing_candidates
        vs=sorted(vs);es=[e for e in E if set(e)<=set(vs)];F=set(F);cover=None
        for n in range(len(F),len(vs)+1):
            for c in combinations(vs,n):
                cover_candidates+=1
                if F<=set(c) and all(set(e)&set(c) for e in es):cover=list(c);break
            if cover is not None:break
        rem=[e for e in es if not set(e)&F];pack=[]
        for s in range(1<<len(rem)):
            packing_candidates+=1;sel=[e for i,e in enumerate(rem) if s>>i&1];flat=[v for e in sel for v in e]
            if len(flat)==len(set(flat)) and len(sel)>len(pack):pack=sel
        assert cover is not None and len(cover)==len(F)+len(pack)
        r=dict(kind='component_certificate',label=label,vertices=vs,edges=es,forced=sorted(F),cover=cover,packing=pack,tau=len(cover));emit(r);return r
    for i,g in enumerate(groups):base.append(cert(g,[],f'component-{i}'))
    assert len(base)==24 and sum(r['tau'] for r in base)==25 and next(r for r in base if 0 in r['vertices'])['tau']==5
    for v in [4,5,6,7,10,14,17,19,22,23]:
        b=next(r for r in base if v in r['vertices']);r=cert(b['vertices'],[v],'unsupported-'+str(v));assert r['tau']==b['tau']+1
    r=cert(next(g for g in groups if 30 in g),[30,31],'paid21-path');assert r['tau']==3
    for a,b in combinations([9,12,15,18],2):assert cert(core,[a,b],f'port-pair-{a}-{b}')['tau']==6
    es=[e for e in E if set(e)<=core];flat=[v for e in cp for v in e];assert len(flat)==len(set(flat)) and all(e in es for e in cp)
    assert len(core)==19 and all(len(c)==5 and all(set(e)&set(c) for e in es) for c in covers)
    # Logical classification:packing excludes0/6/10/24;036 forces3;24538/241040 force38/40;012 requires1 or2.
    assert set([0,6,10,24]).isdisjoint(flat) and [0,3,6] in es and [24,5,38] in es and [24,10,40] in es and [0,1,2] in es
    assert len(outside)==20 and set(outside).isdisjoint(core) and all(set(e)&set(outside) for e in E if not set(e)<=core)
    pairs=lambda s:[x['pair'] for i,a in enumerate(m['attachment_maps']) if s>>i&1 for x in a['incident']]
    for i,leaf,u in [(1,9,10),(2,12,14),(3,15,17),(4,18,19)]:
        ps=pairs(1<<i);forcing=[leaf,u];assert forcing in ps;other=[p for p in ps if p!=forcing];assert len(other)==2 and all(set(p).isdisjoint(core) and set(p)&set(outside) for p in other)
        emit(dict(kind='free_forcing',coordinate=i,center=T[i],leaf=leaf,unsupported=u,forcing_pair=forcing,other_pairs=other))
    for s,p in [(1,[6,7]),(32,[7,30]),(32,[10,31]),(128,[4,22]),(256,[5,23])]:assert p in pairs(s)
    emit(dict(kind='paid_exclusions',mask=417,center8_pair=[6,7],center21_pairs=[[7,30],[10,31]],center32_pair=[4,22],center35_pair=[5,23]))
    for s in [0,2,4,8,16]:
        corecover=covers[0] if s==0 else next(c for c in covers if [9,12,15,18][s.bit_length()-2] in c);C=sorted(outside+corecover)
        assert len(C)==len(set(C))==25 and set(C)<=set(m['vertices']) and all(set(e)&set(C) for e in E+pairs(s))
        full=sorted(set(C)|(set(T)-{v for i,v in enumerate(T) if s>>i&1}));assert all(set(e)&set(full) for e in rows[0]['full_edges'])
        emit(dict(kind='zero_witness',mask=s,core_cover=corecover,outside_cover=outside,residual_cover=C,full_cover=full))
    for A in range(512):
        if A&~447:continue
        rank=int(bool(A&30));emit(dict(kind='availability',mask=A,rank=rank,attainers=[s for s in [2,4,8,16] if s&A==s] if rank else [0]))
    assert cases[10]['extra']==1 and cases[2]['extra']==cases[8]['extra']==0
    emit(dict(kind='failed_transport',name='type10-rank2-rule',mask=10,centers=[11,16],forced_core=[9,15],predicted_rank=2,actual_rank=1,actual_cost=1,positive_upper_cover=cases[10]['residual_cover']))
    old=json.loads((R/'audits/phase28-rs0003-uniform-core/certificates.jsonl').read_bytes().splitlines()[0])['outside_cover'];invalid=sorted(set(old)-set(m['vertices']));assert invalid==[35]
    emit(dict(kind='failed_transport',name='type10-outside-cover',old_cover=old,invalid_residual_points=invalid,reason='35 is removed in type35;actual core/outside partition differs'))
    emit(dict(kind='summary',components=24,baseline=25,core_minimum=5,core_minimum_covers=5,outside_minimum=20,component_certificates=41,unsupported_queries=10,paid_path_queries=1,port_pair_queries=6,cover_candidates=cover_candidates,packing_candidates=packing_candidates,zero_choices=5,availability_states=256,rank=1,failed_transports=2,geometry='Inherited,not rerun',universal_recovery=False,assignments_complete=False))
if __name__=='__main__':run('scripts/construct_rs0003_type35_core.py',main,{},'certificates')
