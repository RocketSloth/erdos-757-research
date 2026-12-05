#!/usr/bin/env python3
"""Separate complete cover-subset, independence and probability checks."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations,product
from pathlib import Path
import json,runpy
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/verify_rs0003_maximum_nine.py'
CERT='audits/phase28-rs0003-maximum-nine/certificates.jsonl'
CERT_PIN='fca1ac2068c71cb2629452a5ce9bf10608205f147a9b24fda644760f525e8154'
def mask(vs):return sum(1<<v for v in set(vs))
def say(**r):print(json.dumps(r,sort_keys=True))
@cache
def independence(adj):
    legal=bytearray(1<<len(adj));legal[0]=1;answer=0
    for s in range(1,len(legal)):
        b=s&-s;i=b.bit_length()-1;rest=s^b
        legal[s]=bool(legal[rest] and not adj[i]&rest)
        if legal[s]:answer=max(answer,s.bit_count())
    return answer
def split(vertices,edges):
    neighbors={v:set() for v in vertices}
    for e in edges:
        for v in e:neighbors[v].update(e)
    out=[];unseen=set(vertices)
    while unseen:
        todo=[min(unseen)];part=set()
        while todo:
            v=todo.pop()
            if v in part:continue
            part.add(v);todo.extend(neighbors[v]-part)
        unseen-=part;out.append(sorted(part))
    return out
def full_geometry(x,edges):
    assert len(x)==len(set(x))==100 and min(x)>0 and all(v.denominator==1 for v in x)
    sums=sorted(x[i]+x[j] for i,j in combinations(range(100),2));assert len(sums)==4950
    assert all(a!=b for a,b in zip(sums,sums[1:]))
    order=sorted(range(100),key=lambda i:x[i]);actual=set();midpoints=set()
    for k,v in enumerate(order):
        a,b=0,99
        while a<b:
            if a==k:a+=1;continue
            if b==k:b-=1;continue
            value=x[order[a]]+x[order[b]]
            if value==2*x[v]:
                assert v not in midpoints;midpoints.add(v);actual.add(frozenset((order[a],v,order[b])));a+=1;b-=1
            elif value<2*x[v]:a+=1
            else:b-=1
    assert actual==set(map(frozenset,edges)) and len(midpoints)==60
def emit():
    source=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-core8-exits/certificates.jsonl').read_bytes().splitlines()]
    records=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()]
    assert len(source)==338 and len(records)==337
    setup=source[0];counts=Counter();dh=Counter();bad=Counter();half=Counter();patterns=set()
    represented=pools=realized=integral=0
    domain=[t for t in product(range(8),repeat=3) if len(set(t))==3]
    assert len(domain)==336
    for i,(src,r) in enumerate(zip(source[1:-1],records[:-1])):
        assert r['kind']=='case' and r['index']==i and r['injection']==list(domain[i])==src['injection']
        edges=setup['base_edges']+src['core_edges'];assert len(edges)==60 and len(set(map(frozenset,edges)))==60
        assert all(len(set(e))==3 for e in edges) and all(len(set(a)&set(b))<=1 for a,b in combinations(edges,2))
        degree=Counter(v for e in edges for v in e);assert set(degree)==set(range(100)) and max(degree.values())==3
        T=set(r['T']);assert r['T']==src['max_degree3_set'] and len(T)==9 and all(degree[v]==3 for v in T)
        assert all(len(set(e)&T)<=1 for e in edges)
        d3=sorted(v for v in degree if degree[v]==3);conflict=[sorted(set(e)&set(d3)) for e in edges]
        upper=0
        for part in split(d3,[e for e in conflict if e]):
            adj=tuple(mask(j for j,w in enumerate(part) if w!=v and any(v in e and w in e for e in conflict)) for v in part)
            upper+=independence(adj)
        assert upper==9
        assert all(any(v in e and set(e)&T for e in edges) for v in set(d3)-T)
        patterns.add(tuple(sorted(T)))
        # A fresh lower bound for tau(H), independent of changing T.
        oldT=set(range(21,29));oldR=[e for e in edges if not set(e)&oldT]
        tree=[e for e in oldR if set(e)<=set(range(21))];core=src['core_edges'];singles=setup['singleton_edges']
        assert set(map(frozenset,oldR))==set(map(frozenset,tree+core+singles))
        blocks=[{3*b,3*b+1,3*b+2} for b in range(7)]
        assert all(frozenset(b) in set(map(frozenset,tree)) for b in blocks)
        assert len(setup['tree_cover'])==7 and all(set(e)&set(setup['tree_cover']) for e in tree)
        pieces=[set(range(21)),set(src['core_map'])]+list(map(set,singles))
        assert len(singles)==21 and all(a.isdisjoint(b) for a,b in combinations(pieces,2))
        assert len(core)==5 and max(Counter(v for e in core for v in e).values())==2
        C=set(src['cover_H']);assert len(C)==31 and all(set(e)&C for e in edges)
        D=sorted(T-C);assert r['D']==D
        routes={str(v):[[j,min(set(e)&C)] for j,e in enumerate(edges) if v in e] for v in D}
        assert routes==r['routes'] and all(len(routes[str(v)])==3 for v in D)
        for v in D:
            for j,w in routes[str(v)]:assert w!=v and w in edges[j] and w in C and w not in T
        residual=[e for e in edges if not set(e)&T];vertices=set(range(100))-T
        assert len(vertices)==91 and len(residual)==33 and sum(bool(set(e)&T) for e in edges)==27
        assert max(Counter(v for e in residual for v in e).values())<=2
        components=split(vertices,residual);assert [c['vertices'] for c in r['components']]==components
        tabs=[];tauR=gamma=loss=nonpos=iso=isolates=0
        for vs,c in zip(components,r['components']):
            es=[e for e in residual if set(e)<=set(vs)];assert c['edges']==es
            n,m=len(vs),len(es);assert n<=9;positions={v:j for j,v in enumerate(vs)}
            em=[mask(positions[v] for v in e) for e in es];bound=1<<n;best=[n+1]*bound;legal=[]
            # Complete power set, with no pruning and no helper solver.
            for s in range(bound):
                if all(s&e for e in em):best[s]=s.bit_count();legal.append(s)
            represented+=bound
            # Superset min transform answers every forced request exactly.
            for b in range(n):
                for s in range(bound):
                    if not s&(1<<b):best[s]=min(best[s],best[s|(1<<b)])
            tau=best[0];W=88*n+53*m-300*tau;L=600*tau-123*n-159*m
            assert (c['tau'],c['W'],c['L'])==(tau,W,L)
            for key in ('minimum_cover','full_forced_cover'):
                cover=c[key];assert len(cover)==len(set(cover)) and set(cover)<=set(vs)
                assert all(set(e)&set(cover) for e in es)
            assert len(c['minimum_cover'])==tau
            local=[mask(positions[w] for j,w in routes[str(v)] if w in positions) for v in D]
            requested=0
            for s in local:requested|=s
            assert c['full_requests']==[v for j,v in enumerate(vs) if requested>>j&1]
            assert set(c['full_requests'])<=set(c['full_forced_cover']) and len(c['full_forced_cover'])==best[requested]
            assert c['full_extra']==best[requested]-tau
            tab=[]
            for s in range(1<<len(D)):
                union=0
                for b,a in enumerate(local):
                    if s&(1<<b):union|=a
                tab.append(best[union]-tau)
            tabs.append(tab)
            counts[n,m,tau,L]+=1;tauR+=tau;gamma+=2*W;loss+=L
            if L<=0:nonpos+=tab[-1]
            if not es:iso+=tab[-1];isolates+=1
        assert (tauR,gamma,loss)==(26,3914,-840)
        signatures=Counter((len(c['vertices']),len(c['edges'])) for c in r['components'])
        assert signatures in (Counter({(1,0):3,(3,1):16,(5,2):5,(6,3):1,(9,4):1}),Counter({(1,0):2,(3,1):16,(5,2):5,(7,3):1,(9,4):1}))
        costs=[sum(tab[s] for tab in tabs) for s in range(1<<len(D))]
        assert costs==r['pool_costs'] and max(s.bit_count()-e for s,e in enumerate(costs))==4
        assert len(D)-costs[-1]==4 and all(e>=0 for e in costs)
        assert gamma-106*9+600*(len(D)-costs[-1])==5360
        for k,v in {'tau_R':26,'tau_H':31,'t':9,'k':4,'W':2680,'sum_gamma':3914,'sum_L':-840,'deterministic_ledger':5360,'long_term':0}.items():assert r[k]==v,k
        assert r['wrong_omit_nonpositive']==5360+600*nonpos and r['wrong_omit_isolate_cost']==5360+600*iso
        assert r['wrong_drop_isolate_gamma']==5360-176*isolates and r['wrong_old_t']==5466 and r['wrong_old_k']==7760
        assert nonpos>=iso>=1
        assert len(r['probabilities'])==10
        assert [(q['preload_first'],q['p']) for q in r['probabilities']]==[(b,p) for b in (False,True) for p in ('0','1/8','1/3','1/2','1')]
        for q in r['probabilities']:
            preload=q['preload_first'];p=F(q['p']);d=len(D);total=F(0);initial=costs[1] if preload else 0
            # Separate bit-vector sampling, not the producer's subset weights.
            for vector in product((0,1),repeat=d-int(preload)):
                selected=(1 if preload else 0)|sum(v<<(b+int(preload)) for b,v in enumerate(vector))
                probability=F(1)
                for v in vector:probability*=p if v else 1-p
                total+=probability*costs[selected]
            ledger=3914-954+600*(int(preload)+(d-int(preload))*p-total)
            assert (q['initial'],q['mean'],q['incremental'],q['ledger'])==(initial,str(total),str(total-initial),str(ledger))
            if not preload and p==F(1,2):half[str(ledger)]+=1
        if src['chosen_chart'] is None:assert r['arithmetic'] is None
        else:
            cell=next(c for c in src['arithmetic_cells'] if c['orientation']==src['chosen_chart']);q=r['arithmetic'];assert q['orientation']==cell['orientation']
            scale=q['scale'];assert scale==cell['scale'] and q['fixed_source_integer']==(scale==1)
            x=[F(v)*scale for v in setup['old_values']+cell['new_values']];full_geometry(x,edges)
            realized+=1;integral+=scale==1
        dh[len(D),costs[-1]]+=1;bad[nonpos,iso]+=1;pools+=len(costs)
    summary=records[-1];assert summary['kind']=='summary'
    assert counts=={(1,0,0,-123):768,(3,1,1,72):5376,(5,2,1,-333):1680,(6,3,2,-15):96,(7,3,2,-138):240,(9,4,3,57):336}
    assert (represented,pools,realized,integral,len(patterns))==(307200,49408,294,66,2)
    assert dh=={(6,2):96,(7,3):198,(8,4):14,(9,5):28}
    for k,v in {'cases':336,'component_count':8496,'represented_cover_subsets':307200,'pools':49408,'probability_controls':3360,'maximum_patterns':2,
        'tauR':26,'k':4,'t':9,'W':2680,'ledger':5360,'sum_gamma':3914,'sum_L':-840,'realized':294,'fixed_source_integral':66,'graph_only':42}.items():assert summary[k]==v,k
    for key,values in (('component_types',counts),('D_cost_histogram',dh),('nonpositive_isolate_cost_histogram',bad)):
        assert summary[key]=={str(k):v for k,v in values.items()}
    assert summary['half_ledger_histogram']==half
    say(kind='summary',cases=336,residual_components=8496,complete_component_cover_subsets=represented,pools=pools,probability_controls=3360,
        t=9,tauR=26,k=4,ledger=5360,sum_gamma=3914,sum_L=-840,isolates=768,realized=realized,integral_fixed_source=integral,
        graph_only=42,D_cost_histogram={str(k):v for k,v in dh.items()},half_ledger_histogram=dict(half),
        scope='independent finite audit,one supplied maximum set per case; no all-maxima or universal recovery result')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_maximum_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
