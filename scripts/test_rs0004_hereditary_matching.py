"""Exhaustive small controls for the inspected two-vertex-deletion Hall test."""
import hashlib
from itertools import combinations
import json
from pathlib import Path
import runpy

def main():
    source=Path(__file__).with_name('check_rs0004_tree_cross.py')
    pin='6305891ec78019279ebf18eb95d1a2f99616c6932c5d0ecd128b144eec378e10'
    assert hashlib.sha256(source.read_bytes().replace(b'\r\n',b'\n')).hexdigest()==pin
    matcher=runpy.run_path(str(source))['hereditary_by_matching']
    counts=[0,0]
    for n,limit in ((5,10),(6,4)):
        triples=list(combinations(range(n),3))
        for k in range(limit+1):
            for edges in combinations(triples,k):
                em=[sum(1<<v for v in e) for e in edges]
                expected=any(sum(e&s==e for e in em)>s.bit_count()-2
                             for s in range(1<<n) if s.bit_count()>=2)
                witness=matcher(n,edges)
                assert (witness is not None)==expected
                if witness is not None:
                    assert sum(set(e)<=set(witness) for e in edges)>len(witness)-2
                counts[expected]+=1
    print(json.dumps({'source_lf':pin,
                      'exhaustive_graph_families':[{'vertices':5,'max_edges':10},{'vertices':6,'max_edges':4}],
                      'controls':sum(counts),'hereditary_pass':counts[0],
                      'hereditary_fail':counts[1]},sort_keys=True))

if __name__=='__main__':
    if not __debug__: raise SystemExit('Assertions required')
    main()
