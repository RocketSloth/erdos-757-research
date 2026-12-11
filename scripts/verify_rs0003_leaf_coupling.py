#!/usr/bin/env python3
"""Independent maximum/cover power sets,root costs and full geometry."""
from pathlib import Path
from collections import Counter
from functools import cache
from fractions import Fraction as F
from itertools import combinations,product
import json,runpy
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/verify_rs0003_leaf_coupling.py'
CERT='audits/phase28-rs0003-leaf-coupling/certificates.jsonl'
CERT_PIN='aa34f6218bc0d872f23b96a1ac1c3bce30454e84cdf5f95c9f686823c6f18d32'
TREE={0,4,7,9,13,15,19};COUPLED=((30,53,54),(31,55,56),(53,55,100))
def mask(vs):return sum(1<<v for v in set(vs))
def say(**r):print(json.dumps(r,sort_keys=True))
def components(vertices,edges):
    adjacent={v:set() for v in vertices}
    for e in edges:
        for v in e:adjacent[v].update(e)
    rem=set(vertices);out=[]
    while rem:
        todo=[min(rem)];vs=set()
        while todo:
            v=todo.pop()
            if v in vs:continue
            vs.add(v);todo.extend(adjacent[v]-vs)
        rem-=vs;out.append(sorted(vs))
    return out
@cache
def independent(adj):
    legal=bytearray(1<<len(adj));legal[0]=1;best=0
    for s in range(1,len(legal)):
        b=s&-s;v=b.bit_length()-1;rest=s^b;legal[s]=bool(legal[rest] and not adj[v]&rest)
        if legal[s]:best=max(best,s.bit_count())
    return best
def all_covers(vertices,edges):
    pos={v:j for j,v in enumerate(vertices)};em=[mask(pos[v] for v in e) for e in edges];size=1<<len(vertices);best=[len(vertices)+1]*size
    for s in range(size):
        if all(s&e for e in em):best[s]=s.bit_count()
    for b in range(len(vertices)):
        for s in range(size):
            if not s>>b&1:best[s]=min(best[s],best[s|(1<<b)])
    return pos,best
def geometry(x,edges):
    sums=sorted(x[a]+x[b] for a,b in combinations(range(101),2));assert len(sums)==5050 and all(a!=b for a,b in zip(sums,sums[1:]))
    order=sorted(range(101),key=lambda i:x[i]);actual=set();middles=set()
    for k,v in enumerate(order):
        a,b=0,100
        while a<b:
            if a==k:a+=1;continue
            if b==k:b-=1;continue
            value=x[order[a]]+x[order[b]]
            if value==2*x[v]:
                assert v not in middles;middles.add(v);actual.add(frozenset((order[a],v,order[b])));a+=1;b-=1
            elif value<2*x[v]:a+=1
            else:b-=1
    assert actual==set(map(frozenset,edges)) and len(middles)==61
