from pathlib import Path
from hashlib import sha256
from collections import Counter
from itertools import combinations
import json
R=Path.cwd();p=R/'audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';assert sha256(p.read_bytes().replace(b'\r\n',b'\n')).hexdigest()=='71c0478ccd37eaee40bc537465ef6d59baf4df5ef6917f58493609efcb69f4be';src=[json.loads(s) for s in p.read_bytes().splitlines()];summaries={r['tid']:r for r in src if r['kind']=='T_summary'};reps=[0,4,5,9,10,14,15,19,20,21,29,30,34,35,39,40]
for t in reps:
    f=summaries[t]['costs'];q=[s.bit_count()-c for s,c in enumerate(f)];Q=q.copy();Z=[s.bit_count() if f[s]==0 else -999 for s in range(512)]
    for i in range(9):
        for s in range(512):
            if s>>i&1:Q[s]=max(Q[s],Q[s^(1<<i)]);Z[s]=max(Z[s],Z[s^(1<<i)])
    gaps=[s for s in sorted(range(512),key=lambda s:(s.bit_count(),s)) if Q[s]>Z[s]];sq=lambda F:[(s,i,j,F[s|(1<<i)|(1<<j)]-F[s|(1<<i)]-F[s|(1<<j)]+F[s]) for s in sorted(range(512),key=lambda s:(s.bit_count(),s)) for i,j in combinations(range(9),2) if not s&((1<<i)|(1<<j))];qs=sq(Q);zs=sq(Z);w=lambda rows:next((r for r in rows if r[-1]>0),None);print(json.dumps(dict(tid=t,gap_count=len(gaps),max_gap=max((Q[s]-Z[s] for s in range(512))),first_gap=None if not gaps else dict(mask=gaps[0],Q=Q[gaps[0]],rZ=Z[gaps[0]]),Q_full=Q[-1],rZ_full=Z[-1],k=summaries[t]['k'],Q_submodular=not any(r[-1]>0 for r in qs),rZ_submodular=not any(r[-1]>0 for r in zs),Q_square_histogram=dict(Counter(r[-1] for r in qs)),rZ_square_histogram=dict(Counter(r[-1] for r in zs)),Q_failure=w(qs),rZ_failure=w(zs))))
