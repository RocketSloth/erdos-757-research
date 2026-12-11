#!/usr/bin/env python3
"""Direct hyperedge covers and exhaustive small-graph matching lists."""
from pathlib import Path
from functools import cache
from collections import Counter
from itertools import combinations
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_positive_cost.py'
SOURCE='audits/phase28-rs0003-zero-cost-families/certificates.jsonl'
def say(**r):print(json.dumps(r,sort_keys=True))
def mask(vs):return sum(1<<v for v in set(vs))
@cache
def cover(es):
    if not es:return 0
    return min(((1<<v)|cover(tuple(e for e in es if not e>>v&1)) for v in range(100) if es[0]>>v&1),key=lambda C:(C.bit_count(),C))
def subs(s):
    t=s
    while True:
        yield t
        if not t:break
        t=(t-1)&s
def matchings(n,es):
    def rec(vs):
        if not vs:return [(0,())]
        v=min(vs);rest=vs-{v};out=rec(rest)
        for w in sorted(rest):
            if (min(v,w),max(v,w)) in es:
                out+= [(sat|(1<<v)|(1<<w),tuple(sorted(((v,w),)+M))) for sat,M in rec(rest-{w})]
        return out
    return rec(set(range(n)))
def emit():
    source=[json.loads(s) for s in (ROOT/SOURCE).read_bytes().splitlines()];cs=[r for r in source if r['kind']=='component'];hist=Counter();mismatch=low=total=0;circuits=Counter();maxq=maxe=0
    say(kind='setup',source=SOURCE,components=679,control_graph_vertices=list(range(6)),control_domain='all simple labelled graphs on n=0..5;all vertex subsets;no symmetry cut')
    for c in cs:
        es=tuple(sorted(mask(e) for e in c['edges']));tau=cover(es).bit_count();assert tau==c['tau'];reps=c['representatives'];rows=[];cost=[]
        for s,old in enumerate(c['profiles']):
            A=[v for j,v in enumerate(reps) if s>>j&1];F=mask(A);C=F|cover(tuple(e for e in es if not e&F));e=C.bit_count()-tau;assert e==old['extra'];cost.append(e);rows.append(dict(bits=s,representatives=A,extra=e,cover=sorted(v for v in c['vertices'] if C>>v&1)))
        zz={s for s,e in enumerate(cost) if not e};assert sorted(zz)==c['zero_masks']
        for s,row in enumerate(rows):
            r=max(t.bit_count() for t in subs(s) if t in zz);q=s.bit_count()-r;e=row['extra'];assert r==c['rank_table'][s] and (q+1)//2<=e<=q
            free=min(t for t in subs(s) if t in zz and t.bit_count()==r);row.update(rank=r,nullity=q,maximum_free_subset=free,lower_slack=2*e-q,upper_slack=q-e);hist[s.bit_count(),e,q]+=1;mismatch+=e!=q;low+=s.bit_count()<=3;total+=1;maxq=max(maxq,q);maxe=max(maxe,e)
        circuits.update(s.bit_count() for s in c['circuit_masks']);say(kind='component',id=c['id'],vertices=c['vertices'],edges=c['edges'],representatives=reps,tau=tau,profiles=rows,circuit_masks=c['circuit_masks'])
    graphs=controlsets=0;controls=Counter();first={}
    for n in range(6):
        complete=list(combinations(range(n),2))
        for g in range(1<<len(complete)):
            es={e for i,e in enumerate(complete) if g>>i&1};allM=matchings(n,es);nu=max(len(M) for sat,M in allM);maxM=[(sat,M) for sat,M in allM if len(M)==nu];vals=[]
            for A in range(1<<n):
                nd=max(len(M) for sat,M in allM if not sat&A);e=nu-nd;q=min((sat&A).bit_count() for sat,M in maxM);assert (q+1)//2<=e<=q
                witness=min(M for sat,M in maxM if (sat&A).bit_count()==q);vals.append(dict(bits=A,extra=e,nullity=q,maximum_matching=witness));controls[A.bit_count(),e,q]+=1;controlsets+=1
                if e and e==q:first.setdefault('upper',dict(n=n,graph=g,edges=sorted(es),bits=A,extra=e,nullity=q))
                if e and q==2*e:first.setdefault('lower',dict(n=n,graph=g,edges=sorted(es),bits=A,extra=e,nullity=q))
            zero={r['bits'] for r in vals if not r['extra']}
            for r in vals:rank=max(s.bit_count() for s in subs(r['bits']) if s in zero);assert r['nullity']==r['bits'].bit_count()-rank;r['rank']=rank
            graphs+=1;say(kind='control_graph',n=n,graph=g,edges=sorted(es),nu=nu,profiles=vals,all_matchings=len(allM))
    assert len(cs)==679 and total==20384 and low==9721 and mismatch==9346 and circuits=={1:667,2:986,3:87,4:4} and graphs==1100 and controlsets==33867
    say(kind='summary',components=679,source_local_subsets=total,recovered_low_order_entries=low,source_excess_nullity_mismatches=mismatch,source_histogram={str(k):v for k,v in hist.items()},circuit_histogram=dict(circuits),max_source_nullity=maxq,max_source_extra=maxe,control_graphs=graphs,control_subsets=controlsets,control_histogram={str(k):v for k,v in controls.items()},sharp_controls=first,violations=0,scope='general graph deletion-cost/nullity bounds plus complete finite local audit;private points only for cover interpretation;no global recovery/density')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_positive_cost_io.py'))['run'](SELF,emit,{},'certificates')
