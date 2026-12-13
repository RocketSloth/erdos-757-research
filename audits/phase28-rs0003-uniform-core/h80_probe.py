from pathlib import Path
from hashlib import sha256
import json
R=Path(r'C:\Users\bkbwa\.codex\worktrees\phase28-dual-kernel\erdos-757-research')
def h(p):return sha256((R/p).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
p='audits/phase28-rs0003-higher-rank/next-uniform-core-inputs.json'
assert h(p)=='aa7221cff035d2e4a56cde514099e5082c8367dd5afadc22bb7a8ff292759298'
x=json.loads((R/p).read_bytes());assert len(x['sha256_lf'])==9
for p,v in x['sha256_lf'].items():assert h(p)==v,p
inv=json.loads((R/x['inventory_path']).read_bytes());assert len(inv['sha256_lf'])==34
for p,v in inv['sha256_lf'].items():assert h(p)==v,p
rows=[json.loads(s) for s in (R/'audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl').read_bytes().splitlines()]
m=next(x for x in rows if x['kind']=='maximum_T' and x['tid']==10)
print(json.dumps(m,sort_keys=True))
print('BASE',json.dumps(next(x for x in rows if x['kind']=='case' and x['tid']==10 and x['bits']==0),sort_keys=True))
print('NESTED_PINS',len(inv['sha256_lf']))
print('TYPE35',json.dumps(next(x for x in rows if x['kind']=='maximum_T' and x['tid']==35),sort_keys=True))
src=[json.loads(s) for s in (R/'audits/phase28-rs0003-extension-minima/certificates.jsonl').read_bytes().splitlines()]
cost={x['mask']:x['cost'] for x in src if x['kind']=='minimum' and x['tid']==35}
circuits=[s for s in cost if cost[s]>0 and all(cost[q]==0 for q in cost if q&s==q and q!=s)]
print('TYPE35_ZERO',json.dumps(dict(domain_mask=max(cost),zero_count=sum(v==0 for v in cost.values()),circuits=circuits,max_rank=max(s.bit_count() for s,v in cost.items() if v==0)),sort_keys=True))
