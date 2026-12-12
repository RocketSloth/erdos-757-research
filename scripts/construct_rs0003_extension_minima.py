"""Fresh bounded minima by binary include/exclude recursion and explicit repair witnesses."""
from pathlib import Path
from functools import lru_cache
from hashlib import sha256
from collections import Counter
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_extension_minima_io import run
R=Path(__file__).resolve().parents[1];ATLAS='audits/phase28-rs0003-mechanism-atlas/certificates.jsonl';ALL='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';INPUT='audits/phase28-rs0003-mechanism-atlas/next-extension-recertification-inputs.json'
def output(r):print(json.dumps(r,sort_keys=True,separators=(',',':')))
def read(p):return [json.loads(x) for x in (R/p).read_bytes().splitlines()]
def bits(n):return [i for i in range(n.bit_length()) if n>>i&1]
def norm(edges):
    ordered=sorted(set(edges),key=lambda e:(e.bit_count(),e));kept=[]
    for e in ordered:
        if not any(e&d==d for d in kept):kept.append(e)
    return tuple(sorted(kept))
@lru_cache(None)
def minimum(edges):
    assert minimum.cache_info().currsize<500000
    if not edges:return 0
    if edges[0]==0:return 1000
    forced=sum(e for e in edges if e.bit_count()==1)
    if forced:return forced.bit_count()+minimum(norm(e for e in edges if not e&forced))
    parts=components(edges)
    if len(parts)>1:return sum(minimum(es) for vertices,es in parts)
    degree=Counter(v for e in edges for v in bits(e));v=min(degree,key=lambda v:(-degree[v],v));bit=1<<v
    include=norm(e for e in edges if not e&bit)
    exclude=norm(e&~bit for e in edges)
    return min(1+minimum(include),minimum(exclude))
def components(edges):
    left=list(edges);parts=[]
    while left:
        group=[left.pop()];vertices=group[0];change=True
        while change:
            change=False
            for e in left[:]:
                if e&vertices:group.append(e);vertices|=e;left.remove(e);change=True
        parts.append((vertices,tuple(sorted(group))))
    return sorted(parts)
