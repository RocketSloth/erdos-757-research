#!/usr/bin/env python3
"""Independent matching sensitivity, all forced minima and exhaustive control."""
from pathlib import Path
from collections import Counter
from functools import cache
from itertools import combinations
import json,runpy
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/verify_rs0003_bridge_penalties.py'
CERT='audits/phase28-rs0003-bridge-penalties/certificates.jsonl'
CERT_PIN='d522da3a76235c03b3d572f3106dd02099ad05c7e3c130b33195e2f26c607b31'
PORTS=(1,2,9);Z=(12,15,18);BRIDGES=((1,9,12),(2,15,18));STATS=Counter()
def mask(vs):return sum(1<<v for v in set(vs))
def say(**r):print(json.dumps(r,sort_keys=True))
def components(vertices,edges):
    adjacency={v:set() for v in vertices}
    for e in edges:
        for v in e:adjacency[v].update(e)
    remaining=set(vertices);out=[]
    while remaining:
        todo=[min(remaining)];vs=set()
        while todo:
            v=todo.pop()
            if v in vs:continue
            vs.add(v);todo.extend(adjacency[v]-vs)
        remaining-=vs;out.append(vs)
    return out
@cache
def matching(es):
    m=len(es);assert m<=13
    assert all(es) and max(Counter(v for e in es for v in range(100) if e>>v&1).values(),default=0)<=2
    adj=[mask(j for j,f in enumerate(es) if i!=j and e&f) for i,e in enumerate(es)];dp=[0]*(1<<m)
    for s in range(1,len(dp)):
        bit=s&-s;v=bit.bit_length()-1;rest=s^bit;best=dp[rest];nb=adj[v]&rest
        while nb:
            b=nb&-nb;nb^=b;best=max(best,1+dp[rest^b])
        dp[s]=best
    STATS['tables']+=1;STATS['states']+=len(dp);return tuple(dp)
def minimum(edges):
    vertices=set(v for e in edges for v in e);total=0
    for vs in components(vertices,edges):
        es=tuple(sorted(mask(e) for e in edges if set(e)<=vs));total+=len(es)-matching(es)[-1]
    return total
def verify_table(edges,vertices,q,records):
    assert len(records)==8;costs=[]
    for s,t in enumerate(records):
        take={v for i,v in enumerate(PORTS) if s>>i&1};C=set(t['cover'])
        exact=len(take)+minimum([e for e in edges if not set(e)&take])-q
        assert t['extra']==exact>=0 and len(C)==len(t['cover'])==q+exact and take<=C<=set(vertices)
        assert all(set(e)&C for e in edges);costs.append(exact)
    return costs
def verify_component(vertices,edges,point,r):
    vs=next(vs for vs in components(vertices,edges) if point in vs);es=[e for e in edges if set(e)<=vs]
    assert r['vertices']==sorted(vs) and r['edges']==es and r['tau']==minimum(es)
    roots=[e for e in es if point in e];assert len(roots)<=1
    if not roots:
        assert vs=={point} and not es and r['root'] is None and (r['nu'],r['nu_without_root'],r['extra'])==(0,0,1)
        return 1
    root=roots[0];em=tuple(sorted(map(mask,es)));dp=matching(em);position=em.index(mask(root));without=dp[((1<<len(em))-1)^(1<<position)]
    assert r['root']==root and (r['nu'],r['nu_without_root'],r['extra'])==(dp[-1],without,dp[-1]-without)
    assert r['extra'] in (0,1);return r['extra']
