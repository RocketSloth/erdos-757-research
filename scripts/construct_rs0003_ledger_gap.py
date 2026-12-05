#!/usr/bin/env python3
"""Exact Bernstein certificates and all normalized six-sponsor alignments."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json
from math import comb
from pathlib import Path
import runpy
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/construct_rs0003_ledger_gap.py'
INPUT='audits/phase28-rs0003-singleton-loss/next-ledger-gap-inputs.json'
def bernstein(coeff,a,b):
    power=[sum(F(coeff[k])*comb(k,j)*a**(k-j)*(b-a)**j for k in range(j,7)) for j in range(7)]
    return [sum(power[j]*F(comb(i,j),comb(6,j)) for j in range(i+1)) for i in range(7)]
def matchings(vertices):
    if not vertices:
        yield ()
        return
    a,*rest=vertices
    for i,b in enumerate(rest):
        for tail in matchings(rest[:i]+rest[i+1:]):yield ((a,b),)+tail
def emit():
    source=json.loads((ROOT/INPUT).read_bytes())
    atlas=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-singleton-loss/atlas.jsonl').read_bytes().splitlines()]
    row=atlas[1998]
    assert row['index']==1998 and row['groups']==[1,1,2,2,4,4]
    phi=row['exact_polynomial']
    B=[-1800*c for c in phi]
    B[0]+=34*7-106*6;B[1]+=600*6
    assert B==source['ledger_polynomial_ascending']
    f=[F(c,1800) for c in B]
    f[0]+=F(398,1800)
    g=[-c for c in f];g[0]+=F(1,8)
    print(json.dumps({'kind':'model','source':INPUT,'pattern':1998,'c':7,'t':6,'pool':6,'requested':3,
                      'Phi_ascending':phi,'B_ascending':B,'f_ascending':list(map(str,f)),'g_ascending':list(map(str,g)),
                      'host_status':'abstract fixed requests/counts; no full H or arithmetic realization'},sort_keys=True))
    coarse=bernstein(g,F(0),F(1,2))
    assert min(coarse)<0
    print(json.dumps({'kind':'inconclusive_coarse_certificate','a':'0','b':'1/2','degree':6,
                      'coefficients':list(map(str,coarse)),'status':'negative coefficients do not refute g; subdivision required'},sort_keys=True))
    minima=[]
    for a,b in ((F(0),F(1,4)),(F(1,4),F(1,2))):
        coefficients=bernstein(g,a,b)
        assert min(coefficients)>0
        minima.append(min(coefficients))
        print(json.dumps({'kind':'positive_interval_certificate','a':str(a),'b':str(b),'degree':6,
                          'coefficients':list(map(str,coefficients)),'minimum':str(min(coefficients))},sort_keys=True))
    assert min(minima)==F(1,120)
    ms=list(matchings(list(range(6))))
    assert len(ms)==15 and ms[0]==((0,1),(2,3),(4,5))
    counts=Counter()
    optcounts=Counter()
    for index,(a,b) in enumerate(product(ms,repeat=2)):
        triple=(ms[0],a,b)
        multiplicity=Counter(edge for matching in triple for edge in matching)
        m=max(multiplicity.values())
        ledgers=[]
        for U in range(64):
            k=U.bit_count()
            h=sum(bool(U>>v&1 and U>>w&1) for matching in triple for v,w in matching)
            saving=F(3-k)+F(h,4)-F(3,2**k)
            ledgers.append(-398+600*saving)
        optimum=max(ledgers)
        maximizers=[U for U,value in enumerate(ledgers) if value==optimum]
        assert optimum==-398+150*(1+m)
        counts[m]+=1;optcounts[str(optimum)]+=1
        print(json.dumps({'kind':'alignment','index':index,'matchings':triple,'maximum_edge_multiplicity':m,
                          'corner_ledgers':list(map(str,ledgers)),'maximum_ledger':str(optimum),
                          'maximizing_active_masks':maximizers},sort_keys=True))
    assert counts=={1:32,2:168,3:25}
    print(json.dumps({'kind':'summary','interval_cells':2,'g_lower':'1/120','f_upper':'7/60','uniform_ledger_upper':'-188',
                      'matchings':15,'normalized_alignments':225,'cube_corners':14400,'multiplicity_counts':dict(counts),
                      'optimized_ledger_counts':dict(optcounts),'scope':'fixed abstract requests and probability box only; no full-host or all-route impossibility'},sort_keys=True))
if __name__=='__main__':
    runpy.run_path(str(ROOT/'scripts/rs0003_ledger_io.py'))['run'](SELF,emit,{},'certificates')
