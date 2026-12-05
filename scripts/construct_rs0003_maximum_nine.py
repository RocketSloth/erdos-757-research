#!/usr/bin/env python3
"""Exact residual edge branching and cover-lift certificates; no math imports."""
from pathlib import Path
from functools import cache
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
import json,runpy
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/construct_rs0003_maximum_nine.py'
SOURCE='audits/phase28-rs0003-core8-exits/certificates.jsonl'
def mask(vs):return sum(1<<v for v in set(vs))
def say(**r):print(json.dumps(r,sort_keys=True))
@cache
def cover(es):
    if not es:return 0
    return min(((1<<v)|cover(tuple(e for e in es if not e&(1<<v)))
        for v in range(100) if es[0]&(1<<v)),key=lambda s:(s.bit_count(),s))
def parts(vertices,edges):
    unseen=set(vertices);out=[]
    while unseen:
        vs={min(unseen)};old=set()
        while vs!=old:
            old=vs.copy();vs|=set().union(*(set(e) for e in edges if set(e)&vs))
        unseen-=vs;es=[list(e) for e in edges if set(e)<=vs]
        out.append((sorted(vs),es))
    return out
def emit():
    rows=[json.loads(s) for s in (ROOT/SOURCE).read_bytes().splitlines()];assert len(rows)==338
    setup=rows[0];totals=Counter();pool_count=subsets=arithmetic=integral=0;d_hist=Counter();bad_hist=Counter();cohorts=Counter()
    patterns=set();means=Counter()
    for r in rows[1:-1]:
        edges=setup['base_edges']+r['core_edges'];T=set(r['max_degree3_set']);C=set(r['cover_H']);D=sorted(T-C)
        assert len(T)==9 and len(C)==31 and all(set(e)&C for e in edges)
        degrees=Counter(v for e in edges for v in e);assert all(degrees[v]==3 for v in T)
        assert all(len(set(e)&T)<=1 for e in edges);assert len([e for e in edges if set(e)&T])==27
        res=[e for e in edges if not set(e)&T];vertices=set(range(100))-T
        assert len(vertices)==91 and len(res)==33 and max(Counter(v for e in res for v in e).values())<=2
        routes={str(v):[[i,min(set(e)&C)] for i,e in enumerate(edges) if v in e] for v in D}
        all_requests=set(w for pairs in routes.values() for i,w in pairs)
        comp=[];tables=[]
        for vs,es in parts(vertices,res):
            em=tuple(sorted(map(mask,es)));minimum=cover(em);tau=minimum.bit_count();n,m=len(vs),len(es)
            W=88*n+53*m-300*tau;L=53*(n-m)-2*W;signature=(n,m,tau,L)
            totals[signature]+=1;subsets+=1<<n
            @cache
            def forced(a,em=em,tau=tau):return a.bit_count()+cover(tuple(e for e in em if not e&a)).bit_count()-tau
            asks=mask(set(vs)&all_requests);fm=asks|cover(tuple(e for e in em if not e&asks))
            assert fm.bit_count()-tau==forced(asks)
            comp.append(dict(vertices=vs,edges=es,tau=tau,minimum_cover=[v for v in vs if minimum>>v&1],W=W,L=L,
                full_requests=[v for v in vs if asks>>v&1],full_forced_cover=[v for v in vs if fm>>v&1],full_extra=forced(asks)))
            local=[mask(w for i,w in routes[str(v)] if w in vs) for v in D]
            tab=[]
            for s in range(1<<len(D)):
                a=0
                for i,req in enumerate(local):
                    if s>>i&1:a|=req
                tab.append(forced(a))
            tables.append(tab)
        tauR=sum(c['tau'] for c in comp);gamma=sum(2*c['W'] for c in comp);loss=sum(c['L'] for c in comp)
        signature=Counter((len(c['vertices']),len(c['edges'])) for c in comp)
        assert signature in (Counter({(1,0):3,(3,1):16,(5,2):5,(6,3):1,(9,4):1}),Counter({(1,0):2,(3,1):16,(5,2):5,(7,3):1,(9,4):1}))
        assert (tauR,gamma,loss)==(26,3914,-840)
        costs=[sum(t[s] for t in tables) for s in range(1<<len(D))];k=9-(31-tauR)
        assert k==4 and len(D)-costs[-1]==k and max(s.bit_count()-e for s,e in enumerate(costs))==k
        pool_count+=len(costs);d_hist[len(D),costs[-1]]+=1;patterns.add(tuple(sorted(T)))
        probabilities=[]
        for preload in (False,True):
            for p in map(F,('0','1/8','1/3','1/2','1')):
                count=len(D)-preload;mean=F(0)
                for s,e in enumerate(costs):
                    if preload and not s&1:continue
                    b=s.bit_count()-preload;mean+=e*p**b*(1-p)**(count-b)
                initial=costs[1] if preload else 0
                ledger=gamma-106*9+600*(int(preload)+count*p-mean)
                probabilities.append(dict(preload_first=preload,p=str(p),initial=initial,mean=str(mean),incremental=str(mean-initial),ledger=str(ledger)))
                if not preload and p==F(1,2):means[str(ledger)]+=1
        nonpos=sum(c['full_extra'] for c in comp if c['L']<=0);iso=sum(c['full_extra'] for c in comp if not c['edges'])
        isolates=sum(not c['edges'] for c in comp);bad_hist[nonpos,iso]+=1
        assert nonpos>=iso>=1
        chart=None
        if r['chosen_chart'] is not None:
            cell=next(c for c in r['arithmetic_cells'] if c['orientation']==r['chosen_chart']);scale=cell['scale']
            rational=list(map(F,setup['old_values']))+list(map(F,cell['new_values']));x=[v*scale for v in rational]
            assert len(x)==len(set(x))==100 and min(x)>0 and all(v.denominator==1 for v in x)
            pairs={x[i]+x[j]:(i,j) for i,j in combinations(range(100),2)};assert len(pairs)==4950
            actual={tuple(sorted((*pairs[2*x[v]],v))) for v in range(100) if 2*x[v] in pairs}
            assert actual==set(tuple(sorted(e)) for e in edges) and len(actual)==60
            chart=dict(orientation=cell['orientation'],scale=scale,fixed_source_integer=scale==1)
            arithmetic+=1;integral+=scale==1;cohorts['realized']+=1
        else:cohorts['graph_only']+=1
        say(kind='case',index=r['index'],injection=r['injection'],T=sorted(T),D=D,routes=routes,components=comp,
            tau_R=tauR,tau_H=31,t=9,k=k,W=2680,sum_gamma=gamma,sum_L=loss,pool_costs=costs,
            deterministic_ledger=5360,probabilities=probabilities,long_term=0,arithmetic=chart,
            wrong_omit_nonpositive=5360+600*nonpos,wrong_omit_isolate_cost=5360+600*iso,
            wrong_drop_isolate_gamma=5360-176*isolates,wrong_old_t=5466,wrong_old_k=7760)
    assert dict(totals)=={(1,0,0,-123):768,(3,1,1,72):5376,(5,2,1,-333):1680,(6,3,2,-15):96,(7,3,2,-138):240,(9,4,3,57):336}
    assert (pool_count,subsets,arithmetic,integral,len(patterns))==(49408,307200,294,66,2)
    say(kind='summary',cases=336,component_count=sum(totals.values()),component_types={str(k):v for k,v in totals.items()},
        represented_cover_subsets=subsets,pools=pool_count,probability_controls=3360,maximum_patterns=len(patterns),
        tauR=26,k=4,t=9,W=2680,ledger=5360,sum_gamma=3914,sum_L=-840,
        D_cost_histogram={str(k):v for k,v in d_hist.items()},nonpositive_isolate_cost_histogram={str(k):v for k,v in bad_hist.items()},
        half_ledger_histogram=dict(means),realized=arithmetic,fixed_source_integral=integral,graph_only=42,
        scope='one supplied maximum-nine set per graph; all maxima and general recovery remain open')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_maximum_io.py'))['run'](SELF,emit,{},'certificates')
