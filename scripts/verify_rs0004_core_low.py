#!/usr/bin/env python3
"""Separate direct geometry and exact local obstruction checks for96 restrictions."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import runpy
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/verify_rs0004_core_low.py'
IO='scripts/rs0004_core_low_io.py'
IO_PIN='2edcb77cd55f5f25f34b6d154980e063d8eb0cff75a1e40fb61fe6c1b667154e'
CERT='audits/phase28-rs0004-core-low-arithmetic/certificates.jsonl'
CERT_PIN='b3351f67852df58e0d77836e098978c56fd34efd575dcf5b32a7386c9b806e04'
SOURCE='audits/phase28-rs0004/core-tree-rank2.jsonl'
ALG='scripts/prove_rs0004_internal_pair_obstruction.py'
COVERS='scripts/independent_rs0004_mixed_arithmetic.py'
CORE=((0,1,2),(2,3,4),(1,4,5),(3,5,6),(0,6,7))
TREES={1:((0,3,6),(0,1,2),(3,4,5),(6,7,8)),
       2:tuple(tuple(range(3*i,3*i+3)) for i in range(5))+((0,3,6),(1,9,12))}
PATTERNS={'claw10':((0,3,6),(0,1,2),(3,4,5),(6,7,8),(1,4,9),(2,7,9),(5,8,9)),
          'rank2-local16':TREES[2]+((0,10,15),(2,13,15),(11,14,15))}
def read(path):return [json.loads(line) for line in (ROOT/path).read_bytes().splitlines()]
def collision(q):
    seen={}
    for v,value in enumerate(q):
        if value in seen:return 'collision',[seen[value],v]
        seen[value]=v
    sums={}
    for a,b in combinations(range(len(q)),2):
        value=tuple(x+y for x,y in zip(q[a],q[b]))
        if value in sums:
            assert len({a,b,*sums[value]})==4
            return 'pair_sum',[list(sums[value]),[a,b]]
        sums[value]=(a,b)
    return None,None
def geometry(edges,x,mid,n):
    assert len(x)==len(set(x))==n and all(type(v)is int for v in x)
    assert len(mid)==len(set(mid))==len(edges)
    assert len({x[a]+x[b] for a,b in combinations(range(n),2)})==n*(n-1)//2
    actual=set()
    for triple in combinations(range(n),3):
        a,b,c=sorted(triple,key=x.__getitem__)
        if x[a]+x[c]==2*x[b]:actual.add((triple,b))
    assert actual==set(zip(edges,mid,strict=True))
    for four in combinations(range(n),4):
        assert len({abs(x[a]-x[b]) for a,b in combinations(four,2)})>=5
    return n*(n-1)*(n-2)*(n-3)//24
def emit():
    # Only prior independently implemented algebra/cover libraries are reused.
    # No producer or submitted mathematical solver is imported.
    algebra=runpy.run_path(str(ROOT/ALG))
    covers=runpy.run_path(str(ROOT/COVERS))
    proof_counts={}
    for label,edges in PATTERNS.items():
        counts=Counter()
        for mid in algebra['orientations'](edges):
            q,rank=algebra['quotient'](edges,mid)
            if label=='claw10':
                assert rank==7 and all(len(v)==9 for v in q)
                assert all(c==0 for v in q[:10] for c in v[-6:])
                assert all(v[:3]==(Fraction(0),)*3 for v in q[10:])
                assert [v[-6:] for v in q[10:]]==[tuple(Fraction(i==j) for j in range(6)) for i in range(6)]
                q=[v[:3] for v in q[:10]]
            else:assert rank==10 and len(q)==16 and all(len(v)==6 for v in q)
            reason,witness=collision(q)
            assert reason is not None
            counts[reason]+=1
            print(json.dumps({'kind':'pattern_obstruction','pattern':label,'mid':mid,'rank':rank,'forced':reason,'witness':witness},sort_keys=True))
        assert counts==({'collision':30,'pair_sum':252} if label=='claw10' else {'collision':432,'pair_sum':3717})
        proof_counts[label]=dict(counts)
    tables=read(SOURCE)
    records=read(CERT)
    assert len(records)==97 and records[-1]['kind']=='summary'
    certs={(r['record'],r['raw_row']):r for r in records[:-1]}
    assert len(certs)==96
    expected={}
    for rank in (1,2):
        table=tables[rank]
        residual=CORE+tuple(tuple(v+8 for v in e) for e in TREES[rank])
        assert table['rank']==rank and tuple(map(tuple,table['residual_edges']))==residual
        admitted=[i for i,row in enumerate(table['rows']) if row['degree_capacity'] and not row['full_f7_centers'] and row['hereditary_failure'] is None]
        assert len(admitted)==32*rank
        expected.update({(rank,i):table['rows'][i] for i in admitted})
    assert set(expected)==set(certs)
    totals=Counter()
    four_checks=0
    parents={1:('audits/phase28-rs0004/mixed.jsonl',2),2:('audits/phase28-rs0004/rank2.jsonl',0)}
    for identity,row in expected.items():
        rank,raw=identity
        c=certs[identity]
        assert c['source_path']==SOURCE and c['rank']==rank and c['pairs']==row['pairs']
        assert c['raw_row_sha256']==sha256(json.dumps(row,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        parent_path,parent_record=parents[rank]
        assert c['parent_path']==parent_path and c['parent_record']==parent_record
        parent_table=read(parent_path)[parent_record]
        parent=parent_table['rows'][c['parent_raw_row']]
        assert parent['pairs']==[[v+6 for v in p] for p in row['pairs']]
        assert parent['arithmetic']['status']==c['parent_arithmetic']
        n=18 if rank==1 else 24
        center=n-1
        residual=CORE+tuple(tuple(v+8 for v in e) for e in TREES[rank])
        edges=residual+tuple((*p,center) for p in map(tuple,row['pairs']))
        keep=list(range(8))+list(range(14,n+6))
        assert c['new_to_parent']==keep
        assert all(len(set(a)&set(b))<=1 for a,b in combinations(edges,2))
        assert max(Counter(v for e in edges for v in e).values())<=3
        assert all(sorted(Counter(v for e in five for v in e).values())!=[2]*6+[3] for five in combinations(edges,5))
        covers['hereditary'](n,edges)
        tau_r,tau_h=covers['tau'](residual),covers['tau'](edges)
        assert tau_r==4+2*rank and tau_h==tau_r+1
        if c['status']=='integer':
            assert parent['arithmetic']['status']=='integer'
            assert c['x']==[parent['arithmetic']['x'][v] for v in keep]
            four_checks+=geometry(edges,c['x'],tuple(c['mid']),n)
        else:
            assert c['status']=='excluded' and parent['arithmetic']['status']=='undecided'
            label='claw10' if rank==1 else 'rank2-local16'
            assert c['pattern']==label
            mapping=c['pattern_to_source']
            assert len(mapping)==len(set(mapping))==(10 if rank==1 else 16)
            assert all(0<=v<n for v in mapping)
            assert {frozenset(mapping[v] for v in e) for e in PATTERNS[label]}<=set(map(frozenset,edges))
        totals[c['status']]+=1
        print(json.dumps({'kind':'classified_host','source_path':SOURCE,'record':rank,'raw_row':raw,'status':c['status'],
                          'n':n,'m':len(edges),'tau_residual':tau_r,'tau_host_graph':tau_h,'k_graph':0},sort_keys=True))
    assert totals=={'integer':72,'excluded':24} and four_checks==583488
    print(json.dumps({'kind':'summary','classified':dict(totals),'four_subsets':four_checks,
                      'complete_pattern_proofs':proof_counts,'orientations':4431,'unmapped':0},sort_keys=True))
if __name__=='__main__':
    assert sha256((ROOT/IO).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==IO_PIN
    runpy.run_path(str(ROOT/IO))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
