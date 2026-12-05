#!/usr/bin/env python3
"""All tied maximum sets and direct hyperedge-branching cover checks."""
from pathlib import Path
from functools import cache
from collections import Counter
from itertools import product
import json,runpy
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/construct_rs0003_all_maximum.py'
SOURCE='audits/phase28-rs0003-core8-exits/certificates.jsonl'
def mask(vs):return sum(1<<v for v in set(vs))
def say(**r):print(json.dumps(r,sort_keys=True))
@cache
def maxima(adj):
    @cache
    def rec(s):
        if not s:return 0,(0,)
        v=(s&-s).bit_length()-1;rest=s^(1<<v)
        a,aa=rec(rest);b,bb=rec(rest&~adj[v]);b+=1;bb=tuple(t|(1<<v) for t in bb)
        if a>b:return a,aa
        if b>a:return b,bb
        both=tuple(sorted(aa+bb));assert len(both)==len(set(both));return a,both
    return rec((1<<len(adj))-1)
@cache
def cover(es):
    if not es:return 0
    return min(((1<<v)|cover(tuple(e for e in es if not e&(1<<v))) for v in range(100) if es[0]&(1<<v)),key=lambda s:(s.bit_count(),s))
def parts(vertices,edges):
    unseen=set(vertices);out=[]
    while unseen:
        part={min(unseen)};old=set()
        while old!=part:old=part.copy();part|=set().union(*(set(e) for e in edges if set(e)&part))
        unseen-=part;out.append(sorted(part))
    return out
