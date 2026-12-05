#!/usr/bin/env python3
"""Full labeled capacity-pattern atlas and closed uniform cost polynomials."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import combinations,product
import json
from math import comb
from pathlib import Path
import runpy
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/construct_rs0003_singleton_loss.py'
def polynomial(s,L,n2):
    result=[(-1)**k*comb(s,k) for k in range(7)]
    result[0]-=1
    result[1]+=L
    result[2]-=n2
    return result
def evaluate(poly,p):return sum(F(c)*p**k for k,c in enumerate(poly))
def emit():
    stats=Counter()
    classes=defaultdict(list)
    max_gap=F(-1)
    max_indices=[]
    for index,mult in enumerate(product(range(3),repeat=7)):
        loads=[sum(m for mask,m in enumerate(mult,1) if mask>>v&1) for v in range(3)]
        allowed=max(loads)<=2
        stats['candidate_vectors']+=1
        if not allowed:
            stats['capacity_rejected']+=1
            print(json.dumps({'kind':'capacity_rejected','index':index,'multiplicities':mult,'vertex_loads':loads},sort_keys=True))
            continue
        groups=tuple(mask for mask,m in enumerate(mult,1) for _ in range(m))
        s=len(groups)
        L=sum(loads)
        n2=loads.count(2)
        I=L-s
        J=sum(not(a&b) for a,b in combinations(groups,2))
        alpha=J+n2-comb(s,2)
        assert s<=6 and L<=6 and alpha>=0
        costs=[]
        for subset in range(1<<s):
            union=0
            for i,g in enumerate(groups):
                if subset>>i&1:union|=g
            costs.append([subset,union,max(0,union.bit_count()-1)])
        exact=polynomial(s,L,n2)
        quadratic=[0,I,J,0,0,0,0]
        gap=[a-b for a,b in zip(quadratic,exact,strict=True)]
        half_gap=evaluate(gap,F(1,2))
        if half_gap>max_gap:max_gap,max_indices=half_gap,[index]
        elif half_gap==max_gap:max_indices.append(index)
        stats['patterns']+=1
        stats['sponsor_subsets']+=len(costs)
        classes[s,L].append((index,n2))
        print(json.dumps({'kind':'pattern','index':index,'multiplicities':mult,'groups':groups,'vertex_loads':loads,
                          's':s,'L':L,'n2':n2,'I':I,'J':J,'alpha':alpha,'subset_costs':costs,
                          'exact_polynomial':exact,'quadratic_polynomial':quadratic,'gap_polynomial':gap,
                          'half_exact':str(evaluate(exact,F(1,2))),'half_quadratic':str(evaluate(quadratic,F(1,2)))},sort_keys=True))
    for (s,L),rows in sorted(classes.items()):
        minimal=min(n2 for _,n2 in rows)
        assert minimal==max(0,L-3)
        witnesses=[index for index,n2 in rows if n2==minimal]
        print(json.dumps({'kind':'sharp_local_envelope','s':s,'L':L,'minimum_n2':minimal,
                          'pattern_count':len(rows),'witness_indices':witnesses,
                          'maximum_expected_cost_polynomial':polynomial(s,L,minimal)},sort_keys=True))
    print(json.dumps({'kind':'summary','counts':dict(stats),'sharp_parameter_classes':len(classes),
                      'maximum_half_quadratic_gap':str(max_gap),'max_gap_indices':max_indices,
                      'scope':'complete abstract local vertex-capacity atlas; no full-host realization or pool-existence claim'},sort_keys=True))
if __name__=='__main__':
    runpy.run_path(str(ROOT/'scripts/rs0003_singleton_io.py'))['run'](SELF,emit,{},'atlas')
