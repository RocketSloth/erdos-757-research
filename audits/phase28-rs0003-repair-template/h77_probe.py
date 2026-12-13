from pathlib import Path
from hashlib import sha256
from collections import Counter
import json
R=Path.cwd();I='audits/phase28-rs0003-first-repair-kernel/next-template-audit-inputs.json'
def h(p):return sha256((R/p).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
assert h(I)=='9467dcd3cc78a8e8c5028ae430d75ec876828724d18a19b0040bdabbb659ed6b';inp=json.loads((R/I).read_bytes());assert len(inp['sha256_lf'])==9
for p,pin in inp['sha256_lf'].items():assert h(p)==pin
inv=json.loads((R/inp['inventory_path']).read_bytes());assert len(inv['sha256_lf'])==34
for p,pin in inv['sha256_lf'].items():assert h(p)==pin
ob=json.loads((R/'audits/phase28-rs0003-first-repair-kernel/next-repair-obligations.json').read_bytes())['remaining'];source=[json.loads(s) for s in (R/'audits/phase28-rs0003-extension-minima/certificates.jsonl').read_bytes().splitlines()];cost={(r['tid'],r['mask']):r['cost'] for r in source if r['kind']=='minimum'}
fits=Counter();candidates=Counter();exceptions=[];bytype=Counter();dims=Counter()
for e in ob:
    t=e['tid'];M=e['minimal_mask'];w=e['added_selection'];S=e['monotone_best_selection'];passing=[]
    for i in range(9):
        if not M>>i&1:continue
        z=1<<i;X=M^z;zero=all(cost[t,Y|w]==0 for Y in range(512) if Y&~X==0 and Y!=X);ok=zero and cost[t,X]>=1 and cost[t,z]>=1 and cost[t,S]<=1;candidates[str(ok)]+=1
        if ok:passing.append(z)
    fits[len(passing)]+=1;bytype[str((t,bool(passing)))]+=1;dims[M.bit_count()-1]+=1
    if not passing:exceptions.append(dict(tid=t,M=M,A=e['mask'],S=S,w=w))
print(json.dumps(dict(entries=len(ob),fit_counts=dict(fits),candidate_counts=dict(candidates),types=dict(bytype),dimensions=dict(dims),exceptions=exceptions[:5]),sort_keys=True))