def main():
    atlas=read(ATLAS);source=read(ALL);full=source[0]['full_edges'];models={r['tid']:r for r in source if r['kind']=='maximum_T'};cases={(r['tid'],r['bits']):r for r in source if r['kind']=='case'}
    mechanisms=[r for r in atlas if r['kind']=='mechanism'];union={(r['tid'],r['mask']) for r in atlas if r['kind']=='source_case'}
    domain={(r['tid'],s) for r in mechanisms for s in range(512) if s&~r['coupled_factor_mask']==0};remaining=json.loads((R/'audits/phase28-rs0003-mechanism-atlas/remaining-extension-minima.json').read_bytes())
    assert len(domain)==680 and len(union)==100 and domain-union=={(r['tid'],r['mask']) for r in remaining['keys']} and len(domain-union)==580
    def demands(t,m):return [x['pair'] for i,a in enumerate(models[t]['attachment_maps']) if m>>i&1 for x in a['incident']]
    fresh={};component_occurrences=0
    output(dict(kind='setup',base='2dcc2eef6b6ef4e09b3ee18bdffd34d1f56fab50',domain=680,new_minima=580,repeated_union_controls=100,arithmetic_geometry='Inherited PR87,not rerun',method='binary vertex inclusion/exclusion;canonical constraint components;explicit source upper covers'))
    for tid,mask in sorted(domain):
        model=models[tid];r=cases[tid,mask];edges=norm(sum(1<<v for v in e) for e in model['residual_edges']+demands(tid,mask));cover=set(r['residual_cover']);fc=r['full_cover'];components_out=[]
        selected=[v for i,v in enumerate(model['T']) if mask>>i&1]
        assert cover<=set(model['vertices']) and len(cover)==len(r['residual_cover'])==r['tau']
        assert sorted(cover|(set(model['T'])-set(selected)))==fc and all(set(e)&set(fc) for e in full)
        for vertices,es in components(edges):
            value=minimum(es);w=sorted(cover&set(bits(vertices)))
            assert len(w)==value and all(e&sum(1<<v for v in w) for e in es)
            components_out.append(dict(vertices=bits(vertices),edges_bitmasks=list(es),tau=value,cover=w));component_occurrences+=1
        value=sum(c['tau'] for c in components_out);assert value==r['tau'];cost=value-model['base_tau'];assert cost==r['extra'] and r['credit']==mask.bit_count()-cost
        ch=sha256((json.dumps(list(edges),separators=(',',':'))+'\n').encode()).hexdigest();assert ch==r['constraints_sha256_lf']
        fresh[tid,mask]=cost
        output(dict(kind='minimum',tid=tid,mask=mask,T=model['T'],selected_centers=selected,baseline=model['base_tau'],tau=value,cost=cost,credit=r['credit'],constraints_sha256_lf=ch,residual_cover=r['residual_cover'],full_cover=fc,components=components_out,prior_union_control=(tid,mask) in union))
    def state(t,m):
        choices=[s for tt,s in domain if tt==t and s&m==s];q=max(s.bit_count()-fresh[t,s] for s in choices);z=max(s.bit_count() for s in choices if fresh[t,s]==0)
        return dict(mask=m,Q=q,rZ=z,Q_attainers=sorted(s for s in choices if s.bit_count()-fresh[t,s]==q),rZ_attainers=sorted(s for s in choices if fresh[t,s]==0 and s.bit_count()==z))
    statuses=Counter();repair_hist=Counter();bound_slack=Counter();witness_count=0;failures=0;repairs=0;countercontrol=None
    for old in [r for r in atlas if r['kind']=='extension']:
        tid=old['tid'];M=old['minimal_mask'];A=old['mask'];U=A^M;a=state(tid,A);base=state(tid,M);d=base['Q']-base['rZ'];b=a['rZ']-base['rZ']
        for f in ['Q','rZ','Q_attainers','rZ_attainers']:assert a[f]==old[f]
        assert base['Q_attainers']==[M] and d==1 and A&M==M
        for s in set(a['Q_attainers']+a['rZ_attainers']):
            w=next(w for w in old['attainer_witnesses'] if w['selection']==s);r=cases[tid,s]
            assert w['tau']==r['tau'] and w['cost']==fresh[tid,s] and w['residual_cover']==r['residual_cover'] and w['full_cover']==r['full_cover'];witness_count+=1
        C=cases[tid,M]['residual_cover'];probes=[]
        for p in old['forced_selection_transport_probes']:
            missed=[e for e in demands(tid,A) if not set(e)&set(C)];assert p['from_selection']==M and p['missed_demand_pairs']==missed and p['feasible_as_selection_A']==(not missed);failures+=bool(missed);probes.append(p)
        candidates=[M|j for j in range(512) if j&~U==0];best=min(candidates,key=lambda s:(-(s.bit_count()-fresh[tid,s]),(s^M).bit_count(),s));J=best^M;payment=fresh[tid,best]-fresh[tid,M];lower=d+J.bit_count()-payment-b
        assert 0<=payment and 0<=b<=U.bit_count() and lower<=a['Q']-a['rZ']
        record=dict(kind='extension',tid=tid,minimal_mask=M,**a,gap=a['Q']-a['rZ'],monotone_best_selection=best,added_selection=J,payment=payment,zero_rank_increase=b,conditional_gap_lower=lower,old_forced_selection_transport_probes=probes)
        if record['gap']:
            assert lower>0;D=cases[tid,best]['residual_cover'];added=sorted(set(D)-set(C));removed=sorted(set(C)-set(D));assert len(added)-len(removed)==payment and payment+b<=J.bit_count()+d-1
            record.update(status='Conditional repair/rank hypotheses certified in this finite domain',repair_cover=D,repair_full_cover=cases[tid,best]['full_cover'],residual_add=added,residual_remove=removed,old_cover=C)
            repairs+=1;repair_hist[str(payment)]+=1;bound_slack[str(J.bit_count()-payment-b)]+=1
        else:
            assert tid==0 and lower==0;record['status']='Gap disappears by zero-rank catch-up'
            if A==15:countercontrol=dict(kind='rank_hypothesis_countercontrol',tid=0,M=14,A=15,selection=14,old_Q=2,new_Q=2,old_rZ=1,new_rZ=2,J=0,payment=0,zero_rank_increase=1,invalid_if_rank_increase_omitted=True,old_cover=cases[0,14]['residual_cover'],new_zero_attainers=a['rZ_attainers'])
        statuses[str(record['gap'])]+=1;output(record)
    assert countercontrol and repairs==342 and witness_count==4701 and failures==339 and statuses=={'1':342,'0':14}
    output(countercontrol)
    output(dict(kind='summary',fresh_domain_minima=680,new_minima=580,union_controls=100,component_occurrences=component_occurrences,exact_recurrence_cached_states=minimum.cache_info().currsize,extension_occurrences=356,attainer_witnesses=4701,extension_gap_histogram=dict(statuses),conditional_repair_certificates=repairs,payment_histogram=dict(repair_hist),repair_margin_histogram=dict(bound_slack),forced_selection_transport_failures=failures,rank_hypothesis_countercontrols=1,universal_recovery=False,assignments_complete=False))
if __name__=='__main__':run('scripts/construct_rs0003_extension_minima.py',main,{},'certificates')
