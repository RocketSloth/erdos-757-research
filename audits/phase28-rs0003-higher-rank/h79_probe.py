from pathlib import Path
from hashlib import sha256
import json
R=Path.cwd();I='audits/phase28-rs0003-ambient-rank/next-higher-rank-inputs.json'
def h(p):return sha256((R/p).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
assert h(I)=='72aeeca7fa94280e68aab9ab96665103c5b67da88240a7728a27f7834844ebf8';inp=json.loads((R/I).read_bytes());assert len(inp['sha256_lf'])==9
for p,pin in inp['sha256_lf'].items():assert h(p)==pin
inv=json.loads((R/inp['inventory_path']).read_bytes());assert len(inv['sha256_lf'])==34
for p,pin in inv['sha256_lf'].items():assert h(p)==pin
rows=[json.loads(s) for s in (R/'audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl').read_bytes().splitlines()];m=next(r for r in rows if r['kind']=='maximum_T' and r['tid']==10);cases={r['bits']:r for r in rows if r['kind']=='case' and r['tid']==10}
print(json.dumps(dict(T=m['T'],costs={s:cases[s]['extra'] for s in range(512) if s&~87==0},full87=cases[87]['residual_cover'],selected71=cases[71]['residual_cover'],center16=next(a for a in m['attachment_maps'] if a['center']==16))))
