"""Construct physical baseline certificates and all zero supports from a core theorem."""
from pathlib import Path
from itertools import combinations
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_uniform_core_io import run
R=Path(__file__).resolve().parents[1]
def emit(r):print(json.dumps(r,sort_keys=True,separators=(',',':')))
def main():
    rows=[json.loads(s) for s in (R/'audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl').read_bytes().splitlines()]
    m=next(r for r in rows if r['kind']=='maximum_T' and r['tid']==10);T=m['T'];E=m['residual_edges'];core={0,1,2,3,6,9,12,15,18};outside=[29,31,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53]
    domain=[s for s in range(512) if s&~383==0];groups=[{v} for v in m['vertices']]
    for e in E:
        hit=[g for g in groups if g&set(e)];new=set().union(*hit);groups=[g for g in groups if not g&set(e)]+[new]
    groups.sort(key=lambda g:min(g));base=[];cover_candidates=packing_candidates=0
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
    emit(dict(kind='setup',tid=10,domain_mask=383,off_coordinate=7,T=T,vertices=m['vertices'],residual_edges=E,attachment_maps=m['attachment_maps'],core=sorted(core),outside_cover=outside,source_base='4013a7b74c087661faee2b74b92de3b2a716af06',geometry='Inherited PR87,not rerun'))
    for i,g in enumerate(groups):base.append(cert(g,[],f'component-{i}'))
    assert len(base)==24 and sum(r['tau'] for r in base)==26 and next(r for r in base if set(r['vertices'])==core)['tau']==3
    for v in [4,7,10,14,17,19,22]:
        b=next(r for r in base if v in r['vertices']);r=cert(b['vertices'],[v],'unsupported-'+str(v));assert r['tau']==b['tau']+1
    path=cert(next(r for r in base if 30 in r['vertices'])['vertices'],[30,31],'paid21-path');assert path['tau']==3
    assert set(outside).isdisjoint(core) and len(outside)==23 and all(set(e)&set(outside) for e in E if not set(e)<=core)
    leaf=[3,6,9,12,15,18];unsupported=[4,7,10,14,17,19];pairs=lambda s:[x['pair'] for i,a in enumerate(m['attachment_maps']) if s>>i&1 for x in a['incident']]
    for i in range(6):
        ps=pairs(1<<i);forcing=[leaf[i],unsupported[i]];assert forcing in ps
        other=[p for p in ps if p!=forcing];assert len(other)==2 and all(set(p).isdisjoint(core) and set(p)&set(outside) for p in other)
        emit(dict(kind='free_forcing',coordinate=i,center=T[i],leaf=leaf[i],unsupported=unsupported[i],forcing_pair=forcing,other_pairs=other,outside_hits=[sorted(set(p)&set(outside)) for p in other]))
    assert [7,30] in pairs(64) and [10,31] in pairs(64) and [4,22] in pairs(256)
    emit(dict(kind='paid_exclusions',mask=320,center21_forcing=[[7,30],[10,31]],center21_path_lower=3,center21_path_baseline=2,center32_pair=[4,22],center32_both_isolated=True))
    zeros=[];fails=[]
    for s in domain:
        zero=not s&320 and s.bit_count()<=2 and all((s&g).bit_count()<=1 for g in [3,12,48])
        if zero:
            forced=[leaf[i] for i in range(6) if s>>i&1];covered=[bool(s&g) for g in [3,12,48]];C=sorted(outside+forced+[j for j in range(3) if not covered[j]])
            assert len(C)==26 and len(set(C))==26 and all(set(e)&set(C) for e in E+pairs(s))
            full=sorted(set(C)|(set(T)-{v for i,v in enumerate(T) if s>>i&1}));assert all(set(e)&set(full) for e in rows[0]['full_edges'])
            zeros.append(s);emit(dict(kind='zero_witness',mask=s,forced_leaves=forced,core_cover=sorted(set(C)&core),outside_cover=outside,residual_cover=C,full_cover=full))
    assert len(zeros)==19
    for A in domain:
        rank=min(2,sum(bool(A&g) for g in [3,12,48]));att=[s for s in zeros if s&A==s and s.bit_count()==rank];assert att
        emit(dict(kind='availability',mask=A,rank=rank,attainers=att))
    emit(dict(kind='failure_control',name='untruncated-partition-rank',mask=21,pair_masks=[5,17,20],all_pair_zero=all(p in zeros for p in [5,17,20]),claimed_rank=3,actual_rank=2,forced_leaves=[3,9,15]))
    emit(dict(kind='failure_control',name='outside-compatibility-omitted',free_selection=1,appended_demand=[4,22],core_admissible=True,zero_impossible=True,scope='Abstract grouped-demand control,not a new arithmetic host'))
    emit(dict(kind='summary',components=24,baseline=26,outside_minimum=23,component_certificates=32,unsupported_queries=7,paid_path_queries=1,cover_candidates=cover_candidates,packing_candidates=packing_candidates,zero_choices=19,availability_states=256,rank=2,conditional_core_theorem=True,actual_named_factor=True,geometry='Inherited,not rerun',universal_recovery=False,assignments_complete=False))
if __name__=='__main__':run('scripts/construct_rs0003_uniform_core.py',main,{},'certificates')
