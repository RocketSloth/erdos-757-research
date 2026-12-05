#!/usr/bin/env python3
"""Independent geometric-factor domain count and retained-size/union DP.

No mathematical producer, submitted script or prior verifier is imported.
Shared I/O checks pins and stores/compares evidence only.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb, prod
from pathlib import Path
import json
import runpy

ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/verify_rs0003_leaf_reserve.py'
CERT='audits/phase28-rs0003-leaf-reserve/certificates.jsonl'
CERT_PIN='4de6e15c90ebb4cd0c9c83d4681352663cc5d83ac8409c68f883822be892bec8'
def say(**row):print(json.dumps(row,sort_keys=True))

def union_size_counts(groups):
    states={(0,0):1}
    for g in groups:
        after=defaultdict(int)
        for (hit,k),n in states.items():after[hit,k]+=n;after[hit|g,k+1]+=n
        states=dict(after)
    assert sum(states.values())==2**len(groups)
    return states

def domain_counts():
    # Coefficient extraction of 14 geometric factors, independently from
    # the producer's 10-variable recursion with forced singleton counts.
    dp={(0,0,0,0,0):1}
    for g in range(1,15):
        after=defaultdict(int)
        for state,number in dp.items():
            capacity=state[:4];N=state[4]
            for k in range(1+min(4-capacity[v] for v in range(4) if g&(1<<v))):
                new=tuple(capacity[v]+(k if g&(1<<v) else 0) for v in range(4))+(N+k,)
                after[new]+=number
        dp=dict(after)
    return {state[4]:n for state,n in dp.items() if state[:4]==(4,4,4,4)}

def emit():
    rows=[json.loads(line) for line in (ROOT/CERT).read_bytes().splitlines()]
    profiles=[r for r in rows if r['kind']=='profile']
    counts=domain_counts();assert sum(counts.values())==3217==len(profiles)
    unique=set();hist=Counter();maximizers=set();best=Fraction(0);represented=0;controls=0
    for index,r in enumerate(profiles):
        ns=tuple(r['multiplicities']);assert len(ns)==14 and all(type(n)is int and 0<=n<=4 for n in ns)
        assert ns not in unique;unique.add(ns)
        assert all(sum(ns[g-1] for g in range(1,15) if g&(1<<v))==4 for v in range(4))
        assert r['index']==index
        groups=[g for g,n in enumerate(ns,1) for _ in range(n)]
        N=len(groups);assert N==r['sponsors'] and 6<=N<=16
        hist[N]+=1;represented+=2**N
        # Build the leaf-to-sponsor sets literally to check descriptive
        # absence-union data, but compute probability by a different DP.
        leaves=[{i for i,g in enumerate(groups) if g&(1<<v)} for v in range(4)]
        unions=[len(set().union(*(leaves[v] for v in range(4) if s&(1<<v)))) for s in range(16)]
        assert unions==r['absence_union_sizes']
        distribution=union_size_counts(groups)
        covered=[distribution.get((15,k),0) for k in range(N+1)]
        q=Fraction(sum(covered),2**N)
        assert q==Fraction(r['probability']) and q*65536==r['scaled_probability'] and q<=Fraction(225,256)
        # Expand successes classified by retained size; producer instead
        # expands the 16 inclusion-exclusion absence probabilities.
        coefficients=[0]*(N+1)
        for k,c in enumerate(covered):
            for j in range(N-k+1):coefficients[k+j]+=c*comb(N-k,j)*(-1)**j
        assert coefficients==r['uniform_polynomial']
        values=[]
        for p in map(Fraction,('0','1/8','1/3','1/2')):
            actual=sum(Fraction(c)*p**k*(1-p)**(N-k) for k,c in enumerate(covered))
            assert actual<=q;values.append(str(actual));controls+=1
        assert values==r['uniform_controls']
        if q>best:best=q;maximizers.clear()
        if q==best:maximizers.add(ns)
    assert dict(hist)==counts and represented==4522560 and controls==12868
    # Independent characterization of the seven four-leaf maxima.
    bipartitions=set()
    for a in range(1,15):
        b=15^a
        if a<b:
            vec=[0]*14;vec[a-1]=4;vec[b-1]=4;bipartitions.add(tuple(vec))
    assert maximizers==bipartitions and len(maximizers)==7 and best==Fraction(225,256)
    summary=next(r for r in rows if r['kind']=='census_summary')
    assert summary['profiles']==3217 and summary['maximum_scaled_probability']==57600 and summary['denominator']==65536
    assert summary['maximum']=='225/256' and set(map(tuple,summary['maximizers']))==maximizers
    assert {int(k):v for k,v in summary['sponsor_histogram'].items()}==counts
    assert summary['represented_Bernoulli_subsets']==represented
    assert summary['non_singleton_recursion_order']==[7,11,13,14,3,5,6,9,10,12]
    say(kind='verified_complete_domain',profiles=3217,coefficient_count=3217,sponsor_histogram=counts,
        represented_Bernoulli_subsets=represented,probability_controls=controls,
        maximum='225/256',maximizers=7,method='geometric-factor coefficient count plus union/retained-size DP')
    witnesses=[r for r in rows if r['kind']=='sharp_witness'];assert len(witnesses)==7
    caps=[];credits=[]
    for m,w in enumerate(witnesses):
        groups=w['groups'];assert w['m']==m and all(0<g<2**m and g.bit_count()<=3 for g in groups)
        loads=[sum(bool(g&(1<<v)) for g in groups) for v in range(m)]
        assert loads==w['leaf_loads'] and all(d==4 for d in loads)
        dist=union_size_counts(groups);wanted=(1<<m)-1
        q=Fraction(sum(n for (hit,k),n in dist.items() if hit==wanted),2**len(groups))
        target=Fraction(1) if m==0 else Fraction(15,16) if m<=3 else Fraction(225,256)
        assert q==target==Fraction(w['half_probability']) and Fraction(w['credit'])==556-600*q
        caps.append(str(q));credits.append(str(556-600*q))
        say(kind='verified_abstract_witness',m=m,probability=str(q),credit=str(556-600*q),
            status='local leaf-hit model only; actual-host gap attainment unresolved')
    # Explicit invalid-hypothesis controls, using direct union counting.
    def prob(groups,m,p):
        masses={0:Fraction(1)}
        for g in groups:
            after=defaultdict(Fraction)
            for hit,w in masses.items():after[hit]+=w*(1-p);after[hit|g]+=w*p
            masses=dict(after)
        return masses.get((1<<m)-1,Fraction(0))
    assert prob([15]*4,4,Fraction(1,2))==Fraction(15,16)>best
    assert prob([1]*5+[14]*5,4,Fraction(1,2))==Fraction(961,1024)>best
    assert prob([1]*4+[14]*4,4,Fraction(3,4))==Fraction(65025,65536)>best
    outcomes=[a+b for a in combinations(range(4),2) for b in combinations(range(4,8),2)]
    assert len(outcomes)==36 and all(sum(i in s for s in outcomes)==18 for i in range(8))
    assert all(any(i<4 for i in s) and any(i>=4 for i in s) for s in outcomes)
    old=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-hybrid/certificates.jsonl').read_bytes().splitlines()]
    host=next(r for r in old if r['kind']=='actual_host')
    request={v for c in host['deterministic'] for v in host['routes'][str(c)] if v<21}
    assert request==set(host['roots']) and len(request)==5
    assert host['preloaded_gap']=='1' and host['all_deterministic_true_ledger']==9746 and host['incorrect_initial_gap_dropped_ledger']==10346
    control=next(r for r in rows if r['kind']=='controls')
    assert control=={'kind':'controls','forbidden_membership4':'15/16','forbidden_load5':'961/1024',
        'outside_half_box':'65025/65536','correlated_outcomes':36,'correlated_marginals':['1/2']*8,'correlated_all_hit':'1',
        'inherited_actual_m0_gap':'1','inherited_true_ledger':9746,'inherited_wrong_ledger':10346}
    assert len(rows)==3227 and Counter(r['kind'] for r in rows)=={'profile':3217,'census_summary':1,'sharp_witness':7,'controls':1,'summary':1}
    assert rows[-1]['sharp_abstract_caps']==caps and rows[-1]['credits']==credits
    assert (rows[-1]['profiles'],rows[-1]['maximizers'])==(3217,7)
    say(kind='summary',complete_profiles=3217,maximizers=7,represented_subsets=represented,rational_controls=controls,
        sharp_abstract_caps=caps,credit_bounds=credits,negative_controls=4,
        scope='safe remaining-leaf reserve proof with sharp probability relaxation; actual-host attainment/global pool/density open')

if __name__=='__main__':
    runpy.run_path(str(ROOT/'scripts/rs0003_leaf_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
