#!/usr/bin/env python3
"""Literal branch profiles, direct exact covers and full matrix controls."""
from pathlib import Path
from functools import cache
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/construct_rs0003_selection_matrices.py'
Z=(12,15,18);BRIDGES=((1,9,12),(2,15,18))
W=tuple(list(range(12,21))+list(range(25,29))+list(range(41,53))+list(range(71,95)))
ROWS=((14,17,20,25),(14,16,19,26),(13,17,19,27),(13,16,20,28),(25,26,27,28))
def mask(vs):return sum(1<<v for v in set(vs))
def say(**r):print(json.dumps(r,sort_keys=True))
@cache
def cover(es):
    if not es:return 0
    assert all(es)
    return min(((1<<v)|cover(tuple(e for e in es if not e&(1<<v))) for v in range(100) if es[0]&(1<<v)),key=lambda s:(s.bit_count(),s))
def minimum(es):
    remaining=list(es);answer=0
    while remaining:
        component=[remaining.pop(0)];vertices=component[0];changed=True
        while changed:
            changed=False
            for e in remaining.copy():
                if e&vertices:component.append(e);vertices|=e;remaining.remove(e);changed=True
        answer|=cover(tuple(sorted(component)))
    return answer
def profile(edges):
    out=[]
    for s in range(8):
        take=mask(v for i,v in enumerate(Z) if s>>i&1);ban=mask(Z)^take
        rem=tuple(sorted(mask(e)&~ban for e in edges if not mask(e)&take));assert all(rem)
        c=take|minimum(rem);assert not c&ban
        out.append(dict(size=c.bit_count(),cover=[v for v in range(100) if c>>v&1]))
    return out
def emit():
    src=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-core8-exits/certificates.jsonl').read_bytes().splitlines()]
    data=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-all-maximum/certificates.jsonl').read_bytes().splitlines()]
    old=data[1+data[0]['catalog_size']:-1];assert len(old)==336
    first=src[0]['base_edges']+src[1]['core_edges'];B=[e for e in first if set(e)<=set(W)]
    assert len(W)==49 and len(B)==27
    branches=[]
    for i,row in enumerate(ROWS):
        es=[e for e in B if not set(e)&set(row)];p=profile(es)
        assert len(es)==15 and [q['size'] for q in p]==[12+s.bit_count() if i<4 else 15 for s in range(8)]
        branches.append(dict(T=row,vertices=sorted(set(W)-set(row)),edges=es,profiles=p))
    say(kind='setup',W=W,Z=Z,bridges=BRIDGES,B_edges=B,branches=branches)
    joint=Counter();mixed=Counter();matrix_classes=Counter();cohorts=Counter();columns=0
    for case,previous in zip(src[1:-1],old):
        edges=src[0]['base_edges']+case['core_edges'];assert [e for e in edges if set(e)<=set(W)]==B
        A=[e for e in edges if not set(e)<=set(W)];assert len(A)==33 and set().union(*map(set,A))&set(W)==set(Z)
        assert [tuple(e) for e in A if set(e)&set(Z)]==list(BRIDGES)
        ri=next(i for i,c in enumerate(previous['local_components']) if len(c['vertices'])==10);ci=1-ri
        assert previous['local_components'][ri]['maxima']==list(map(list,ROWS))
        var=previous['local_components'][ci]['maxima'];q=len(var);side=[];matrices={k:[[None]*q for _ in range(5)] for k in ('tau','k','isolates','gamma','L','ledger')}
        for j,col in enumerate(var):
            assert not set(col)&set(W) and not set(col)&set(v for e in BRIDGES for v in e)
            ae=[e for e in A if not set(e)&set(col)];qe=[e for e in ae if tuple(e) not in BRIDGES]
            av=sorted(((set(range(100))-set(W))|set(Z))-set(col))
            assert len(av)==49 and len(ae)==18 and len(qe)==16
            a=minimum(tuple(sorted(map(mask,ae)))).bit_count();b=minimum(tuple(sorted(map(mask,qe)))).bit_count();p=profile(ae);d=a-b
            assert a==min(t['size'] for t in p) and b==min(t['size']-s.bit_count() for s,t in enumerate(p)) and d in (0,1,2)
            if j==0:assert d==2
            side.append(dict(T=col,vertices=av,A_edges=ae,Q_edges=qe,A_profiles=p,a=a,q=b,d=d))
            joint[a,b,d]+=1;columns+=1
        for choice in previous['choices']:
            T=set(choice['T']);i=next(i for i,row in enumerate(ROWS) if set(row)<=T);j=next(j for j,col in enumerate(var) if set(col)<=T)
            res=[e for e in edges if not set(e)&T];vs=set(range(100))-T
            tau=minimum(tuple(sorted(map(mask,res)))).bit_count();glue=min(side[j]['A_profiles'][s]['size']+branches[i]['profiles'][s]['size']-s.bit_count() for s in range(8))
            formula=12+side[j]['a'] if i<4 else 15+side[j]['q']
            assert tau==glue==formula==choice['values'][0]
            degrees=Counter(v for e in res for v in e);iso=len(vs-set(degrees));gamma=19514-600*tau;loss=600*tau-16440;k=tau-22
            assert iso==choice['values'][2] and gamma-954+600*k==5360
            for key,value in (('tau',tau),('k',k),('isolates',iso),('gamma',gamma),('L',loss),('ledger',5360)):matrices[key][i][j]=value
        deltas={}
        for key,m in matrices.items():deltas[key]=[[m[i][j]-m[i][0]-m[0][j]+m[0][0] for j in range(q)] for i in range(5)]
        values=set(v for row in deltas['tau'] for v in row);matrix_classes[str(sorted(values))]+=1
        cohorts[case['chosen_chart'] is not None,values!={0}]+=1
        for i in range(5):
            for j in range(q):
                d=deltas['tau'][i][j];assert d==(0 if i<4 else 2-side[j]['d']);mixed[d]+=1
                assert deltas['k'][i][j]==d and deltas['gamma'][i][j]==-600*d and deltas['L'][i][j]==600*d
                assert deltas['isolates'][i][j]==deltas['ledger'][i][j]==0
        say(kind='case',index=case['index'],injection=case['injection'],realized=case['chosen_chart'] is not None,variable_columns=side,matrices=matrices,mixed_differences=deltas)
    assert columns==2034 and joint=={(13,11,2):384,(13,12,1):432,(13,13,0):96,(14,12,2):1026,(14,13,1):96}
    assert mixed=={0:9546,1:528,2:96} and matrix_classes=={'[0]':114,'[0, 1]':126,'[0, 1, 2]':96}
    assert cohorts=={(True,False):72,(True,True):222,(False,False):42}
    say(kind='summary',graphs=336,entries=10170,variable_columns=columns,boundary_patterns=8,branch_profiles=40,exterior_profiles=columns*8,
        joint_a_q_d={str(k):v for k,v in joint.items()},mixed_difference_cells=dict(mixed),matrix_classes=dict(matrix_classes),cohorts={str(k):v for k,v in cohorts.items()},
        full_ledger=5360,nonadditive_graphs=222,additive_graphs=114,scope='conditional boundary identity and complete finite matrix audit; no unrestricted recovery/density')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_selection_io.py'))['run'](SELF,emit,{},'certificates')
