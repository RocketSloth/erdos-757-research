#!/usr/bin/env python3
"""Independent maximum upper bound,cover power sets and full chart geometry."""
from pathlib import Path
from collections import Counter
from functools import cache
from itertools import combinations,product
from fractions import Fraction as F
import json,runpy
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/verify_rs0003_coupled_edge.py'
CERT='audits/phase28-rs0003-coupled-edge/certificates.jsonl'
CERT_PIN='4b4c227649125bc3e8b64f7d7ad10bc4c18c83606d2dc09d73c99342dc2176bc'
TREE={2,4,6,9,13,16,19}
def mask(vs):return sum(1<<v for v in set(vs))
def say(**r):print(json.dumps(r,sort_keys=True))
def components(vertices,edges):
    adjacent={v:set() for v in vertices}
    for e in edges:
        for v in e:adjacent[v].update(e)
    rem=set(vertices);out=[]
    while rem:
        stack=[min(rem)];vs=set()
        while stack:
            v=stack.pop()
            if v in vs:continue
            vs.add(v);stack.extend(adjacent[v]-vs)
        rem-=vs;out.append(sorted(vs))
    return out
@cache
def independent(adj):
    valid=bytearray(1<<len(adj));valid[0]=1;maximum=0
    for s in range(1,len(valid)):
        b=s&-s;i=b.bit_length()-1;rest=s^b;valid[s]=bool(valid[rest] and not adj[i]&rest)
        if valid[s]:maximum=max(maximum,s.bit_count())
    return maximum
def geometry(x,edges):
    assert len(x)==len(set(x))==101
    sums=sorted(x[i]+x[j] for i,j in combinations(range(101),2));assert len(sums)==5050 and all(a!=b for a,b in zip(sums,sums[1:]))
    order=sorted(range(101),key=lambda i:x[i]);actual=set();middles=set()
    for k,v in enumerate(order):
        a,b=0,100
        while a<b:
            if a==k:a+=1;continue
            if b==k:b-=1;continue
            total=x[order[a]]+x[order[b]]
            if total==2*x[v]:
                assert v not in middles;middles.add(v);actual.add(frozenset((order[a],v,order[b])));a+=1;b-=1
            elif total<2*x[v]:a+=1
            else:b-=1
    assert actual==set(map(frozenset,edges)) and len(middles)==61
