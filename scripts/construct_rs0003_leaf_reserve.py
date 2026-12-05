#!/usr/bin/env python3
"""Complete saturated four-leaf multiplicity census and exact IE certificates."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
from pathlib import Path
import json
import runpy

ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/construct_rs0003_leaf_reserve.py'
def emit_row(**r):print(json.dumps(r,sort_keys=True))
def coverage(groups,m,p):
    return sum((-1)**s.bit_count()*(1-p)**sum(bool(g&s) for g in groups) for s in range(1<<m))

def emit():
    groups=sorted((g for g in range(1,15) if g.bit_count()>=2),key=lambda g:(-g.bit_count(),g))
    multiplicities=[0]*15;count=0;best=-1;maximizers=[];histogram=Counter();represented=0
    for_order=groups.copy()
    def visit(i,remaining):
        nonlocal count,best,represented
        if i<len(groups):
            group=groups[i];limit=min(remaining[v] for v in range(4) if group>>v&1)
            for n in range(limit+1):
                multiplicities[group]=n
                visit(i+1,tuple(d-(n if group>>v&1 else 0) for v,d in enumerate(remaining)))
            multiplicities[group]=0;return
        for v,n in enumerate(remaining):multiplicities[1<<v]=n
        ns=multiplicities[1:];N=sum(ns);histogram[N]+=1;represented+=1<<N
        unions=[sum(n for g,n in enumerate(multiplicities) if g&s) for s in range(16)]
        score=sum((-1)**s.bit_count()*(1<<(16-u)) for s,u in enumerate(unions))
        assert score<=57600
        polynomial=[sum((-1)**(s.bit_count()+k)*comb(u,k) for s,u in enumerate(unions) if u>=k) for k in range(N+1)]
        controls=[str(sum(F(c)*p**k for k,c in enumerate(polynomial))) for p in (F(0),F(1,8),F(1,3),F(1,2))]
        assert F(controls[-1])==F(score,65536)
        emit_row(kind='profile',index=count,multiplicities=ns,sponsors=N,absence_union_sizes=unions,
             scaled_probability=score,probability=str(F(score,65536)),uniform_polynomial=polynomial,uniform_controls=controls)
        if score>best:best=score;maximizers.clear()
        if score==best:maximizers.append(ns.copy())
        count+=1
    visit(0,(4,4,4,4))
    assert (count,best,len(maximizers),represented)==(3217,57600,7,4522560)
    emit_row(kind='census_summary',profiles=count,maximum_scaled_probability=best,denominator=65536,
        maximum='225/256',maximizers=maximizers,sponsor_histogram=dict(histogram),
        represented_Bernoulli_subsets=represented,non_singleton_recursion_order=for_order)
    for m in range(7):
        gs=[] if m==0 else [((1<<m)-1)]*4 if m<=3 else [7]*4+[((1<<m)-1)^7]*4
        expected=F(1) if m==0 else F(15,16) if m<=3 else F(225,256)
        q=coverage(gs,m,F(1,2));assert q==expected
        emit_row(kind='sharp_witness',m=m,groups=gs,leaf_loads=[sum(bool(g>>v&1) for g in gs) for v in range(m)],
            half_probability=str(q),credit=str(556-600*q))
    degree4=coverage([15]*4,4,F(1,2))
    load5=coverage([1]*5+[14]*5,4,F(1,2))
    abovehalf=coverage([1]*4+[14]*4,4,F(3,4))
    correlated=[tuple(a)+tuple(b) for a in combinations(range(4),2) for b in combinations(range(4,8),2)]
    assert (degree4,load5,abovehalf)==(F(15,16),F(961,1024),F(65025,65536))
    assert all(q>F(225,256) for q in (degree4,load5,abovehalf))
    assert len(correlated)==36 and all(sum(i in c for c in correlated)==18 for i in range(8))
    old=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-hybrid/certificates.jsonl').read_bytes().splitlines()]
    host=next(r for r in old if r['kind']=='actual_host')
    assert host['preloaded_gap']=='1' and (host['n'],host['W'])==(246,4873)
    emit_row(kind='controls',forbidden_membership4=str(degree4),forbidden_load5=str(load5),
        outside_half_box=str(abovehalf),correlated_outcomes=36,correlated_marginals=['1/2']*8,correlated_all_hit='1',
        inherited_actual_m0_gap=host['preloaded_gap'],inherited_true_ledger=host['all_deterministic_true_ledger'],
        inherited_wrong_ledger=host['incorrect_initial_gap_dropped_ledger'])
    emit_row(kind='summary',profiles=3217,maximizers=7,sharp_abstract_caps=['1','15/16','15/16','15/16','225/256','225/256','225/256'],
        credits=['-44','-13/2','-13/2','-13/2','917/32','917/32','917/32'],
        scope='sharp leaf-hit relaxation; safe actual gap bound, no actual-host attainment or global pool/density theorem')

if __name__=='__main__':
    runpy.run_path(str(ROOT/'scripts/rs0003_leaf_io.py'))['run'](SELF,emit,{},'certificates')
