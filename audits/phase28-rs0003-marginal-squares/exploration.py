from pathlib import Path
from hashlib import sha256
from collections import Counter
from itertools import combinations
import json
R=Path.cwd();p=R/'audits/phase28-rs0003-cost-interactions/certificates.jsonl';assert sha256(p.read_bytes().replace(b'\r\n',b'\n')).hexdigest()=='60d70f928fd881ef8aae8771c39dc43ab2e12bb7c4e2bdb125618fdee7e829cf';src=[json.loads(s) for s in p.read_bytes().splitlines()]
for r in [r for r in src if r['kind']=='representative']:
    f=r['reconstructed'];first=[(s,i,f[s|(1<<i)]-f[s]) for s in sorted(range(512),key=lambda s:(s.bit_count(),s)) for i in range(9) if not s>>i&1];square=[(s,i,j,f[s|(1<<i)|(1<<j)]-f[s|(1<<i)]-f[s|(1<<j)]+f[s]) for s in sorted(range(512),key=lambda s:(s.bit_count(),s)) for i,j in combinations(range(9),2) if not s&((1<<i)|(1<<j))];w=lambda rows,p:next((row for row in rows if p(row[-1])),None)
    print(json.dumps(dict(tid=r['tid'],cost_first_histogram=dict(Counter(x[-1] for x in first)),cost_square_histogram=dict(Counter(x[-1] for x in square)),cost_monotone=all(x[-1]>=0 for x in first),credit_monotone=all(x[-1]<=1 for x in first),cost_submodular=all(x[-1]<=0 for x in square),cost_supermodular=all(x[-1]>=0 for x in square),credit_monotonicity_failure=w(first,lambda d:d>1),cost_submodularity_failure=w(square,lambda d:d>0),cost_supermodularity_failure=w(square,lambda d:d<0))))
