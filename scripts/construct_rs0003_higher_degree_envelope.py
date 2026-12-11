#!/usr/bin/env python3
"""Complete high-point subsets, vertex matchings, and exact named forcing cases."""
from pathlib import Path
from functools import cache
from itertools import combinations
import json,runpy
from collections import Counter
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_higher_degree_envelope.py';SOURCE='audits/phase28-rs0003-matching-unions/certificates.jsonl'
def say(**r):print(json.dumps(r,sort_keys=True))
def clean(es):return tuple(sorted(set(tuple(sorted(e)) for e in es)))
@cache
def cover(es):
    if not es:return ()
    if () in es:return None
    edge=min(es,key=lambda e:(len(e),e));choices=[]
    for v in edge:
        C=cover(tuple(e for e in es if v not in e))
        if C is not None:choices.append(tuple(sorted((*C,v))))
    return min(choices,key=lambda C:(len(C),C)) if choices else None
@cache
def matching(adj,mask):
    if not mask:return ()
    v=min((v for v in range(len(adj)) if mask>>v&1),key=lambda v:(-(adj[v]&mask).bit_count(),v));rest=mask^(1<<v);choices=[matching(adj,rest)];nn=adj[v]&rest
    while nn:
        b=nn&-nn;nn^=b;w=b.bit_length()-1;choices.append(tuple(sorted((*matching(adj,rest^b),tuple(sorted((v,w)))))))
    return min(choices,key=lambda M:(-len(M),M))
def emit():
    src=[json.loads(s) for s in (ROOT/SOURCE).read_bytes().splitlines()];source=[r for r in src if r['kind']=='state' and not r['matching_eligible']];families={};sourcebase=sourceforced=sourcebasecand=sourceforcedcand=smallfamilies=smallcases=smallcand=nonempty_small=0
    def family(es):
        es=clean(es)
        if es in families:return families[es]
        m=len(es);adj=tuple(sum(1<<j for j in range(m) if i!=j and set(es[i])&set(es[j])) for i in range(m));degree=Counter(v for e in es for v in e);Q=sorted(v for v,d in degree.items() if d>=3);M=matching(adj,(1<<m)-1);generic=cover(es);assert generic is not None;rows=[]
        for mask in range(1<<len(Q)):
            F={v for j,v in enumerate(Q) if mask>>j&1};B=[i for i,e in enumerate(es) if F&set(e)];remaining=((1<<m)-1)^sum(1<<i for i in B);MM=matching(adj,remaining);value=len(F)+m-len(B)-len(MM);C=set(F);hit=set(B)
            for i,j in MM:C.add(min(set(es[i])&set(es[j])));hit|={i,j}
            for i,e in enumerate(es):
                if i not in hit:C.add(min(e))
            assert F<=C and all(set(e)&C for e in es) and len(C)<=value and len(generic)<=value
            rows.append(dict(F=sorted(F),B=B,nu_deleted=len(MM),matching=MM,value=value,cover=sorted(C)))
        best=min(rows,key=lambda r:(r['value'],r['F'],r['cover']));assert best['value']==len(generic)==len(best['cover']);r=dict(kind='family',fid=len(families),E=[list(e) for e in es],Q=Q,nu=len(M),matching=M,pair_bound=m-len(M),tau=len(generic),generic_cover=list(generic),gap=m-len(M)-len(generic),candidates=rows,envelope=best['value'],optimal_F=best['F'],envelope_cover=best['cover']);assert r['gap']>=0;families[es]=r;say(**r);return r
    def case(domain,V,es,R,expected,identity):
        es=clean(es);R=set(R);base=family(es);B=[i for i,e in enumerate(es) if set(e)&R];rem=tuple(e for i,e in enumerate(es) if i not in B);res=family(rem);value=len(R)+res['envelope'];C=sorted(R|set(res['envelope_cover']));assert R<=set(V) and not R&set(res['envelope_cover']) and len(C)==value==expected and all(set(e)&set(C) for e in es)
        raw=len(R)-len(B)+base['nu']-res['nu'];corrected=raw+base['gap']-res['gap'];assert corrected==value-base['tau'];r=dict(kind='case',domain=domain,identity=identity,vertices=list(V),R=sorted(R),base_family=base['fid'],residual_family=res['fid'],B=B,forced_tau=value,expected_tau=expected,uncorrected_excess=raw,corrected_excess=corrected,cover=C);say(**r);return res
    assert len(source)==589
    for r in source:
        es=tuple(map(tuple,r['E0']));key=[r['tid'],r['boundary'],r['cid'],r['activation']];f=case('source',r['vertices'],es,(),r['actual_tau'],key);sourcebase+=1;sourcebasecand+=len(f['candidates']);assert f['gap']==0
        for q in r['point_certificates']:
            f=case('source',r['vertices'],es,[q['point']],q['actual_forced_tau'],key);sourceforced+=1;sourceforcedcand+=len(f['candidates']);assert f['gap']==0
    for n in range(5):
        possible=list(combinations(range(n),2))+list(combinations(range(n),3))
        for mask in range(1<<len(possible)):
            es=tuple(e for i,e in enumerate(possible) if mask>>i&1);smallfamilies+=1
            for forcedmask in range(1<<n):
                R={v for v in range(n) if forcedmask>>v&1};best=None
                for cmask in range(1<<n):
                    C={v for v in range(n) if cmask>>v&1}
                    if R<=C and all(set(e)&C for e in es):
                        candidate=(len(C),tuple(sorted(C)))
                        if best is None or candidate<best:best=candidate
                assert best is not None;f=case('small',range(n),es,R,best[0],[n,mask,forcedmask]);smallcases+=1;smallcand+=len(f['candidates']);nonempty_small+=bool(f['optimal_F'])
    star=family([[0,1],[0,2],[0,3]]);empty=family([]);assert star['tau']==1 and star['pair_bound']==2 and star['optimal_F']==[0] and star['gap']==1 and empty['gap']==0
    say(kind='control',family=star['fid'],residual_family=empty['fid'],R=[0],uncorrected_excess=-1,corrected_excess=0,forced_tau=1,scope='auxiliary common-point example,not arithmetic source host')
    assert (sourcebase,sourceforced,sourcebasecand,sourceforcedcand)==(589,14666,2168,47512) and (smallfamilies,smallcases)==(1044,16523)
    say(kind='summary',source_base_states=sourcebase,source_forced_states=sourceforced,source_base_candidates=sourcebasecand,source_forced_candidates=sourceforcedcand,small_hypergraphs=smallfamilies,small_forced_cases=smallcases,small_candidate_multiplicity=smallcand,small_nonempty_optimal_F_cases=nonempty_small,canonical_families=len(families),unique_subset_candidates=sum(len(f['candidates']) for f in families.values()),maximum_high_points=max(len(f['Q']) for f in families.values()),matching_vertex_states=matching.cache_info().currsize,generic_edge_cover_states=cover.cache_info().currsize,full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='general finite unit-cover forcing envelope/gap proof plus complete source/small finite verification;not density bound/whole-host minimization')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_higher_degree_envelope_io.py'))['run'](SELF,emit,{},'certificates')
