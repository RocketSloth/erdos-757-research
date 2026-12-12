"""Independent named-vertex edge-branch exact check, with no producer mathematics."""
from pathlib import Path
from functools import lru_cache
from hashlib import sha256
from collections import Counter
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_extension_minima_io import run
R=Path(__file__).resolve().parents[1];D='audits/phase28-rs0003-extension-minima'
def emit(r):print(json.dumps(r,sort_keys=True,separators=(',',':')))
def main():
    def rows(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
    cert=rows(D+'/certificates.jsonl');original=rows('audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl');atlas=rows('audits/phase28-rs0003-mechanism-atlas/certificates.jsonl')
    models={r['tid']:r for r in original if r['kind']=='maximum_T'};cases={(r['tid'],r['bits']):r for r in original if r['kind']=='case'};full=original[0]['full_edges'];cost={};tau={};parts_count=0
    def named_groups(edges):
        parent={v:v for e in edges for v in e}
        def find(v):
            while v!=parent[v]:parent[v]=parent[parent[v]];v=parent[v]
            return v
        for e in edges:
            a=min(e)
            for v in e:parent[find(v)]=find(a)
        groups={}
        for e in edges:groups.setdefault(find(min(e)),[]).append(e)
        return [tuple(sorted(g)) for g in groups.values()]
    @lru_cache(None)
    def solve(edges):
        assert solve.cache_info().currsize<500000
        if not edges:return 0
        groups=named_groups(edges)
        if len(groups)>1:return sum(solve(g) for g in groups)
        e=min(edges,key=lambda a:(len(a),a))
        return 1+min(solve(tuple(d for d in edges if v not in d)) for v in e)
    def exact(constraints):
        edges={frozenset(e) for e in constraints};minimal={e for e in edges if not any(d<e for d in edges)}
        parent={v:v for e in minimal for v in e}
        def find(v):
            while v!=parent[v]:parent[v]=parent[parent[v]];v=parent[v]
            return v
        for e in minimal:
            anchor=min(e)
            for v in e:parent[find(v)]=find(anchor)
        groups={}
        for e in minimal:groups.setdefault(find(min(e)),[]).append(tuple(sorted(e)))
        return sum(solve(tuple(sorted(g))) for g in groups.values()),sorted((sorted({v for e in g for v in e}),solve(tuple(sorted(g)))) for g in groups.values())
    def pairs(t,m):
        selected={v for i,v in enumerate(models[t]['T']) if m&(2**i)}
        return [x['pair'] for a in models[t]['attachment_maps'] if a['center'] in selected for x in a['incident']]
    expected={(r['tid'],s) for r in atlas if r['kind']=='mechanism' for s in range(512) if set(i for i in range(9) if s&(2**i))<=set(r['coupled_factor_indices'])}
    minimum_rows=[r for r in cert if r['kind']=='minimum'];assert len(minimum_rows)==len(expected)==680 and {(r['tid'],r['mask']) for r in minimum_rows}==expected
    old_union={(r['tid'],r['mask']) for r in atlas if r['kind']=='source_case'};remaining=json.loads((R/'audits/phase28-rs0003-mechanism-atlas/remaining-extension-minima.json').read_bytes());assert expected-old_union=={(r['tid'],r['mask']) for r in remaining['keys']} and len(expected-old_union)==580
    for r in minimum_rows:
        t=r['tid'];m=r['mask'];model=models[t];src=cases[t,m];edges=model['residual_edges']+pairs(t,m);value,components=exact(edges)
        assert value==r['tau']==src['tau'] and r['cost']==value-model['base_tau']==src['extra'] and r['credit']==m.bit_count()-r['cost']
        assert r['T']==model['T'] and r['selected_centers']==[v for i,v in enumerate(model['T']) if m&(2**i)] and r['baseline']==model['base_tau']
        assert r['residual_cover']==src['residual_cover'] and r['full_cover']==src['full_cover'] and r['constraints_sha256_lf']==src['constraints_sha256_lf']
        assert len(r['residual_cover'])==len(set(r['residual_cover']))==value and set(r['residual_cover'])<=set(model['vertices']) and all(set(e)&set(r['residual_cover']) for e in edges)
        assert r['full_cover']==sorted(set(r['residual_cover'])|(set(model['T'])-set(r['selected_centers']))) and all(set(e)&set(r['full_cover']) for e in full)
        assert sorted((c['vertices'],c['tau']) for c in r['components'])==components
        for c in r['components']:
            named=[frozenset(v for v in range(101) if e&(2**v)) for e in c['edges_bitmasks']]
            assert set().union(*named)==set(c['vertices']) and len(c['cover'])==c['tau'] and set(c['cover'])<=set(c['vertices']) and all(e&set(c['cover']) for e in named)
        cost[t,m]=r['cost'];tau[t,m]=value;parts_count+=len(components);emit(dict(kind='exact_minimum',tid=t,mask=m,tau=value,cost=r['cost'],new=(t,m) not in old_union))
    def state(t,A):
        allowed={i for i in range(9) if A&(2**i)};allowed_selections=[m for tt,m in expected if tt==t and {i for i in range(9) if m&(2**i)}<=allowed]
        credit={s:s.bit_count()-cost[t,s] for s in allowed_selections};q=max(credit.values());zero=[s for s in allowed_selections if cost[t,s]==0];z=max(s.bit_count() for s in zero)
        return q,z,sorted(s for s in allowed_selections if credit[s]==q),sorted(s for s in zero if s.bit_count()==z)
    old_ext={(r['tid'],r['minimal_mask'],r['mask']):r for r in atlas if r['kind']=='extension'};extensions=[r for r in cert if r['kind']=='extension'];assert len(extensions)==len(old_ext)==356 and {(r['tid'],r['minimal_mask'],r['mask']) for r in extensions}==set(old_ext)
    repairs=0;hist=Counter();payments=Counter();witnesses=0;failures=0
    for r in extensions:
        t=r['tid'];M=r['minimal_mask'];A=r['mask'];old=old_ext[t,M,A];q,z,qs,zs=state(t,A);q0,z0,baseqs,basezs=state(t,M)
        assert (q,z,qs,zs)==(r['Q'],r['rZ'],r['Q_attainers'],r['rZ_attainers']) and baseqs==[M] and q0-z0==1
        for f in ['Q','rZ','Q_attainers','rZ_attainers']:assert r[f]==old[f]
        for w in old['attainer_witnesses']:
            assert w['tau']==tau[t,w['selection']] and w['cost']==cost[t,w['selection']] and w['residual_cover']==cases[t,w['selection']]['residual_cover'];witnesses+=1
        U={i for i in range(9) if A&(2**i) and not M&(2**i)}
        monotone=[s for tt,s in expected if tt==t and s&M==M and s&~A==0];best=min(monotone,key=lambda s:(-(s.bit_count()-cost[t,s]),(s^M).bit_count(),s));J=best^M;payment=cost[t,best]-cost[t,M];b=z-z0;lower=1+J.bit_count()-payment-b
        assert r['monotone_best_selection']==best and r['added_selection']==J and r['payment']==payment and r['zero_rank_increase']==b and r['conditional_gap_lower']==lower and r['gap']==q-z and lower<=q-z
        C=cases[t,M]['residual_cover']
        assert r['old_forced_selection_transport_probes']==old['forced_selection_transport_probes']
        for p in r['old_forced_selection_transport_probes']:
            miss=[e for e in pairs(t,A) if not set(e)&set(C)];assert p['missed_demand_pairs']==miss and p['feasible_as_selection_A']==(len(miss)==0);failures+=bool(miss)
        if q>z:
            cover=r['repair_cover'];assert cover==cases[t,best]['residual_cover'] and len(cover)==tau[t,best] and all(set(e)&set(cover) for e in models[t]['residual_edges']+pairs(t,best))
            assert r['repair_full_cover']==cases[t,best]['full_cover'] and r['old_cover']==C and r['residual_add']==sorted(set(cover)-set(C)) and r['residual_remove']==sorted(set(C)-set(cover))
            assert len(r['residual_add'])-len(r['residual_remove'])==payment and payment+b<=J.bit_count() and lower>0
            repairs+=1;payments[str(payment)]+=1
        else:assert t==0 and lower==0
        hist[str(q-z)]+=1
    controls=[r for r in cert if r['kind']=='rank_hypothesis_countercontrol'];assert len(controls)==1;c=controls[0];assert c['M']==14 and c['A']==15 and c['selection']==14 and c['J']==0 and c['payment']==0 and c['zero_rank_increase']==1 and state(0,14)[:2]==(2,1) and state(0,15)[:2]==(2,2)
    s=cert[-1];assert s['new_minima']==580 and s['fresh_domain_minima']==680 and repairs==342 and hist=={'1':342,'0':14} and witnesses==4701 and failures==339 and s['payment_histogram']==dict(payments)
    emit(dict(kind='independent_summary',fresh_minima=680,new_minima=580,union_controls=100,component_occurrences=parts_count,edge_recurrence_cached_states=solve.cache_info().currsize,extension_occurrences=356,attainer_witnesses=4701,conditional_repair_certificates=342,extension_gap_histogram=dict(hist),payment_histogram=dict(payments),forced_selection_transport_failures=339,rank_countercontrols=1,geometry='Inherited,not rerun',universal_recovery=False))
if __name__=='__main__':run('scripts/verify_rs0003_extension_minima.py',main,{'audits/phase28-rs0003-extension-minima/certificates.jsonl':'6572041ebd4703453808093e22032aa7a461b89c70bafaf847d0a9fbabea8915'},'independent')
