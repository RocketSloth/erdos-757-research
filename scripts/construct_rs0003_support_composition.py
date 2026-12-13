"""Complete component minimum-cover profiles and exact positive-demand composition."""
from pathlib import Path
from functools import lru_cache
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_support_composition_io import run
R=Path(__file__).resolve().parents[1]
def emit(r):print(json.dumps(r,sort_keys=True,separators=(',',':')))
def points(mask):return [i for i in range(mask.bit_length()) if mask>>i&1]
def main():
    rows=[json.loads(s) for s in (R/'audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl').read_bytes().splitlines()];inp=json.loads((R/'audits/phase28-rs0003-type35-core/next-support-composition-inputs.json').read_bytes());prior=[json.loads(s) for s in (R/'audits/phase28-rs0003-extension-minima/certificates.jsonl').read_bytes().splitlines()]
    totals=dict(components=0,profiles=0,profile_recurrence_states=0,composition_candidates=0,retained_coverage_masks=0,selection_states=0,availability_states=0,zero_choices=0,augmentation_pairs=0,augmentation_failures=0,relaxation_false_positives=0)
    emit(dict(kind='input',source_base='60f0c7a29d454cee36be00b49ed7a04aeb3d3281',domains=inp['domains'],geometry='Inherited PR87,not rerun'))
    for dom in inp['domains']:
        tid=dom['tid'];B=dom['domain_mask'];m=next(r for r in rows if r['kind']=='maximum_T' and r['tid']==tid);E=m['residual_edges'];T=m['T'];V=m['vertices'];cases={r['bits']:r for r in rows if r['kind']=='case' and r['tid']==tid};old={r['mask']:r['cost'] for r in prior if r['kind']=='minimum' and r['tid']==tid};gs=[{v} for v in V]
        for e in E:
            hit=[g for g in gs if g&set(e)];gs=[g for g in gs if g not in hit]+[set().union(*hit)]
        gs.sort(key=min);demands=[dict(coordinate=i,center=a['center'],pair=q['pair']) for i,a in enumerate(m['attachment_maps']) if B>>i&1 for q in a['incident']];U={v for d in demands for v in d['pair']};components=[]
        emit(dict(kind='model',tid=tid,domain_mask=B,T=T,vertices=V,residual_edges=E,attachment_maps=m['attachment_maps'],baseline=m['base_tau'],demands=demands))
        for j,g in enumerate(gs):
            boundary=sorted(g&U);ub=sum(1<<v for v in boundary);es=tuple(sorted(sum(1<<v for v in e) for e in E if set(e)<=g))
            @lru_cache(None)
            def build(edges):
                assert build.cache_info().currsize<500000
                if not edges:return 0,((0,0),)
                edge=min(edges,key=lambda e:(e.bit_count(),e));best=10**9;out={}
                for v in points(edge):
                    n,pr=build(tuple(e for e in edges if not e>>v&1));n+=1
                    if n<best:best=n;out={}
                    if n!=best:continue
                    for p,c in pr:
                        a=p|((1<<v)&ub);cover=c|(1<<v)
                        if a not in out or cover<out[a]:out[a]=cover
                    assert len(out)<=4096
                return best,tuple(sorted(out.items()))
            tau,profiles=build(es);pack=[]
            for s in range(1<<len(es)):
                sel=[e for k,e in enumerate(es) if s>>k&1]
                if len(sel)>len(pack) and sum(e.bit_count() for e in sel)==sum(sel).bit_count():pack=sel
            assert len(pack)==tau
            ps=[dict(support=points(p),cover=points(c)) for p,c in profiles]
            assert all(len(p['cover'])==tau and all(set(e)&set(p['cover']) for e in E if set(e)<=g) and set(p['support'])==set(p['cover'])&set(boundary) for p in ps)
            r=dict(kind='component_profiles',tid=tid,index=j,vertices=sorted(g),edges=[e for e in E if set(e)<=g],boundary=boundary,tau=tau,packing=[points(e) for e in pack],profiles=ps,recurrence_states=build.cache_info().currsize);components.append(r);emit(r);totals['profiles']+=len(ps);totals['profile_recurrence_states']+=build.cache_info().currsize
        assert sum(c['tau'] for c in components)==m['base_tau'];totals['components']+=len(components)
        cov={0:0};relaxed=0
        for comp in components:
            pp=[]
            for p in comp['profiles']:
                support=set(p['support']);hits=sum(1<<k for k,d in enumerate(demands) if support&set(d['pair']));pp.append((hits,sum(1<<v for v in p['cover'])));relaxed|=hits
            new={}
            for a,ca in cov.items():
                for b,cb in pp:
                    totals['composition_candidates']+=1;assert totals['composition_candidates']<=2000000;key=a|b;cover=ca|cb
                    if key not in new or cover<new[key]:new[key]=cover
            keep=[]
            for k in sorted(new,key=lambda k:(-k.bit_count(),k)):
                if not any(k&q==k for q in keep):keep.append(k)
            cov={k:new[k] for k in sorted(keep)};assert len(cov)<=8192
        totals['retained_coverage_masks']+=len(cov);emit(dict(kind='coverage_antichain',tid=tid,coverage=[dict(mask=k,residual_cover=points(c)) for k,c in cov.items()]))
        domain=[s for s in range(512) if not s&~B];assert len(domain)==dom['states'] and set(old)==set(domain);zero=[];false=[]
        for s in domain:
            need=sum(1<<k for k,d in enumerate(demands) if s>>d['coordinate']&1);witnesses=[c for k,c in cov.items() if need&k==need];z=bool(witnesses);assert z==(old[s]==0)
            C=points(min(witnesses)) if z else None;full=sorted(set(C)|(set(T)-{v for i,v in enumerate(T) if s>>i&1})) if z else None
            if z:
                zero.append(s);assert len(C)==m['base_tau'] and set(C)<=set(V) and all(set(e)&set(C) for e in E+[d['pair'] for d in demands if s>>d['coordinate']&1]) and all(set(e)&set(full) for e in rows[0]['full_edges'])
            if need&relaxed==need and not z:false.append(s)
            emit(dict(kind='selection',tid=tid,mask=s,zero=z,residual_cover=C,full_cover=full))
        for A in domain:
            choices=[s for s in zero if s&A==s];rank=max(s.bit_count() for s in choices);emit(dict(kind='availability',tid=tid,mask=A,rank=rank,attainers=[s for s in choices if s.bit_count()==rank]))
        pairs=0;bad=[]
        for a in zero:
            for b in zero:
                if a.bit_count()>=b.bit_count():continue
                pairs+=1
                if not any(a|(1<<i) in zero for i in range(9) if b>>i&1 and not a>>i&1):bad.append(dict(smaller=a,larger=b))
        emit(dict(kind='family_summary',tid=tid,zero_masks=zero,rank=max(s.bit_count() for s in zero),augmentation_pairs=pairs,augmentation_failures=bad,relaxed_union_coverage=relaxed,relaxation_false_positives=false))
        for k,v in [('selection_states',len(domain)),('availability_states',len(domain)),('zero_choices',len(zero)),('augmentation_pairs',pairs),('augmentation_failures',len(bad)),('relaxation_false_positives',len(false))]:totals[k]+=v
    m=next(r for r in rows if r['kind']=='maximum_T' and r['T']==[5,7,10,14,17,20,22,25,29]);assert m['tid']==8
    for s,c in [(2,0),(5,0),(3,1),(6,1)]:
        src=next(r for r in rows if r['kind']=='case' and r['tid']==8 and r['bits']==s);assert src['extra']==c;emit(dict(kind='original_nonmatroid_control',tid=8,mask=s,cost=c,tau=src['tau'],residual_cover=src['residual_cover']))
    assert totals['selection_states']==totals['availability_states']==680 and totals['zero_choices']==40 and totals['augmentation_pairs']==147 and totals['augmentation_failures']==0
    emit(dict(kind='summary',**totals,original_nonmatroid_minima=4,general_matroid_claim=False,geometry='Inherited,not rerun',universal_recovery=False,assignments_complete=False))
if __name__=='__main__':run('scripts/construct_rs0003_support_composition.py',main,{},'certificates')