def emit():
    src=[json.loads(s) for s in (ROOT/SOURCE).read_bytes().splitlines()]
    prior=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-maximum-nine/certificates.jsonl').read_bytes().splitlines()]
    assert len(src)==338 and len(prior)==337
    catalog=[];ids={};cases=[];types=Counter();tauhist=Counter();isohist=Counter();spectra=Counter();counts=Counter();realhist=Counter();localhist=Counter()
    comp_count=full_subsets=dual_subsets=total=real_total=0;max_n=max_m=0
    for case in src[1:-1]:
        es=src[0]['base_edges']+case['core_edges'];degree=Counter(v for e in es for v in e);d3=sorted(v for v in degree if degree[v]==3)
        conflict=[sorted(set(e)&set(d3)) for e in es];local=[]
        for vs in parts(d3,[e for e in conflict if e]):
            adj=tuple(mask(j for j,w in enumerate(vs) if w!=v and any(v in e and w in e for e in conflict)) for v in vs)
            alpha,ss=maxima(adj);local.append(dict(vertices=vs,alpha=alpha,maxima=[sorted(v for j,v in enumerate(vs) if s>>j&1) for s in sorted(ss)]))
            localhist[len(vs),alpha,len(ss)]+=1
        assert sorted(len(l['vertices']) for l in local) in ([10,12],[10,13]) and sum(l['alpha'] for l in local)==9
        C=set(case['cover_H']);assert len(C)==31 and all(set(e)&C for e in es)
        choices=[];case_tau=Counter()
        for chosen in product(*(l['maxima'] for l in local)):
            T=sorted(v for vs in chosen for v in vs);ts=set(T);res=[e for e in es if not set(e)&ts]
            assert len(T)==len(ts)==9 and len(res)==33 and all(len(set(e)&ts)<=1 for e in es)
            assert max(Counter(v for e in res for v in e).values())<=2
            D=sorted(ts-C);endpoints=[[min(set(e)&C) for e in es if v in e] for v in D]
            asks=set(v for q in endpoints for v in q);partids=[];tauR=iso=gamma=loss=extra=positive=nonpos_cost=iso_cost=0
            for vs in parts(set(range(100))-ts,res):
                edges=[sorted(e) for e in res if set(e)<=set(vs)];em=tuple(sorted(map(mask,edges)));key=(tuple(vs),em)
                if key not in ids:
                    cm=cover(em);tau=cm.bit_count();n,m=len(vs),len(edges);W=88*n+53*m-300*tau;L=53*(n-m)-2*W
                    ids[key]=len(catalog);catalog.append(dict(kind='component',id=len(catalog),vertices=vs,edges=edges,tau=tau,W=W,L=L,cover=[v for v in vs if cm>>v&1]))
                c=catalog[ids[key]];partids.append(c['id']);a=mask(set(vs)&asks)
                e=a.bit_count()+cover(tuple(e for e in em if not e&a)).bit_count()-c['tau'];assert e>=0
                n,m=len(vs),len(edges);types[n,m,c['tau'],c['L']]+=1;comp_count+=1;full_subsets+=1<<n;dual_subsets+=1<<m
                tauR+=c['tau'];iso+=not edges;gamma+=2*c['W'];loss+=c['L'];extra+=e;positive+=c['L']>0
                if c['L']<=0:nonpos_cost+=e
                if not edges:iso_cost+=e
                max_n=max(max_n,n);max_m=max(max_m,m)
            k=9-(31-tauR);assert len(D)-extra==k and gamma-106*9+600*k==5360
            assert loss==53*58-gamma and 2<=iso<=5
            choices.append(dict(T=T,components=partids,endpoints=endpoints,values=[tauR,k,iso,len(D),extra,positive,nonpos_cost,iso_cost]))
            tauhist[tauR]+=1;isohist[iso]+=1;case_tau[tauR]+=1;total+=1
            if case['chosen_chart'] is not None:realhist[tauR]+=1;real_total+=1
        assert len(choices)==len({tuple(c['T']) for c in choices})
        canonical=next(j for j,c in enumerate(choices) if c['T']==prior[case['index']]['T']);assert choices[canonical]['values'][0:2]==[26,4]
        lo=min(range(len(choices)),key=lambda j:(choices[j]['values'][0],choices[j]['T']))
        hi=min(range(len(choices)),key=lambda j:(-choices[j]['values'][0],choices[j]['T']))
        assert choices[lo]['values'][0]<choices[hi]['values'][0]
        cases.append(dict(kind='case',index=case['index'],injection=case['injection'],realized=case['chosen_chart'] is not None,local_components=local,
            choices=choices,canonical_index=canonical,minimum_index=lo,maximum_index=hi))
        spectra[str(sorted(case_tau))]+=1;counts[len(choices)]+=1
    assert (total,comp_count,full_subsets,dual_subsets,real_total,max_n,max_m)==(10170,255510,39150134352,5970396,9570,27,13)
    assert tauhist=={25:3648,26:4872,27:1458,28:192} and isohist=={2:3390,3:2460,4:2400,5:1920}
    say(kind='setup',catalog_size=len(catalog),cases=336,choice_value_fields=['tau_R','k','isolates','D_size','extra','positive_L_components','nonpositive_extra','isolate_extra'],
        route_recipe='D=sorted(T minus source31cover); endpoints follow D order then original source edge order',source=SOURCE,
        scope='all maximum-nine selections of336 fixed graphs; inherited294 realizations and42 graph-only exclusions')
    for c in catalog:print(json.dumps(c,sort_keys=True))
    for c in cases:print(json.dumps(c,sort_keys=True))
    say(kind='summary',graphs=336,selections=total,realized_selections=real_total,graph_only_selections=total-real_total,catalog_size=len(catalog),component_occurrences=comp_count,
        catalog_dual_subsets=sum(1<<len(c['edges']) for c in catalog),
        component_types={str(k):v for k,v in types.items()},
        max_component_vertices=max_n,max_component_edges=max_m,expanded_vertex_cover_subsets=full_subsets,expanded_dual_matching_subsets=dual_subsets,
        tau_R_histogram=dict(tauhist),isolate_histogram=dict(isohist),spectra=dict(spectra),selections_per_graph=dict(counts),realized_tau_R_histogram=dict(realhist),
        local_maximum_histogram={str(k):v for k,v in localhist.items()},ledger=5360,t=9,W=2680,all_positive_residual_selections=0,
        scope='finite all-maximum census; not arbitrary-host recovery or density')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_all_maximum_io.py'))['run'](SELF,emit,{},'certificates')
