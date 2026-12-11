#!/usr/bin/env python3
"""Recursive high-point/edge-family domains, edge matchings, and vertex covers."""
from pathlib import Path
from functools import cache
from itertools import combinations
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_higher_degree_envelope.py';SOURCE='audits/phase28-rs0003-matching-unions/certificates.jsonl';CERT='audits/phase28-rs0003-higher-degree-envelope/certificates.jsonl';CERT_PIN='fc5f351f3d1d35eece59d41597017d73b50b04dd8f0712e0cfc09fc874383ff2'
def say(**r):print(json.dumps(r,sort_keys=True))
@cache
def matching(es):
    if not es:return ()
    degree=Counter(v for e in es for v in e);e=min(es,key=lambda e:(-sum(degree[v] for v in e),e));a=matching(tuple(f for f in es if f!=e));b=tuple(sorted((*matching(tuple(f for f in es if not set(f)&set(e))),e)));return min([a,b],key=lambda M:(-len(M),M))
def clean(es):
    ss={tuple(sorted(set(e))) for e in es};return tuple(sorted(e for e in ss if not any(set(f)<set(e) for f in ss)))
@cache
def cover(es):
    if not es:return 0,()
    if () in es:return None
    F={e[0] for e in es if len(e)==1}
    if F:
        r=cover(clean(e for e in es if not set(e)&F));return None if r is None else (len(F)+r[0],tuple(sorted(F|set(r[1]))))
    degree=Counter(v for e in es for v in e);v=min(degree,key=lambda v:(-degree[v],v));a=cover(clean(e for e in es if v not in e));b=cover(clean(set(e)-{v} for e in es));choices=[]
    if a is not None:choices.append((1+a[0],tuple(sorted((*a[1],v)))))
    if b is not None:choices.append(b)
    return min(choices) if choices else None
def subsets(V):
    if not V:yield ();return
    for S in subsets(V[1:]):yield S;yield tuple(sorted((V[0],*S)))
def check_matching(M,J,B=()):
    pairs=list(map(tuple,M));flat=[v for e in pairs for v in e];assert len(flat)==len(set(flat)) and all(e in J and not set(e)&set(B) for e in pairs)
def valid(C,es):return len(C)==len(set(C)) and all(set(e)&set(C) for e in es)
def small_cover(n,es,R):
    best=[None]
    def dfs(i,C):
        if i==n:
            if set(R)<=set(C) and valid(C,es):
                row=(len(C),tuple(C))
                if best[0] is None or row<best[0]:best[0]=row
            return
        if i not in R:dfs(i+1,C)
        dfs(i+1,(*C,i))
    dfs(0,());return best[0]
