from pathlib import Path
from hashlib import sha256
import json,itertools
R=Path.cwd();I='audits/phase28-rs0003-extension-minima/next-repair-kernel-inputs.json'
def h(p):return sha256((R/p).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
assert h(I)=='28d04271181dcb47e210e510d8e546e301510a30e256e243584d60d7db28c5ad'
inp=json.loads((R/I).read_bytes());assert len(inp['sha256_lf'])==9
for p,pin in inp['sha256_lf'].items():assert h(p)==pin
inv=json.loads((R/inp['inventory_path']).read_bytes());assert len(inv['sha256_lf'])==34
for p,pin in inv['sha256_lf'].items():assert h(p)==pin
rows=[json.loads(s) for s in (R/'audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl').read_bytes().splitlines()]
m=next(r for r in rows if r['kind']=='maximum_T' and r['tid']==10);cases={r['bits']:r for r in rows if r['kind']=='case' and r['tid']==10};C=cases[67]['residual_cover'];D=cases[71]['residual_cover']
print(json.dumps(dict(T=m['T'],C=C,D=D,attachment=[a for i,a in enumerate(m['attachment_maps']) if 71>>i&1],costs={str(s):cases[s]['extra'] for s in range(512) if s&~71==0})))
left=[set([v]) for v in m['vertices']]
for e in m['residual_edges']:
    hit=[a for a in left if a&set(e)];new=set().union(*hit);left=[a for a in left if not a&set(e)]+[new]
parts=sorted(left,key=lambda a:min(a))
for vs in parts:
    es=[e for e in m['residual_edges'] if set(e)<=vs]
    if 1 in vs or any(v in vs for v in [7,10,30,31]):print(json.dumps(dict(vertices=sorted(vs),edges=es,C=sorted(set(C)&vs),D=sorted(set(D)&vs))))
print(json.dumps(dict(old_unhit_new_pairs=[x['pair'] for a in m['attachment_maps'] if a['center']==11 for x in a['incident'] if not set(x['pair'])&set(C)],dropped_point_demands=[(a['center'],x['pair']) for a in m['attachment_maps'] for x in a['incident'] if 1 in x['pair']],source_baseline=m['base_tau'],components=len(parts))))
