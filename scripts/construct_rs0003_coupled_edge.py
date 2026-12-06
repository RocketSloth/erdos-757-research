#!/usr/bin/env python3
"""Complete full-host addition,canonical residuals and882 exact charts."""
from pathlib import Path
from functools import cache
from collections import Counter
from fractions import Fraction as F
from itertools import combinations,product
import json,runpy
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/construct_rs0003_coupled_edge.py'
SOURCE='audits/phase28-rs0003-core8-exits/certificates.jsonl'
TREE={2,4,6,9,13,16,19}
def mask(vs):return sum(1<<v for v in set(vs))
def say(**r):print(json.dumps(r,sort_keys=True))
def parts(vertices,edges):
    rem=set(vertices);out=[]
    while rem:
        vs={min(rem)};old=set()
        while old!=vs:old=vs.copy();vs|=set().union(*(set(e) for e in edges if set(e)&vs))
        rem-=vs;out.append(sorted(vs))
    return out
@cache
def branch(es):
    if not es:return 0
    return min(((1<<v)|branch(tuple(e for e in es if not e&(1<<v))) for v in range(101) if es[0]&(1<<v)),key=lambda s:(s.bit_count(),s))
@cache
def alpha(adj):
    @cache
    def rec(s):
        if not s:return 0
        v=(s&-s).bit_length()-1;rest=s^(1<<v)
        return max(rec(rest),1+rec(rest&~adj[v]))
    return rec((1<<len(adj))-1)
def geometry(x,edges):
    pairs={x[i]+x[j]:(i,j) for i,j in combinations(range(101),2)};assert len(pairs)==5050
    actual={tuple(sorted((*pairs[2*x[v]],v))) for v in range(101) if 2*x[v] in pairs}
    assert actual==set(tuple(sorted(e)) for e in edges) and len(actual)==61