def emit():
    data=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];source=[json.loads(s) for s in (ROOT/SOURCE).read_bytes().splitlines()];families={r['fid']:r for r in data if r['kind']=='family'};cases={(r['domain'],tuple(r['identity']),tuple(r['R'])):r for r in data if r['kind']=='case'};summary=data[-1];assert set(families)==set(range(len(families))) and len({tuple(map(tuple,r['E'])) for r in families.values()})==len(families);info={};unique=0
    for fid,r in sorted(families.items()):
        es=tuple(map(tuple,r['E']));assert es==tuple(sorted(set(es))) and all(e and list(e)==sorted(set(e)) for e in es);m=len(es);degree=Counter(v for e in es for v in e);Q=sorted(v for v,d in degree.items() if d>=3);assert r['Q']==Q;J=tuple((i,j) for i in range(m) for j in range(i+1,m) if set(es[i])&set(es[j]));nu=len(matching(J));check_matching(r['matching'],J);assert len(r['matching'])==nu==r['nu'] and r['pair_bound']==m-nu;generic=cover(clean(es));assert generic is not None and generic[0]==r['tau'] and valid(r['generic_cover'],es) and len(r['generic_cover'])==r['tau'];assert r['gap']==m-nu-generic[0]>=0
        candidates={tuple(c['F']):c for c in r['candidates']};assert len(candidates)==len(r['candidates'])==1<<len(Q);values=[]
        for F in subsets(Q):
            c=candidates[F];B=[i for i,e in enumerate(es) if set(e)&set(F)];Jd=tuple(e for e in J if not set(e)&set(B));nud=len(matching(Jd));check_matching(c['matching'],J,B);value=len(F)+m-len(B)-nud;assert c['B']==B and c['nu_deleted']==nud==len(c['matching']) and c['value']==value and set(F)<=set(c['cover']) and valid(c['cover'],es) and len(c['cover'])<=value and generic[0]<=value;values.append(value);unique+=1
        assert min(values)==r['envelope']==generic[0] and tuple(r['optimal_F']) in candidates and candidates[tuple(r['optimal_F'])]['value']==r['envelope'] and r['envelope_cover']==candidates[tuple(r['optimal_F'])]['cover'] and len(r['envelope_cover'])==r['envelope'];info[fid]=(es,J,nu,generic[0]);say(kind='family_checked',fid=fid,constraints=m,high_points=len(Q),candidates=len(values),tau=generic[0],gap=r['gap'])
    used=set();sourcebase=sourceforced=basecand=forcecand=smallfamilies=smallcases=smallcand=nonempty_small=0
    def check_case(domain,V,es,R,expected,identity):
        key=(domain,tuple(identity),tuple(sorted(R)));assert key not in used;used.add(key);c=cases[key];base=families[c['base_family']];res=families[c['residual_family']];assert c['vertices']==list(V) and base['E']==[list(e) for e in sorted(es)];es=tuple(map(tuple,base['E']));B=[i for i,e in enumerate(es) if set(e)&set(R)];remaining=tuple(e for i,e in enumerate(es) if i not in B);assert c['B']==B and res['E']==[list(e) for e in remaining];J=info[base['fid']][1];nud=len(matching(tuple(e for e in J if not set(e)&set(B))));assert nud==res['nu'];value=len(R)+res['envelope'];C=c['cover'];assert c['forced_tau']==c['expected_tau']==value==expected and set(R)<=set(C)<=set(V) and valid(C,es) and len(C)==value;raw=len(R)-len(B)+base['nu']-nud;corrected=raw+base['gap']-res['gap'];assert c['uncorrected_excess']==raw and c['corrected_excess']==corrected==value-base['tau'];return res
    higher=[r for r in source if r['kind']=='state' and not r['matching_eligible']];assert len(higher)==589
    for r in higher:
        es=tuple(map(tuple,r['E0']));identity=[r['tid'],r['boundary'],r['cid'],r['activation']];res=check_case('source',r['vertices'],es,(),r['actual_tau'],identity);sourcebase+=1;basecand+=len(res['candidates']);assert res['gap']==0
        assert [q['point'] for q in r['point_certificates']]==r['vertices']
        for q in r['point_certificates']:
            res=check_case('source',r['vertices'],es,(q['point'],),q['actual_forced_tau'],identity);sourceforced+=1;forcecand+=len(res['candidates']);assert res['gap']==0
    for n in range(5):
        possible=list(combinations(range(n),2))+list(combinations(range(n),3))
        def walk(i,selected,mask):
            nonlocal smallfamilies,smallcases,smallcand,nonempty_small
            if i<len(possible):walk(i+1,selected,mask);walk(i+1,(*selected,possible[i]),mask|(1<<i));return
            smallfamilies+=1
            for k in range(n+1):
                for R in combinations(range(n),k):
                    forcedmask=sum(1<<v for v in R);best=small_cover(n,selected,R);assert best is not None;res=check_case('small',range(n),selected,R,best[0],[n,mask,forcedmask]);smallcases+=1;smallcand+=len(res['candidates']);nonempty_small+=bool(res['optimal_F'])
        walk(0,(),0)
    control=next(r for r in data if r['kind']=='control');star=families[control['family']];empty=families[control['residual_family']];assert star['E']==[[0,1],[0,2],[0,3]] and star['tau']==1 and star['pair_bound']==2 and star['optimal_F']==[0] and star['gap']==1 and empty['E']==[] and empty['gap']==0 and control['uncorrected_excess']==-1 and control['corrected_excess']==0 and control['forced_tau']==1
    assert used==set(cases) and (sourcebase,sourceforced,basecand,forcecand)==(589,14666,2168,47512) and (smallfamilies,smallcases)==(1044,16523)
    for name,value in [('source_base_states',sourcebase),('source_forced_states',sourceforced),('source_base_candidates',basecand),('source_forced_candidates',forcecand),('small_hypergraphs',smallfamilies),('small_forced_cases',smallcases),('small_candidate_multiplicity',smallcand),('small_nonempty_optimal_F_cases',nonempty_small),('canonical_families',len(families)),('unique_subset_candidates',unique)]:assert summary[name]==value,name
    say(kind='summary',source_base_states=sourcebase,source_forced_states=sourceforced,source_base_candidates=basecand,source_forced_candidates=forcecand,small_hypergraphs=smallfamilies,small_forced_cases=smallcases,small_candidate_multiplicity=smallcand,small_nonempty_optimal_F_cases=nonempty_small,canonical_families=len(families),unique_subset_candidates=unique,matching_edge_states=matching.cache_info().currsize,generic_vertex_cover_states=cover.cache_info().currsize,full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='independent recursive envelope/domain enumeration plus edge matchings/vertex covers/general gap checks;not density bound/human/formal approval')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_higher_degree_envelope_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