def emit():
    source=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-selection-matrices/certificates.jsonl').read_bytes().splitlines()]
    data=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];assert len(data)==2036
    types=Counter();realtypes=Counter();hist=Counter();ch=Counter();representatives={};index=wrong_pair=wrong_sum=0;witnesses={}
    for parent in source[1:-1]:
        for j,c in enumerate(parent['variable_columns']):
            r=data[index];index+=1;assert r['kind']=='column' and (r['case'],r['column'],r['realized'])==(parent['index'],j,parent['realized'])
            edges=c['Q_edges'];vertices=c['vertices'];assert (r['Q_edges'],r['Q_vertices'])==(edges,vertices) and len(vertices)==49 and len(edges)==16
            assert all(len(set(e))==len(e)==3 and not set(e)&set(Z) for e in edges) and set(PORTS+Z)<=set(vertices)
            assert max(Counter(v for e in edges for v in e).values())<=2
            q=minimum(edges);assert r['q']==q==c['q'];costs=verify_table(edges,vertices,q,r['forced'])
            s=verify_component(vertices,edges,2,r['component2']);t=verify_component(vertices,edges,9,r['component9'])
            assert set(r['component2']['vertices']).isdisjoint(r['component9']['vertices'])
            assert [e for e in edges if 1 in e]==[e for e in edges if 2 in e]==[[0,1,2]]
            for bits in range(8):
                n=(bits&3).bit_count();assert costs[bits]==(0 if n==0 else s+n-1)+(t if bits&4 else 0)
                for b in range(3):
                    if not bits&(1<<b):assert costs[bits|(1<<b)]-costs[bits] in (0,1)
            a=minimum(edges+list(map(list,BRIDGES)));d=a-q
            assert r['a']==a==c['a'] and r['d']==d==c['d']==s+t==min(costs[3],costs[6])
            assert d==min(2,1+costs[1],1+costs[4],1+costs[2],costs[3],costs[6])
            chosen=6 if costs[6]<=costs[3] else 3;assert r['chosen_pair_mask']==chosen and r['bridge_cover']==r['forced'][chosen]['cover']
            C=set(r['bridge_cover']);assert len(C)==a and all(C&set(e) for e in edges+list(map(list,BRIDGES)))
            assert r['wrong_fixed_pair']==costs[3] and r['wrong_twin_singleton_sum']==costs[1]+costs[2]
            wrong_pair+=costs[3]!=d;wrong_sum+=costs[1]+costs[2]!=d
            key=tuple(costs);types[key]+=1;hist[d]+=1;ch[d,len(r['component9']['edges'])==0,len(r['component2']['vertices']),len(r['component9']['vertices'])]+=1
            if parent['realized']:realtypes[key]+=1;representatives.setdefault(d,[parent['index'],j])
            if parent['index']==1 and j in (0,3,5):witnesses[j]=d;assert parent['realized']
    assert witnesses=={0:2,3:1,5:0}
    assert index==2034 and hist=={0:96,1:528,2:1410} and (wrong_pair,wrong_sum)==(96,528)
    assert types=={(0,0,0,1,0,0,0,1):96,(0,0,0,1,1,1,1,2):528,(0,1,1,2,1,2,2,3):1410}
    control=data[-2];assert control['kind']=='connected_control' and control['edges']==[[0,1,2],[0,9,10]] and control['vertices']==[0,1,2,9,10]
    vertices=control['vertices'];edges=control['edges'];A=edges+list(map(list,BRIDGES));av=sorted(set(vertices)|set(Z));assert len(av)==8
    assert all(len(set(a)&set(b))<=1 for a,b in combinations(A,2)) and max(Counter(v for e in A for v in e).values())==2
    assert len(components(av,A))==1
    legal=[]
    for bits in range(1<<len(vertices)):
        C={v for i,v in enumerate(vertices) if bits>>i&1}
        if all(C&set(e) for e in edges):legal.append(C)
    assert min(map(len,legal))==control['q']==1
    for s,r in enumerate(control['forced']):
        forced={v for i,v in enumerate(PORTS) if s>>i&1};best=min(len(C) for C in legal if forced<=C)
        assert r['extra']==best-1 and len(set(r['cover']))==best and forced<=set(r['cover']) and all(set(r['cover'])&set(e) for e in edges)
    minima=[]
    for bits in range(1<<len(av)):
        C={v for i,v in enumerate(av) if bits>>i&1}
        if all(C&set(e) for e in A):minima.append(len(C))
    assert min(minima)==control['a']==2 and control['d']==1 and control['wrong_separated_sum']==2
    assert control['forced'][2]['extra']==control['forced'][4]['extra']==control['forced'][6]['extra']==1
    summary=data[-1];assert summary['kind']=='summary'
    for key,value in {'columns':2034,'forced_minima':16272,'marginal_controls':24408,'wrong_fixed_pair_columns':96,'wrong_twin_sum_columns':528,'realized_columns':1914,'graph_only_columns':120}.items():assert summary[key]==value,key
    assert summary['penalty_histogram']=={str(k):v for k,v in hist.items()} and summary['representatives']=={str(k):v for k,v in representatives.items()}
    for key,value in (('cost_types',types),('realized_cost_types',realtypes),('port_component_histogram',ch)):assert summary[key]=={str(k):v for k,v in value.items()}
    say(kind='summary',columns=2034,forced_minima=16272,marginal_controls=24408,component_port_checks=4068,
        penalty_histogram=dict(hist),cost_types={str(k):v for k,v in types.items()},realized_columns=1914,graph_only_columns=120,
        wrong_fixed_pair_columns=96,wrong_twin_sum_columns=528,control_cover_subsets=288,dual_tables=STATS['tables'],dual_states=STATS['states'],
        scope='conditional bridge/private-twin/matching proof and full finite audit; graph-only connected control; no unrestricted recovery/density')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_bridge_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