def emit():
    src=[json.loads(s) for s in (ROOT/SOURCE).read_bytes().splitlines()];assert len(src)==338
    ctypes=Counter();dh=Counter();half=Counter();degree_hist=Counter();charts=Counter();pool_count=F7=realized=0
    for r in src[1:-1]:
        old=src[0]['base_edges']+r['core_edges'];edges=old+[[2,9,100]];degree=Counter(v for e in edges for v in e)
        assert len(edges)==61 and set(degree)==set(range(101)) and max(degree.values())==3
        assert len(parts(range(101),edges))==1
        assert all(len(set(a)&set(b))<=1 for a,b in combinations(edges,2))
        d3=sorted(v for v in degree if degree[v]==3);assert set(d3)==set(r['degree3_vertices'])|{2,9};degree_hist[len(d3)]+=1
        em=set(map(frozenset,edges))
        for v in d3:
            pairs=[set(e)-{v} for e in edges if v in e]
            for a in product(*pairs):assert not(frozenset(a) in em and frozenset(set().union(*pairs)-set(a)) in em)
            F7+=1
        adj=tuple(mask(j for j,w in enumerate(d3) if w!=v and any(v in e and w in e for e in edges)) for v in d3)
        assert alpha(adj)==10 and {d3[j] for j in range(len(d3)) if adj[d3.index(2)]>>j&1}=={9}
        T=sorted(set(r['max_degree3_set'])|{2});ts=set(T);assert len(T)==10 and all(len(set(e)&ts)<=1 for e in edges)
        C=sorted((set(r['cover_H'])-set(range(21)))|TREE);assert len(C)==31 and all(set(e)&set(C) for e in edges)
        res=[e for e in edges if not set(e)&ts];vertices=set(range(101))-ts;assert len(vertices)==91 and len(res)==31
        D=sorted(ts-set(C));routes=[[min(set(e)&set(C)) for e in edges if v in e] for v in D];asks=set(v for q in routes for v in q)
        assert 100 not in asks
        comp=[];tabs=[]
        for vs in parts(vertices,res):
            es=[e for e in res if set(e)<=set(vs)];mm=tuple(sorted(map(mask,es)));cm=branch(mm);tau=cm.bit_count();n,m=len(vs),len(es);W=88*n+53*m-300*tau;L=600*tau-123*n-159*m
            req=mask(asks&set(vs));fm=req|branch(tuple(e for e in mm if not e&req))
            comp.append(dict(vertices=vs,edges=es,tau=tau,W=W,L=L,cover=[v for v in vs if cm>>v&1],full_forced_cover=[v for v in vs if fm>>v&1]))
            local=[mask(set(q)&set(vs)) for q in routes];table=[]
            for s in range(1<<len(D)):
                a=0
                for i,q in enumerate(local):
                    if s>>i&1:a|=q
                table.append(a.bit_count()+branch(tuple(e for e in mm if not e&a)).bit_count()-tau)
            tabs.append(table);ctypes[n,m,tau,L]+=1
        assert sum(c['tau'] for c in comp)==25 and sum(2*c['W'] for c in comp)==4302 and sum(c['L'] for c in comp)==-1122
        costs=[sum(tab[s] for tab in tabs) for s in range(1<<len(D))];assert len(D)-costs[-1]==max(s.bit_count()-e for s,e in enumerate(costs))==4
        dh[len(D),costs[-1]]+=1;pool_count+=len(costs);prob=[]
        for p in map(F,('0','1/8','1/3','1/2','1')):
            mean=sum(F(e)*p**s.bit_count()*(1-p)**(len(D)-s.bit_count()) for s,e in enumerate(costs))
            ledger=4302-1060+600*(len(D)*p-mean);prob.append(dict(p=str(p),mean=str(mean),ledger=str(ledger)))
            if p==F(1,2):half[str(ledger)]+=1
        arithmetic=[]
        if r['chosen_chart'] is not None:
            cell=next(c for c in r['arithmetic_cells'] if c['orientation']==r['chosen_chart']);values=[F(v)*cell['scale'] for v in src[0]['old_values']+cell['new_values']]
            assert all(v.denominator==1 for v in values);x=list(map(int,values));assert min(x)>0 and x[1]+x[12]==2*x[9]
            for middle,z in zip((100,2,9),(F(x[2]+x[9],2),F(2*x[2]-x[9]),F(2*x[9]-x[2]))):
                assert z.denominator==1;z=int(z);y=x+[z];assert len(set(y))==101
                if middle==9:
                    assert y[1]+y[12]==y[2]+y[100] and len({abs(y[a]-y[b]) for a,b in combinations((1,12,2,100),2)})<5
                    arithmetic.append(dict(middle=middle,new_value=str(z),status='pair_collision',pairs=[[1,12],[2,100]]));charts['pair_collision']+=1
                else:
                    geometry(y,edges);shift=max(0,1-min(y));assert (z>0)==(middle==100)
                    arithmetic.append(dict(middle=middle,new_value=str(z),status='valid_real',fixed_source_positive=z>0,translation=shift));charts['valid_real']+=1
            realized+=1
        say(kind='case',index=r['index'],injection=r['injection'],degree3=d3,T=T,maximum=10,all_maxima_hit_added_edge=True,C=C,D=D,routes=routes,
            peeling=[[60,100]]+r['peeling'],components=comp,pool_costs=costs,probabilities=prob,tau_H=31,tau_R=25,k=4,W=2821,t=10,ledger=5642,
            wrong_old_t_ledger=5748,wrong_drop_new_isolate_credit=5466,source_chart=r['chosen_chart'],arithmetic=arithmetic)
    assert ctypes=={(1,0,0,-123):1776,(3,1,1,72):6048,(5,2,1,-333):1680,(6,3,2,-15):96,(7,3,2,-138):240}
    assert dh=={(8,4):110,(9,5):226} and (pool_count,F7,realized)==(143872,8274,294) and charts=={'valid_real':588,'pair_collision':294}
    say(kind='summary',graphs=336,n=101,m=61,t=10,tauH=31,tauR=25,k=4,W=2821,ledger=5642,residual_components=9840,component_types={str(k):v for k,v in ctypes.items()},
        component_cover_subsets=142560,pools=pool_count,probability_controls=1680,F7_stars=F7,peeling_steps=20496,D_extra_histogram={str(k):v for k,v in dh.items()},
        half_ledger_histogram=dict(half),degree3_histogram=dict(degree_hist),realized_graphs=294,graph_only=42,arithmetic_candidates=882,valid_real_charts=588,
        fixed_source_positive_integer_charts=294,translated_positive_integer_charts=294,pair_excluded_charts=294,all_maxima_remove_added_edge=336,
        scope='finite full-host audit;one canonical residual per graph,all-maxima edge-removal proof; no unrestricted recovery/density')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_coupled_edge_io.py'))['run'](SELF,emit,{},'certificates')
