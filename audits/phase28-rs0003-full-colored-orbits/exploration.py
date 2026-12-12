from pathlib import Path
from hashlib import sha256
from collections import Counter
import json
R=Path.cwd();p=R/'audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';assert sha256(p.read_bytes().replace(b'\r\n',b'\n')).hexdigest()=='71c0478ccd37eaee40bc537465ef6d59baf4df5ef6917f58493609efcb69f4be';src=[json.loads(s) for s in p.read_bytes().splitlines()];E=src[0]['full_edges'];ts={r['tid']:r['T'] for r in src if r['kind']=='maximum_T'};A=[[] for _ in range(162)]
for i,e in enumerate(E):
    for v in e:A[v].append(101+i);A[101+i].append(v)
C={t:[int(v in T) for v in range(101)]+[2]*61 for t,T in ts.items()}
for rnd in range(20):
    profiles={t:tuple(sorted(Counter(c).items())) for t,c in C.items()};groups=sorted({p for p in profiles.values()});print(json.dumps(dict(round=rnd,node_colors=len(set(x for c in C.values() for x in c)),model_classes=len(groups),classes=[[t for t in ts if profiles[t]==p] for p in groups])))
    sig={t:[(c[v],tuple(sorted(c[u] for u in A[v]))) for v in range(162)] for t,c in C.items()};palette=sorted({s for a in sig.values() for s in a});lookup={s:i for i,s in enumerate(palette)};new={t:[lookup[s] for s in ss] for t,ss in sig.items()}
    if len(palette)==len(set(x for c in C.values() for x in c)):break
    C=new
