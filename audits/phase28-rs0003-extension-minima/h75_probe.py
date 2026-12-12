from pathlib import Path
from hashlib import sha256
from collections import Counter
import json
R=Path.cwd();I='audits/phase28-rs0003-mechanism-atlas/next-extension-recertification-inputs.json'
def h(p):return sha256((R/p).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
assert h(I)=='345e4d5908d26555d41187078ba60c0d753821214e0f1e05b3f9c47447c87282'
inp=json.loads((R/I).read_bytes());assert len(inp['sha256_lf'])==9
for p,pin in inp['sha256_lf'].items():assert h(p)==pin
inv=json.loads((R/inp['inventory_path']).read_bytes());assert len(inv['sha256_lf'])==34
for p,pin in inv['sha256_lf'].items():assert h(p)==pin
atlas=[json.loads(s) for s in (R/'audits/phase28-rs0003-mechanism-atlas/certificates.jsonl').read_bytes().splitlines()]
rows=[json.loads(s) for s in (R/'audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl').read_bytes().splitlines()]
costs={r['tid']:r['costs'] for r in rows if r['kind']=='T_summary'};summary=Counter();miss=[]
for r in atlas:
    if r['kind']!='extension':continue
    tid=r['tid'];m=r['minimal_mask'];A=r['mask'];U=A^m;c=costs[tid]
    base=next(s for s in atlas if s['kind']=='mechanism' and s['tid']==tid and s['mask']==m)
    candidates=[(s|j,(s|j).bit_count()-c[s|j]) for s in base['availability']['Q_attainers'] for j in range(512) if j&~U==0]
    best=max(v for s,v in candidates);bound=best-r['rZ'];status='certified' if bound>0 else 'disappeared' if r['gap']==0 else 'persistent_unexplained'
    summary[status]+=1
    if status=='persistent_unexplained':miss.append(dict(tid=tid,minimal_mask=m,availability=A,Q=r['Q'],rZ=r['rZ'],best_monotone_credit=best,Q_attainers=r['Q_attainers']))
print(json.dumps(dict(summary=dict(summary),first=miss[:6]),sort_keys=True))
