#!/usr/bin/env python3
"""Retained leaf-edge graph,canonical covers,pools and complete charts."""
from pathlib import Path
from collections import Counter
from functools import cache
from fractions import Fraction as F
from itertools import combinations,product
import json,runpy
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/construct_rs0003_leaf_coupling.py'
SOURCE='audits/phase28-rs0003-core8-exits/certificates.jsonl'
TREE={0,4,7,9,13,15,19};COUPLED=((30,53,54),(31,55,56),(53,55,100))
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
def cover(es):
    if not es:return 0
    return min(((1<<v)|cover(tuple(e for e in es if not e&(1<<v))) for v in range(101) if es[0]&(1<<v)),key=lambda s:(s.bit_count(),s))
@cache
def alpha(adj):
    @cache
    def rec(s):
        if not s:return 0
        v=(s&-s).bit_length()-1;rest=s^(1<<v);return max(rec(rest),1+rec(rest&~adj[v]))
    return rec((1<<len(adj))-1)
def geometry(x,edges):
    pairs={x[a]+x[b]:(a,b) for a,b in combinations(range(101),2)};assert len(pairs)==5050
    actual={tuple(sorted((*pairs[2*x[v]],v))) for v in range(101) if 2*x[v] in pairs}
    assert actual==set(tuple(sorted(e)) for e in edges) and len(actual)==61
