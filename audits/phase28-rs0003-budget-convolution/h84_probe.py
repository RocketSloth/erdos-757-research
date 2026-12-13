from pathlib import Path
from hashlib import sha256
import json
R=Path(r'C:\Users\bkbwa\.codex\worktrees\phase28-dual-kernel\erdos-757-research')
def h(p):return sha256((R/p).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
p='audits/phase28-rs0003-paid-support/next-budget-convolution-inputs.json';assert h(p)=='20b11bf71767b1584f0c345673446d3f99b4e814c15b90ebe7b6135cb8d2f587';x=json.loads((R/p).read_bytes());assert len(x['sha256_lf'])==9
for p,pin in x['sha256_lf'].items():assert h(p)==pin,p
inv=json.loads((R/x['inventory_path']).read_bytes());assert len(inv['sha256_lf'])==34
for p,pin in inv['sha256_lf'].items():assert h(p)==pin,p
rows=[json.loads(s) for s in (R/'audits/phase28-rs0003-paid-support/independent.jsonl').read_bytes().splitlines()];cost={r['mask']:r['cost'] for r in rows if r['kind']=='fresh_minimum' and r['tid']==10};assert len(cost)==256
q=max(s.bit_count()-c for s,c in cost.items());print(json.dumps(dict(pins=9,nested=34,states=256,zero_rank=max(s.bit_count() for s,c in cost.items() if c==0),full_Q=q,full_Q_attainers=sum(s.bit_count()-c==q for s,c in cost.items()),Q1_attainers=sum(c<=1 and s.bit_count()-c==q for s,c in cost.items()),exact_cost_fronts={b:max(s.bit_count()-c for s,c in cost.items() if c==b) for b in sorted(set(cost.values()))}),sort_keys=True))
