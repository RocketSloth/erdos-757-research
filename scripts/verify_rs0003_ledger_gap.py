#!/usr/bin/env python3
"""Independent polynomial re-expansion, covers and complete cube-corner audit."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations,product
import json
from math import comb,prod
from pathlib import Path
import runpy
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/verify_rs0003_ledger_gap.py'
INPUT='audits/phase28-rs0003-ledger-gap/certificates.jsonl'
INPUT_PIN='bd3394e79d1fe05d074113ab4e10baabde3a4c50bf4c41b7aeb2d2351c0b0ebd'
def multiply(a,b):
    out=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return out
def compose(poly,a,b):
    result=[F(0)]*7
    power=[F(1)]
    for c in poly:
        for i,x in enumerate(power):result[i]+=c*x
        power=multiply(power,[a,b-a])
    return result
def expanded_bernstein(coeff):
    result=[F(0)]*7
    for j,b in enumerate(coeff):
        term=[F(0)]*j+[b*comb(6,j)]
        for _ in range(6-j):term=multiply(term,[F(1),F(-1)])
        for i,x in enumerate(term):result[i]+=x
    return result
def value(poly,p):return sum(c*p**i for i,c in enumerate(poly))
def emit():
    # No producer, original solver or prior mathematical helper is imported.
    rows=[json.loads(s) for s in (ROOT/INPUT).read_bytes().splitlines()]
    assert len(rows)==230 and rows[0]['kind']=='model' and rows[-1]['kind']=='summary'
    source=json.loads((ROOT/'audits/phase28-rs0003-singleton-loss/next-ledger-gap-inputs.json').read_bytes())
    model=rows[0]
    assert (model['c'],model['t'],model['pool'],model['requested'],model['pattern'])==(7,6,6,3,1998)
    absent=[F(1)]
    for _ in range(6):absent=multiply(absent,[F(1),F(-1)])
    phi=absent.copy();phi[0]-=1;phi[1]+=6;phi[2]-=3
    B=[-1800*c for c in phi];B[0]+=34*7-106*6;B[1]+=3600
    assert phi==model['Phi_ascending'] and B==model['B_ascending']==source['ledger_polynomial_ascending']
    f=[c/1800 for c in B];f[0]+=F(398,1800)
    g=[-c for c in f];g[0]+=F(1,8)
    assert list(map(F,model['f_ascending']))==f and list(map(F,model['g_ascending']))==g
    coarse=rows[1]
    assert coarse['kind']=='inconclusive_coarse_certificate' and coarse['degree']==6
    cb=list(map(F,coarse['coefficients']))
    assert expanded_bernstein(cb)==compose(g,F(0),F(1,2)) and min(cb)==F(-1,24)
    assert (coarse['a'],coarse['b'])==('0','1/2')
    intervals=rows[2:4]
    left=F(0)
    minima=[]
    for cell in intervals:
        assert cell['kind']=='positive_interval_certificate' and cell['degree']==6
        a,b=F(cell['a']),F(cell['b'])
        assert a==left and a<b<=F(1,2)
        coefficients=list(map(F,cell['coefficients']))
        assert len(coefficients)==7 and expanded_bernstein(coefficients)==compose(g,a,b)
        assert F(cell['minimum'])==min(coefficients)>0
        minima.append(min(coefficients))
        left=b
    assert left==F(1,2) and min(minima)==F(1,120)
    upper=F(-398)+1800*(F(1,8)-min(minima))
    assert upper==-188 and rows[-1]['uniform_ledger_upper']==str(upper)
    # An invalid shifted polynomial is already negative at the left endpoint.
    bad=g.copy();bad[0]-=F(1,4)
    assert value(bad,F(0))==F(-1,8)
    print(json.dumps({'kind':'verified_interval','partition':[[c['a'],c['b']] for c in intervals],
                      'minimum_bernstein_coefficient':str(min(minima)),'f_upper':'7/60','B_upper':str(upper),
                      'coarse_certificate':'inconclusive, minimum -1/24','shifted_negative_control_at_zero':'-1/8',
                      'method':'exact coefficient identities and Bernstein nonnegative partition of unity'},sort_keys=True))
    # Independent domain construction: choose edge triples from all15 pairs,
    # and keep exactly those covering six labels without repetition.
    pairs=list(combinations(range(6),2))
    matchings=[]
    candidates=0
    for triple in combinations(pairs,3):
        candidates+=1
        if len({v for edge in triple for v in edge})==6:matchings.append(triple)
    matchings.sort()
    assert candidates==455 and len(matchings)==15
    first=((0,1),(2,3),(4,5))
    assert matchings[0]==first
    covers=[frozenset(v for v in range(3) if bits>>v&1) for bits in range(1,8)]
    mcounts=Counter();optcounts=Counter()
    corner_count=0
    deterministic_subsets=0
    heterogeneous_count=0
    for index,(second,third) in enumerate(product(matchings,repeat=2)):
        row=rows[4+index]
        ms=(first,second,third)
        assert row['kind']=='alignment' and row['index']==index and tuple(tuple(map(tuple,m)) for m in row['matchings'])==ms
        multiplicity=Counter(edge for matching in ms for edge in matching)
        m=max(multiplicity.values())
        assert m==row['maximum_edge_multiplicity']
        deterministic=[]
        for selected in range(64):
            total=0
            for matching in ms:
                required=frozenset(i for i,(a,b) in enumerate(matching) if selected>>a&1 or selected>>b&1)
                total+=min(len(c) for c in covers if required<=c)-1
            deterministic.append(total)
            deterministic_subsets+=1
        ledgers=[]
        for active in range(64):
            total_cost=0
            selected=active
            while True:
                total_cost+=deterministic[selected]
                if selected==0:break
                selected=(selected-1)&active
            k=active.bit_count()
            expected_cost=F(total_cost,2**k)
            ledgers.append(-398+600*(F(k,2)-expected_cost))
            corner_count+=1
        assert list(map(F,row['corner_ledgers']))==ledgers
        optimum=max(ledgers)
        maximizers=[U for U,b in enumerate(ledgers) if b==optimum]
        assert F(row['maximum_ledger'])==optimum==-398+150*(1+m)
        assert row['maximizing_active_masks']==maximizers
        # Three genuinely noncorner rational vectors, all within [0,1/2].
        probes=([F(i+1,14) for i in range(6)],[F(1,2) if i%2==0 else F(1,3) for i in range(6)],
                [F((5*i+1)%7,14) for i in range(6)])
        checked=[]
        for probabilities in probes:
            expected=sum(F(cost)*prod(probabilities[i] if selected>>i&1 else 1-probabilities[i] for i in range(6))
                         for selected,cost in enumerate(deterministic))
            ledger=-398+600*(sum(probabilities)-expected)
            assert ledger<=optimum
            checked.append(str(ledger));heterogeneous_count+=1
        mcounts[m]+=1;optcounts[str(optimum)]+=1
        print(json.dumps({'kind':'verified_alignment','index':index,'maximum_edge_multiplicity':m,
                          'maximum_ledger':str(optimum),'maximizing_active_masks':maximizers,
                          'corner_count':64,'noncorner_probe_ledgers':checked,
                          'method':'complete cover/subset costs and exact Bernoulli corner averaging'},sort_keys=True))
    assert mcounts=={1:32,2:168,3:25} and optcounts=={'-98':32,'52':168,'202':25}
    summary=rows[-1]
    assert {int(k):v for k,v in summary['multiplicity_counts'].items()}==mcounts
    assert summary['optimized_ledger_counts']==optcounts
    assert corner_count==deterministic_subsets==14400 and heterogeneous_count==675
    assert (summary['normalized_alignments'],summary['cube_corners'],summary['matchings'],summary['interval_cells'])==(225,14400,15,2)
    print(json.dumps({'kind':'summary','interval_cells':2,'B_uniform_upper':'-188','matching_candidates':candidates,
                      'matchings':15,'alignments':225,'deterministic_subset_costs':deterministic_subsets,'corner_ledgers':corner_count,
                      'noncorner_probability_controls':heterogeneous_count,'optimized_ledger_counts':dict(optcounts),
                      'scope':'fixed abstract requests/probability box; multiaffine proof covers interior; no full H or universal claim'},sort_keys=True))
if __name__=='__main__':
    runpy.run_path(str(ROOT/'scripts/rs0003_ledger_io.py'))['run'](SELF,emit,{INPUT:INPUT_PIN},'independent')