def emit():
    source=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-core8-exits/certificates.jsonl').read_bytes().splitlines()]
    data=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];assert len(data)==338
    setup=data[0];cv=[30,31,53,54,55,56,100];assert setup['kind']=='setup' and setup['coupled_vertices']==cv and setup['coupled_edges']==list(map(list,COUPLED)) and setup['root_ports']==[30,31]
    pos,rootbest=all_covers(cv,list(COUPLED));assert rootbest[0]==2 and len(setup['root_forced'])==4
    for s,q in enumerate(setup['root_forced']):
        take={v for b,v in enumerate((30,31)) if s>>b&1};a=mask(pos[v] for v in take);C=set(q['cover'])
        assert q['extra']==rootbest[a]-2==int(s==3) and take<=C<=set(cv) and len(C)==len(q['cover'])==rootbest[a] and all(C&set(e) for e in COUPLED)
    types=Counter();dh=Counter();half=Counter();cover_subsets=pools=F7=peels=realized=valid=bad=0
    for i,(r,s) in enumerate(zip(data[1:-1],source[1:-1])):
        assert r['kind']=='case' and r['index']==i and r['injection']==s['injection']
        old=source[0]['base_edges']+s['core_edges'];assert r['original_edges']==old
        edges=old+[[53,55,100]];degree=Counter(v for e in edges for v in e);before=Counter(v for e in old for v in e)
        assert before[53]==before[55]==1 and degree[53]==degree[55]==2 and degree[100]==1
        assert len(edges)==len(set(map(frozenset,edges)))==61 and set(degree)==set(range(101)) and max(degree.values())==3
        assert len(components(range(101),edges))==1 and all(len(set(a)&set(b))<=1 for a,b in combinations(edges,2))
        d3=sorted(v for v,d in degree.items() if d==3);assert r['degree3']==d3==sorted(v for v,d in before.items() if d==3) and not set(d3)&{53,55,100}
        conflict=[sorted(set(e)&set(d3)) for e in edges];upper=0
        for vs in components(d3,[e for e in conflict if e]):
            adj=tuple(mask(j for j,w in enumerate(vs) if w!=v and any(v in e and w in e for e in edges)) for v in vs);upper+=independent(adj)
        T=set(r['T']);assert upper==9 and r['maximum']==9 and r['T']==s['max_degree3_set'] and len(T)==9 and T<=set(d3)
        assert all(len(set(e)&T)<=1 for e in edges) and r['all_maxima_retain_added_edge']
        em=set(map(frozenset,edges))
        for v in d3:
            pairs=[set(e)-{v} for e in edges if v in e];assert len(pairs)==3
            for chosen in product(*pairs):assert not(frozenset(chosen) in em and frozenset(set().union(*pairs)-set(chosen)) in em)
            F7+=1
        remaining=set(range(61));assert len(r['peeling'])==61 and r['peeling'][0]==[60,100]
        for j,v in r['peeling']:
            assert j in remaining and v in edges[j] and sum(v in edges[k] for k in remaining)==1;remaining.remove(j);peels+=1
        C=set(r['C']);assert r['C']==sorted((set(s['cover_H'])-set(range(21))-{30})|TREE|{53}) and len(C)==31 and all(set(e)&C for e in edges)
        oldR=[e for e in old if not set(e)&set(range(21,29))];tree=[e for e in oldR if set(e)<=set(range(21))];singles=source[0]['singleton_edges'];core=s['core_edges']
        assert set(map(frozenset,oldR))==set(map(frozenset,tree+singles+core)) and len(singles)==21
        assert all(frozenset((3*b,3*b+1,3*b+2)) in set(map(frozenset,tree)) for b in range(7))
        pieces=[set(range(21)),set(s['core_map'])]+list(map(set,singles));assert all(a.isdisjoint(b) for a,b in combinations(pieces,2))
        assert len(core)==5 and max(Counter(v for e in core for v in e).values())==2
        residual=[e for e in edges if not set(e)&T];vertices=set(range(101))-T
        assert len(residual)==34 and len(vertices)==92 and max(Counter(v for e in residual for v in e).values())<=2
        D=sorted(T-C);routes=[[min(set(e)&C) for e in edges if v in e] for v in D];assert r['D']==D and r['routes']==routes and all(len(q)==3 for q in routes)
        asks=set(v for q in routes for v in q);parts=components(vertices,residual);assert [c['vertices'] for c in r['components']]==parts
        tables=[];tauR=gamma=loss=0
        for vs,c in zip(parts,r['components']):
            es=[e for e in residual if set(e)<=set(vs)];assert c['edges']==es and len(vs)<=9
            pos,best=all_covers(vs,es);cover_subsets+=1<<len(vs);tau=best[0];n,m=len(vs),len(es);W=88*n+53*m-300*tau;L=600*tau-123*n-159*m
            assert (c['tau'],c['W'],c['L'])==(tau,W,L)
            for key in ('cover','full_forced_cover'):
                chosen=c[key];assert len(chosen)==len(set(chosen)) and set(chosen)<=set(vs) and all(set(e)&set(chosen) for e in es)
            assert len(c['cover'])==tau
            local=[mask(pos[v] for v in q if v in pos) for q in routes];all_take=0
            for a in local:all_take|=a
            assert len(c['full_forced_cover'])==best[all_take] and asks&set(vs)<=set(c['full_forced_cover'])
            table=[]
            for bits in range(1<<len(D)):
                take=0
                for b,a in enumerate(local):
                    if bits>>b&1:take|=a
                table.append(best[take]-tau)
            tables.append(table);types[n,m,tau,L]+=1;tauR+=tau;gamma+=2*W;loss+=L
        coupled=next(c for c in r['components'] if 100 in c['vertices']);assert coupled['vertices']==cv and set(map(frozenset,coupled['edges']))==set(map(frozenset,COUPLED)) and coupled['tau']==2
        assert (tauR,gamma,loss)==(26,4196,-1122)
        costs=[sum(t[bits] for t in tables) for bits in range(1<<len(D))];assert costs==r['pool_costs'] and max(bits.bit_count()-e for bits,e in enumerate(costs))==len(D)-costs[-1]==4
        pools+=len(costs);dh[len(D),costs[-1]]+=1
        assert [p['p'] for p in r['probabilities']]==['0','1/8','1/3','1/2','1']
        for q in r['probabilities']:
            p=F(q['p']);mean=F(0)
            for vector in product((0,1),repeat=len(D)):
                bits=sum(v<<b for b,v in enumerate(vector));weight=F(1)
                for v in vector:weight*=p if v else 1-p
                mean+=weight*costs[bits]
            ledger=4196-954+600*(len(D)*p-mean);assert (q['mean'],q['ledger'])==(str(mean),str(ledger))
            if p==F(1,2):half[str(ledger)]+=1
        for key,value in {'tau_H':31,'tau_R':26,'k':4,'W':2821,'t':9,'ledger':5642,'wrong_reused_t10_ledger':5536}.items():assert r[key]==value,key
        assert r['source_chart']==s['chosen_chart']
        if s['chosen_chart'] is None:assert r['arithmetic']==[]
        else:
            chart=next(c for c in s['arithmetic_cells'] if c['orientation']==s['chosen_chart']);xx=[F(v)*chart['scale'] for v in source[0]['old_values']+chart['new_values']]
            assert len(xx)==100 and all(v.denominator==1 for v in xx) and min(xx)>0;x=list(map(int,xx));realized+=1
            assert x[30]+x[54]==2*x[53] and x[31]+x[56]==2*x[55] and len(r['arithmetic'])==3
            for q,middle,z in zip(r['arithmetic'],(100,53,55),(F(x[53]+x[55],2),F(2*x[53]-x[55]),F(2*x[55]-x[53]))):
                assert q['middle']==middle and F(q['new_value'])==z and z.denominator==1;y=x+[int(z)];assert len(set(y))==101
                if middle==100:
                    assert q['status']=='positive_integer_fixed_source' and z>0;geometry(y,edges);valid+=1
                else:
                    pairs=[[30,54],[55,100]] if middle==53 else [[31,56],[53,100]]
                    assert q['status']=='pair_collision' and q['pairs']==pairs and q['new_positive']==(z>0)
                    assert sum(y[v] for v in pairs[0])==sum(y[v] for v in pairs[1]) and len({abs(y[a]-y[b]) for a,b in combinations(sum(pairs,[]),2)})<5;bad+=1
    assert types=={(1,0,0,-123):768,(3,1,1,72):4704,(5,2,1,-333):1680,(6,3,2,-15):96,(7,3,2,-138):576,(9,4,3,57):336}
    assert (cover_subsets,pools,F7,peels,realized,valid,bad)==(344832,80896,7602,20496,294,294,588)
    summary=data[-1];assert summary['kind']=='summary'
    for key,value in {'graphs':336,'n':101,'m':61,'t':9,'tauH':31,'tauR':26,'k':4,'W':2821,'ledger':5642,'residual_components':8160,'component_cover_subsets':344832,
        'pools':80896,'probability_controls':1680,'F7_stars':7602,'peeling_steps':20496,'all_maxima_retain_added_edge':336,'realized_graphs':294,'graph_only':42,
        'arithmetic_candidates':882,'positive_integer_fixed_source_charts':294,'pair_exclusions':588}.items():assert summary[key]==value,key
    assert summary['root_forced_profile']==[0,0,0,1] and summary['component_types']=={str(k):v for k,v in types.items()}
    assert summary['D_extra_histogram']=={str(k):v for k,v in dh.items()} and summary['half_ledger_histogram']==half
    say(kind='summary',graphs=336,maximum=9,all_maxima_retain_added_edge=336,tauH=31,canonical_tauR=26,k=4,W=2821,ledger=5642,
        root_forced_profile=[0,0,0,1],component_cover_subsets=cover_subsets,pools=pools,probability_controls=1680,F7_stars=F7,peeling_steps=peels,
        realized_graphs=294,graph_only=42,positive_integer_fixed_source_charts=294,pair_exclusions=588,half_ledger_histogram=dict(half),
        scope='all-maxima retention proof,one canonical residual per graph;no unrestricted recovery/density')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_leaf_coupling_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
