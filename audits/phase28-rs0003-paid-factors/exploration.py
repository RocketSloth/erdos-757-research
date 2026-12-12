from pathlib import Path
from hashlib import sha256
from collections import Counter
import json
R=Path.cwd();paths={'audits/phase28-rs0003-optional-credit/certificates.jsonl':'778eed6d94ade50e42f09180162810c64480c400ff29d225e566b8df21cba404','audits/phase28-rs0003-cost-interactions/certificates.jsonl':'60d70f928fd881ef8aae8771c39dc43ab2e12bb7c4e2bdb125618fdee7e829cf'}
for p,h in paths.items():assert sha256((R/p).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==h
o=[json.loads(s) for s in (R/list(paths)[0]).read_bytes().splitlines()];factors=[json.loads(s) for s in (R/list(paths)[1]).read_bytes().splitlines()];models={r['tid']:r for r in o if r['kind']=='representative'}
def env(f):
    n=(len(f)-1).bit_length();Q=[s.bit_count()-c for s,c in enumerate(f)];Z=[s.bit_count() if c==0 else -1 for s,c in enumerate(f)]
    for i in range(n):
        for s in range(1<<n):
            if s>>i&1:Q[s]=max(Q[s],Q[s^(1<<i)]);Z[s]=max(Z[s],Z[s^(1<<i)])
    return Q,Z
for r in [r for r in factors if r['kind']=='representative']:
    t=r['tid'];m=models[t];gap=[q-z for q,z in zip(m['Q'],m['rZ'])];G=[s for s in range(512) if gap[s]>0];minimal=[s for s in G if not any(a!=s and a&s==a for a in G)];edges=[(s,i,gap[s],gap[s|(1<<i)]) for s in sorted(range(512),key=lambda s:(s.bit_count(),s)) for i in range(9) if not s>>i&1];summary=[]
    for a in r['factors']:
        q,z=env(a['values']);g=[x-y for x,y in zip(q,z)]
        if any(g):summary.append(dict(indices=a['indices'],local_gap_count=sum(x>0 for x in g),local_full_gap=g[-1]))
    print(json.dumps(dict(tid=t,minimal_gap_masks=minimal,minimal_sizes=[s.bit_count() for s in minimal],gap_factors=summary,transitions={str(k):v for k,v in Counter((a,b) for s,i,a,b in edges).items()},first_disappearance=next((e for e in edges if e[2]>e[3]),None),first_creation=next((e for e in edges if e[2]<e[3]),None),first_persistence=next((e for e in edges if e[2]==e[3]>0),None))))
