#!/usr/bin/env python3
"""Independent geometry and exact-cover validation for the submitted 80 II rows."""
from collections import Counter
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
AUDIT=ROOT/'audits/phase28-rs0004-internal-pairs'
INPUT='audits/phase28-rs0004/ext14-pairs.jsonl'
LIB='scripts/independent_rs0004_mixed_arithmetic.py'
PINS={INPUT:'7cf0c15313a54bdecd36196a3c21e2e0c8e161d21f2adce91286b246b07c8f68',
      LIB:'22d93d0185f298071e5887cda7cf13013b2e6f91fd51b0467876c0dd89f92cd8'}

def main():
    if not __debug__:
        raise SystemExit('Assertions must be enabled')
    for p,pin in PINS.items():
        assert sha256((ROOT/p).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==pin,p
    # Reuse only the prior independent audit's inspected code, never the submission solver.
    lib=runpy.run_path(str(ROOT/LIB))
    ext=lib['EXT']
    table=next(t for t in map(json.loads,(ROOT/INPUT).read_text().splitlines()) if t['roles']=='II')
    assert tuple(map(tuple,table['residual_edges']))==ext and table['centers']==[14,15]
    candidates=[r for r in table['rows'] if r['linear'] and r['degree_capacity']
                and r.get('full_f7_centers')==[] and r.get('hereditary_failure') is None]
    log=(AUDIT/'arithmetic.jsonl').read_bytes().replace(b'\r\n',b'\n')
    assert sha256(log).hexdigest()==json.loads((AUDIT/'manifest.json').read_bytes())['stdout']['lf']
    rows=list(map(json.loads,log.splitlines()))
    assert len(rows)==len(candidates)==80 and [r['index'] for r in rows]==list(range(80))
    cover_cost=lib['forced_costs'](14,ext)
    assert cover_cost[0]==5
    summaries=[]
    for row,candidate in zip(rows,candidates,strict=True):
        assert row['roles']=='II' and row['budget']==512
        assert all(row[k]==candidate[k] for k in ('first_pairs','second_pairs'))
        result=row['arithmetic']
        status=result['status']
        assert status in ('integer','undecided'), 'No independently certified impossibility claim'
        assert result['tried']==sum(result['failures'].values())+(status=='integer')
        assert 1<=result['tried']<=512
        if status=='undecided':
            assert result['tried']==512 and 'x' not in result and 'mid' not in result
        pairs=[list(map(tuple,row[k])) for k in ('first_pairs','second_pairs')]
        host=ext+tuple(tuple(sorted((*p,c))) for ps,c in zip(pairs,(14,15)) for p in ps)
        assert len(host)==14
        assert all(len(set(e)&set(f))<=1 for e,f in combinations(host,2))
        assert max(Counter(v for e in host for v in e).values())<=3
        assert all(sum(c in e for c in (14,15))<=1 for e in host)
        for five in combinations(host,5):
            assert sorted(Counter(v for e in five for v in e).values())!=[2]*6+[3]
        lib['hereditary'](16,host)
        profiles=[]
        for keep in range(4):
            selected=[p for i,ps in enumerate(pairs) if keep>>i&1 for p in ps]
            profiles.append(min(cover_cost[sum(1<<v for v in set(route))]-5
                                for route in product(*selected)))
        exact=lib['tau'](host)
        assert exact==5+min(2-keep.bit_count()+profiles[keep] for keep in range(4))
        assert profiles[1]>=1 and profiles[2]>=1
        summary={'index':row['index'],'roles':'II','arithmetic_status':status,
                 'orientations_tried':result['tried'],'n':16,'m':14,'tau_residual':5,
                 'tau_host':exact,'k':7-exact,'forced_extra_by_kept_mask':profiles,
                 'all_4_subsets':1820 if status=='integer' else 0}
        if status=='integer':
            # Direct AP/midpoint/pair-sum/four-point checks and a second route/host computation.
            certificate=lib['validate'](row,table,((14,ext),))
            assert all(certificate[k]==summary[k] for k in certificate)
        summaries.append(summary)
        print(json.dumps(summary,sort_keys=True))
    print(json.dumps({'combinatorial_hosts':80,
                      'arithmetic_status_counts':dict(sorted(Counter(s['arithmetic_status'] for s in summaries).items())),
                      'k_counts_all_graphs':dict(sorted(Counter(s['k'] for s in summaries).items())),
                      'k_counts_integer_hosts':dict(sorted(Counter(s['k'] for s in summaries if s['arithmetic_status']=='integer').items())),
                      'all_4_subsets':sum(s['all_4_subsets'] for s in summaries)},sort_keys=True))

if __name__=='__main__':
    main()