def emit():
    src=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-core8-exits/certificates.jsonl').read_bytes().splitlines()]
    rows=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];assert len(src)==338 and len(rows)==337
    ctypes=Counter();dh=Counter();half=Counter();degrees_hist=Counter();cover_subsets=pools=F7=peel_steps=realized=valid_charts=bad_charts=positive=translated=0
    for index,(r,s) in enumerate(zip(rows[:-1],src[1:-1])):
        assert r['kind']=='case' and r['index']==index and r['injection']==s['injection']
        old=src[0]['base_edges']+s['core_edges'];edges=old+[[2,9,100]];degree=Counter(v for e in edges for v in e)
        assert len(edges)==len(set(map(frozenset,edges)))==61 and set(degree)==set(range(101)) and max(degree.values())==3
        assert len(components(range(101),edges))==1 and all(len(set(a)&set(b))<=1 for a,b in combinations(edges,2))
        old_degree=Counter(v for e in old for v in e);assert old_degree[2]==old_degree[9]==2
        oldd3=sorted(v for v,d in old_degree.items() if d==3);newd3=sorted(v for v,d in degree.items() if d==3)
        assert r['degree3']==newd3 and set(newd3)==set(oldd3)|{2,9};degrees_hist[len(newd3)]+=1
        upper=0;conflict=[sorted(set(e)&set(oldd3)) for e in old]
        for vs in components(oldd3,[e for e in conflict if e]):
            adj=tuple(mask(j for j,w in enumerate(vs) if w!=v and any(v in e and w in e for e in old)) for v in vs)
            upper+=independent(adj)
        assert upper==9
        assert {v for v in newd3 if v!=2 and any(2 in e and v in e for e in edges)}=={9}
        # Old induced conflict graph unchanged;new2/9 adjacent. Thus <=10,
        # and every independent ten-set must contain exactly one new port.
        T=set(r['T']);assert r['T']==sorted(set(s['max_degree3_set'])|{2}) and len(T)==10 and T<=set(newd3)
        assert all(len(set(e)&T)<=1 for e in edges) and r['maximum']==10 and r['all_maxima_hit_added_edge']
        em=set(map(frozenset,edges))
        for v in newd3:
            pairs=[set(e)-{v} for e in edges if v in e];assert len(pairs)==3 and len(set().union(*pairs))==6
            for a in product(*pairs):assert not(frozenset(a) in em and frozenset(set().union(*pairs)-set(a)) in em)
            F7+=1
        remaining=set(range(61));assert len(r['peeling'])==61 and r['peeling'][0]==[60,100]
        for j,v in r['peeling']:
            assert j in remaining and v in edges[j] and sum(v in edges[k] for k in remaining)==1;remaining.remove(j);peel_steps+=1
        assert not remaining
        C=set(r['C']);assert r['C']==sorted((set(s['cover_H'])-set(range(21)))|TREE) and len(C)==31 and {2,4,9}<=C
        assert all(set(e)&C for e in edges)
        # A fresh31 lower bound from an intact old subgraph,not full101 brute force.
        oldR=[e for e in old if not set(e)&set(range(21,29))];tree=[e for e in oldR if set(e)<=set(range(21))]
        singles=src[0]['singleton_edges'];core=s['core_edges']
        assert set(map(frozenset,oldR))==set(map(frozenset,tree+singles+core))
        assert all(frozenset((3*b,3*b+1,3*b+2)) in set(map(frozenset,tree)) for b in range(7))
        pieces=[set(range(21)),set(s['core_map'])]+list(map(set,singles));assert len(singles)==21 and all(a.isdisjoint(b) for a,b in combinations(pieces,2))
        assert len(core)==5 and max(Counter(v for e in core for v in e).values())==2
        residual=[e for e in edges if not set(e)&T];vertices=set(range(101))-T
        assert len(vertices)==91 and len(residual)==31 and max(Counter(v for e in residual for v in e).values())<=2
        D=sorted(T-C);assert r['D']==D
        routes=[[min(set(e)&C) for e in edges if v in e] for v in D];assert r['routes']==routes and all(len(q)==3 for q in routes)
        asks=set(v for q in routes for v in q);assert 100 not in asks
        parts=components(vertices,residual);assert [c['vertices'] for c in r['components']]==parts
        tables=[];tauR=gamma=loss=0;signatures=Counter()
        for vs,c in zip(parts,r['components']):
            es=[e for e in residual if set(e)<=set(vs)];assert c['edges']==es and len(vs)<=7
            pos={v:j for j,v in enumerate(vs)};es_masks=[mask(pos[v] for v in e) for e in es];size=1<<len(vs);best=[len(vs)+1]*size
            for state in range(size):
                if all(state&e for e in es_masks):best[state]=state.bit_count()
            cover_subsets+=size
            for b in range(len(vs)):
                for state in range(size):
                    if not state&(1<<b):best[state]=min(best[state],best[state|(1<<b)])
            tau=best[0];n,m=len(vs),len(es);W=88*n+53*m-300*tau;L=600*tau-123*n-159*m
            assert (c['tau'],c['W'],c['L'])==(tau,W,L)
            for key in ('cover','full_forced_cover'):
                chosen=c[key];assert len(chosen)==len(set(chosen)) and set(chosen)<=set(vs) and all(set(e)&set(chosen) for e in es)
            assert len(c['cover'])==tau
            local=[mask(pos[v] for v in q if v in pos) for q in routes];full=0
            for a in local:full|=a
            assert len(c['full_forced_cover'])==best[full] and asks&set(vs)<=set(c['full_forced_cover'])
            table=[]
            for state in range(1<<len(D)):
                take=0
                for b,a in enumerate(local):
                    if state>>b&1:take|=a
                table.append(best[take]-tau)
            tables.append(table);ctypes[n,m,tau,L]+=1;signatures[n,m]+=1;tauR+=tau;gamma+=2*W;loss+=L
        assert signatures in (Counter({(1,0):6,(3,1):18,(5,2):5,(6,3):1}),Counter({(1,0):5,(3,1):18,(5,2):5,(7,3):1}))
        assert next(c for c in r['components'] if 100 in c['vertices'])['vertices']==[100]
        assert (tauR,gamma,loss)==(25,4302,-1122)
        costs=[sum(t[state] for t in tables) for state in range(1<<len(D))]
        assert r['pool_costs']==costs and max(state.bit_count()-e for state,e in enumerate(costs))==len(D)-costs[-1]==4
        pools+=len(costs);dh[len(D),costs[-1]]+=1
        assert len(r['probabilities'])==5 and [q['p'] for q in r['probabilities']]==['0','1/8','1/3','1/2','1']
        for q in r['probabilities']:
            p=F(q['p']);mean=F(0)
            for bits in product((0,1),repeat=len(D)):
                state=sum(v<<b for b,v in enumerate(bits));weight=F(1)
                for v in bits:weight*=p if v else 1-p
                mean+=weight*costs[state]
            ledger=4302-1060+600*(len(D)*p-mean);assert (q['mean'],q['ledger'])==(str(mean),str(ledger))
            if p==F(1,2):half[str(ledger)]+=1
        for k,v in {'tau_H':31,'tau_R':25,'k':4,'W':2821,'t':10,'ledger':5642,'wrong_old_t_ledger':5748,'wrong_drop_new_isolate_credit':5466}.items():assert r[k]==v,k
        assert r['source_chart']==s['chosen_chart']
        if s['chosen_chart'] is None:assert r['arithmetic']==[]
        else:
            cell=next(c for c in s['arithmetic_cells'] if c['orientation']==s['chosen_chart']);x=[F(v)*cell['scale'] for v in src[0]['old_values']+cell['new_values']]
            assert len(x)==100 and min(x)>0 and all(v.denominator==1 for v in x);x=list(map(int,x));realized+=1
            assert len(r['arithmetic'])==3 and x[1]+x[12]==2*x[9]
            for q,m,z in zip(r['arithmetic'],(100,2,9),(F(x[2]+x[9],2),F(2*x[2]-x[9]),F(2*x[9]-x[2]))):
                assert q['middle']==m and F(q['new_value'])==z and z.denominator==1
                y=x+[int(z)];assert len(set(y))==101
                if m==9:
                    assert q['status']=='pair_collision' and q['pairs']==[[1,12],[2,100]] and y[1]+y[12]==y[2]+y[100]
                    assert len({abs(y[a]-y[b]) for a,b in combinations((1,12,2,100),2)})<5;bad_charts+=1
                else:
                    assert q['status']=='valid_real';geometry(y,edges);shift=max(0,1-min(y));assert q['translation']==shift and min(v+shift for v in y)>0
                    assert q['fixed_source_positive']==(m==100)==(z>0)
                    valid_charts+=1;positive+=m==100;translated+=m==2
    assert ctypes=={(1,0,0,-123):1776,(3,1,1,72):6048,(5,2,1,-333):1680,(6,3,2,-15):96,(7,3,2,-138):240}
    assert (cover_subsets,pools,F7,peel_steps,realized,valid_charts,bad_charts,positive,translated)==(142560,143872,8274,20496,294,588,294,294,294)
    summary=rows[-1];assert summary['kind']=='summary'
    for key,value in {'graphs':336,'n':101,'m':61,'t':10,'tauH':31,'tauR':25,'k':4,'W':2821,'ledger':5642,'residual_components':9840,
        'component_cover_subsets':142560,'pools':143872,'probability_controls':1680,'F7_stars':8274,'peeling_steps':20496,'realized_graphs':294,'graph_only':42,
        'arithmetic_candidates':882,'valid_real_charts':588,'fixed_source_positive_integer_charts':294,'translated_positive_integer_charts':294,'pair_excluded_charts':294,'all_maxima_remove_added_edge':336}.items():assert summary[key]==value,key
    assert summary['component_types']=={str(k):v for k,v in ctypes.items()} and summary['D_extra_histogram']=={str(k):v for k,v in dh.items()} and summary['half_ledger_histogram']==half
    assert summary['degree3_histogram']=={str(k):v for k,v in degrees_hist.items()}
    say(kind='summary',graphs=336,maximum=10,all_maxima_remove_added_edge=336,tauH=31,tauR=25,k=4,W=2821,ledger=5642,
        component_cover_subsets=cover_subsets,pools=pools,probability_controls=1680,F7_stars=F7,peeling_steps=peel_steps,realized_graphs=294,graph_only=42,
        valid_real_charts=588,fixed_source_positive_integer_charts=294,translated_integer_charts=294,pair_exclusions=294,
        half_ledger_histogram=dict(half),scope='one canonical residual per graph,all-maxima edge-removal proof; no unrestricted recovery/density')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_coupled_edge_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