def emit():
    src=[json.loads(s) for s in (ROOT/SOURCE).read_bytes().splitlines()];assert len(src)==338
    cm=tuple(sorted(map(mask,COUPLED)));base=cover(cm).bit_count();control=[]
    for s in range(4):
        a=mask(v for i,v in enumerate((30,31)) if s>>i&1);c=a|cover(tuple(e for e in cm if not e&a))
        control.append(dict(extra=c.bit_count()-base,cover=[v for v in range(101) if c>>v&1]))
    assert base==2 and [q['extra'] for q in control]==[0,0,0,1]
    say(kind='setup',coupled_vertices=[30,31,53,54,55,56,100],coupled_edges=COUPLED,root_ports=[30,31],root_forced=control)
    types=Counter();dh=Counter();half=Counter();pools=F7=realized=valid=bad=0
    for s in src[1:-1]:
        old=src[0]['base_edges']+s['core_edges'];edges=old+[[53,55,100]];degree=Counter(v for e in edges for v in e)
        assert Counter(v for e in old for v in e)[53]==Counter(v for e in old for v in e)[55]==1
        assert degree[53]==degree[55]==2 and degree[100]==1 and max(degree.values())==3 and len(parts(range(101),edges))==1
        assert all(len(set(a)&set(b))<=1 for a,b in combinations(edges,2))
        d3=sorted(v for v,d in degree.items() if d==3);assert d3==s['degree3_vertices'] and not set(d3)&{53,55,100}
        adj=tuple(mask(j for j,w in enumerate(d3) if w!=v and any(v in e and w in e for e in edges)) for v in d3);assert alpha(adj)==9
        em=set(map(frozenset,edges))
        for v in d3:
            pairs=[set(e)-{v} for e in edges if v in e]
            for chosen in product(*pairs):assert not(frozenset(chosen) in em and frozenset(set().union(*pairs)-set(chosen)) in em)
            F7+=1
        T=s['max_degree3_set'];ts=set(T);assert len(T)==9 and all(len(set(e)&ts)<=1 for e in edges)
        C=sorted((set(s['cover_H'])-set(range(21))-{30})|TREE|{53});assert len(C)==31 and all(set(e)&set(C) for e in edges)
        res=[e for e in edges if not set(e)&ts];vertices=set(range(101))-ts;assert len(res)==34 and len(vertices)==92
        assert max(Counter(v for e in res for v in e).values())<=2
        D=sorted(ts-set(C));routes=[[min(set(e)&set(C)) for e in edges if v in e] for v in D];asks=set(v for q in routes for v in q)
        comp=[];tables=[]
        for vs in parts(vertices,res):
            es=[e for e in res if set(e)<=set(vs)];mm=tuple(sorted(map(mask,es)));opt=cover(mm);tau=opt.bit_count();n,m=len(vs),len(es);W=88*n+53*m-300*tau;L=600*tau-123*n-159*m
            a=mask(set(vs)&asks);forced=a|cover(tuple(e for e in mm if not e&a))
            comp.append(dict(vertices=vs,edges=es,tau=tau,W=W,L=L,cover=[v for v in vs if opt>>v&1],full_forced_cover=[v for v in vs if forced>>v&1]))
            local=[mask(set(q)&set(vs)) for q in routes];table=[]
            for bits in range(1<<len(D)):
                take=0
                for i,a in enumerate(local):
                    if bits>>i&1:take|=a
                table.append(take.bit_count()+cover(tuple(e for e in mm if not e&take)).bit_count()-tau)
            tables.append(table);types[n,m,tau,L]+=1
        coupled=next(c for c in comp if 100 in c['vertices']);assert coupled['vertices']==[30,31,53,54,55,56,100] and set(map(frozenset,coupled['edges']))==set(map(frozenset,COUPLED))
        assert sum(c['tau'] for c in comp)==26 and sum(2*c['W'] for c in comp)==4196 and sum(c['L'] for c in comp)==-1122
        costs=[sum(t[bits] for t in tables) for bits in range(1<<len(D))];assert max(bits.bit_count()-e for bits,e in enumerate(costs))==len(D)-costs[-1]==4
        pools+=len(costs);dh[len(D),costs[-1]]+=1;prob=[]
        for p in map(F,('0','1/8','1/3','1/2','1')):
            mean=sum(F(e)*p**bits.bit_count()*(1-p)**(len(D)-bits.bit_count()) for bits,e in enumerate(costs));ledger=4196-954+600*(len(D)*p-mean)
            prob.append(dict(p=str(p),mean=str(mean),ledger=str(ledger)))
            if p==F(1,2):half[str(ledger)]+=1
        arithmetic=[]
        if s['chosen_chart'] is not None:
            chart=next(c for c in s['arithmetic_cells'] if c['orientation']==s['chosen_chart']);xx=[F(v)*chart['scale'] for v in src[0]['old_values']+chart['new_values']]
            assert all(v.denominator==1 for v in xx);x=list(map(int,xx));assert min(x)>0 and x[30]+x[54]==2*x[53] and x[31]+x[56]==2*x[55]
            for middle,z in zip((100,53,55),(F(x[53]+x[55],2),F(2*x[53]-x[55]),F(2*x[55]-x[53]))):
                assert z.denominator==1;z=int(z);y=x+[z];assert len(set(y))==101
                if middle==100:
                    assert z>0;geometry(y,edges);valid+=1;arithmetic.append(dict(middle=middle,new_value=str(z),status='positive_integer_fixed_source'))
                else:
                    pair=[[30,54],[55,100]] if middle==53 else [[31,56],[53,100]]
                    assert sum(y[v] for v in pair[0])==sum(y[v] for v in pair[1]) and len({abs(y[a]-y[b]) for a,b in combinations(sum(pair,[]),2)})<5
                    arithmetic.append(dict(middle=middle,new_value=str(z),status='pair_collision',new_positive=z>0,pairs=pair));bad+=1
            realized+=1
        say(kind='case',index=s['index'],injection=s['injection'],original_edges=old,degree3=d3,T=T,maximum=9,all_maxima_retain_added_edge=True,C=C,D=D,routes=routes,
            peeling=[[60,100]]+s['peeling'],components=comp,pool_costs=costs,probabilities=prob,tau_H=31,tau_R=26,k=4,W=2821,t=9,ledger=5642,
            wrong_reused_t10_ledger=5536,source_chart=s['chosen_chart'],arithmetic=arithmetic)
    assert types=={(1,0,0,-123):768,(3,1,1,72):4704,(5,2,1,-333):1680,(6,3,2,-15):96,(7,3,2,-138):576,(9,4,3,57):336}
    assert dh=={(7,3):96,(8,4):212,(9,5):28} and (pools,F7,realized,valid,bad)==(80896,7602,294,294,588)
    say(kind='summary',graphs=336,n=101,m=61,t=9,tauH=31,tauR=26,k=4,W=2821,ledger=5642,residual_components=8160,component_cover_subsets=344832,
        component_types={str(k):v for k,v in types.items()},D_extra_histogram={str(k):v for k,v in dh.items()},pools=pools,probability_controls=1680,
        half_ledger_histogram=dict(half),F7_stars=F7,peeling_steps=20496,all_maxima_retain_added_edge=336,realized_graphs=294,graph_only=42,
        arithmetic_candidates=882,positive_integer_fixed_source_charts=294,pair_exclusions=588,root_forced_profile=[0,0,0,1],
        scope='retained edge for all maxima,one canonical residual per graph;no unrestricted recovery/density')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_leaf_coupling_io.py'))['run'](SELF,emit,{},'certificates')
