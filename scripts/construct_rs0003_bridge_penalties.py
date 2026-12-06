#!/usr/bin/env python3
"""Direct forced covers for every bridge interface and graph-only control."""
from pathlib import Path
from functools import cache
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/construct_rs0003_bridge_penalties.py'
PORTS=(1,2,9);Z=(12,15,18);BRIDGES=((1,9,12),(2,15,18))
def mask(vs):return sum(1<<v for v in set(vs))
def say(**r):print(json.dumps(r,sort_keys=True))
def parts(vertices,edges):
    remaining=set(vertices);out=[]
    while remaining:
        vs={min(remaining)};old=set()
        while old!=vs:old=vs.copy();vs|=set().union(*(set(e) for e in edges if set(e)&vs))
        remaining-=vs;out.append(sorted(vs))
    return out
@cache
def branch(es):
    if not es:return 0
    return min(((1<<v)|branch(tuple(e for e in es if not e&(1<<v))) for v in range(100) if es[0]&(1<<v)),key=lambda s:(s.bit_count(),s))
def minimum(edges):
    answer=0;vertices=set(v for e in edges for v in e)
    for vs in parts(vertices,edges):answer|=branch(tuple(sorted(mask(e) for e in edges if set(e)<=set(vs))))
    return answer
def forced_table(edges):
    base=minimum(edges).bit_count();out=[]
    for s in range(8):
        take=mask(v for i,v in enumerate(PORTS) if s>>i&1)
        c=take|minimum([e for e in edges if not mask(e)&take])
        out.append(dict(extra=c.bit_count()-base,cover=[v for v in range(100) if c>>v&1]))
    return base,out
def component_record(vertices,edges,point):
    vs=next(v for v in parts(vertices,edges) if point in v);es=[e for e in edges if set(e)<=set(vs)];tau=minimum(es).bit_count()
    roots=[e for e in es if point in e];assert len(roots)<=1
    if not roots:return dict(vertices=vs,edges=es,tau=tau,root=None,nu=0,nu_without_root=0,extra=1)
    root=roots[0];other=[e for e in es if e!=root];nu=len(es)-tau;without=len(other)-minimum(other).bit_count()
    return dict(vertices=vs,edges=es,tau=tau,root=root,nu=nu,nu_without_root=without,extra=nu-without)
def emit():
    src=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-selection-matrices/certificates.jsonl').read_bytes().splitlines()]
    types=Counter();realtypes=Counter();hist=Counter();component_hist=Counter();count=0;representatives={};wrong_pair=wrong_singletons=0
    for r in src[1:-1]:
        for j,c in enumerate(r['variable_columns']):
            edges=c['Q_edges'];vertices=c['vertices'];assert len(vertices)==49 and len(edges)==16 and set(PORTS+Z)<=set(vertices)
            assert all(not set(e)&set(Z) for e in edges)
            q,table=forced_table(edges);costs=[t['extra'] for t in table];assert q==c['q']
            P=component_record(vertices,edges,2);R=component_record(vertices,edges,9)
            assert set(P['vertices']).isdisjoint(R['vertices']) and 1 in P['vertices'] and P['root']==[0,1,2]
            assert [e for e in edges if 1 in e]==[P['root']]
            s,t=costs[2],costs[4];assert s==costs[1]==P['extra'] and t==R['extra']
            for bits in range(8):
                twins=(bits&3).bit_count();expected=(0 if twins==0 else s+twins-1)+(t if bits&4 else 0)
                assert costs[bits]==expected
                for b in range(3):
                    if not bits>>b&1:assert costs[bits|(1<<b)]-costs[bits] in (0,1)
            d=min(costs[3],costs[6]);candidate=min(2,1+costs[1],1+costs[4],1+costs[2],costs[3],costs[6])
            a=minimum(edges+list(map(list,BRIDGES))).bit_count()
            assert d==candidate==s+t==a-q==c['d'] and min(d,2-d)>=0
            chosen=6 if costs[6]<=costs[3] else 3;cover=table[chosen]['cover']
            assert all(set(e)&set(cover) for e in edges+list(map(list,BRIDGES))) and len(cover)==a
            key=tuple(costs);types[key]+=1;hist[d]+=1;component_hist[d,len(R['edges'])==0,len(P['vertices']),len(R['vertices'])]+=1
            if r['realized']:realtypes[key]+=1;representatives.setdefault(d,[r['index'],j])
            wrong_pair+=costs[3]!=d;wrong_singletons+=costs[1]+costs[2]!=d;count+=1
            say(kind='column',case=r['index'],column=j,realized=r['realized'],Q_vertices=vertices,Q_edges=edges,q=q,a=a,d=d,
                forced=table,component2=P,component9=R,bridge_cover=cover,chosen_pair_mask=chosen,
                wrong_fixed_pair=costs[3],wrong_twin_singleton_sum=costs[1]+costs[2])
    assert count==2034 and hist=={0:96,1:528,2:1410} and (wrong_pair,wrong_singletons)==(96,528)
    control_edges=[[0,1,2],[0,9,10]];q,table=forced_table(control_edges);costs=[v['extra'] for v in table]
    assert q==1 and costs[2]==costs[4]==costs[6]==1 and minimum(control_edges+list(map(list,BRIDGES))).bit_count()==2
    say(kind='connected_control',vertices=[0,1,2,9,10],edges=control_edges,forced=table,q=q,a=2,d=1,
        wrong_separated_sum=2,scope='linear degree2 graph-only countercontrol; no arithmetic or weighted-counterexample claim')
    say(kind='summary',columns=count,forced_minima=count*8,marginal_controls=count*12,penalty_histogram=dict(hist),
        cost_types={str(k):v for k,v in types.items()},realized_cost_types={str(k):v for k,v in realtypes.items()},
        representatives=representatives,wrong_fixed_pair_columns=wrong_pair,wrong_twin_sum_columns=wrong_singletons,
        port_component_histogram={str(k):v for k,v in component_hist.items()},realized_columns=sum(realtypes.values()),graph_only_columns=count-sum(realtypes.values()),
        scope='general conditional pair identity/private-twin factorization and finite full census; no unrestricted recovery/density')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_bridge_io.py'))['run'](SELF,emit,{},'certificates')
