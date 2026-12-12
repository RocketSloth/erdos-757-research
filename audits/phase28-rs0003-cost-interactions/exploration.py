from pathlib import Path
from hashlib import sha256
from collections import Counter
import json
R=Path.cwd();p=R/'audits/phase28-rs0003-cost-isomorphism/certificates.jsonl';assert sha256(p.read_bytes().replace(b'\r\n',b'\n')).hexdigest()=='e0c15550484f23721b934357ddf4c33d1174a19f68c1cdfa7dfbd702c891bee0';src=[json.loads(s) for s in p.read_bytes().splitlines()];functions={r['tid']:r['costs'] for r in src[0]['models']};reps=[r['representative'] for r in src if r['kind']=='cost_class']
for t in reps:
    f=functions[t];mu=f.copy()
    for j in range(9):
        for s in range(512):
            if s>>j&1:mu[s]-=mu[s^(1<<j)]
    supports=[s for s,c in enumerate(mu) if c and s.bit_count()>=2];blocks=[{v} for v in range(9)]
    for s in supports:
        merged=set().union(*(B for B in blocks if any(s>>v&1 for v in B)));blocks=[B for B in blocks if not B&merged]+[merged]
    blocks=sorted([sorted(B) for B in blocks]);high=[s for s,c in enumerate(mu) if c and s.bit_count()>2];w=None
    for s in sorted(range(512),key=lambda s:(s.bit_count(),s)):
        q=sum(c for a,c in enumerate(mu) if a&s==a and a.bit_count()<=2)
        if q!=f[s]:w=dict(mask=s,subset=[v for v in range(9) if s>>v&1],cost=f[s],quadratic=q);break
    print(json.dumps(dict(tid=t,degree=max((s.bit_count() for s,c in enumerate(mu) if c),default=0),nonzero=len([c for c in mu if c]),terms_by_order=dict(Counter(s.bit_count() for s,c in enumerate(mu) if c)),signs=dict(Counter('positive' if c>0 else 'negative' for c in mu if c)),blocks=blocks,linear=[mu[1<<v] for v in range(9)],higher_order_witness=w)))
