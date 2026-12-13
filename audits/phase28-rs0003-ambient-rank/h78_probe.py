from pathlib import Path
from hashlib import sha256
import json
R=Path.cwd();I='audits/phase28-rs0003-repair-template/next-ambient-rank-inputs.json'
def h(p):return sha256((R/p).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
assert h(I)=='1550b22e3eece2b70a235500540f70edef7c9c04b6b5ff9985f825f0187253f3';inp=json.loads((R/I).read_bytes());assert len(inp['sha256_lf'])==9
for p,pin in inp['sha256_lf'].items():assert h(p)==pin
inv=json.loads((R/inp['inventory_path']).read_bytes());assert len(inv['sha256_lf'])==34
for p,pin in inv['sha256_lf'].items():assert h(p)==pin
rows=[json.loads(s) for s in (R/'audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl').read_bytes().splitlines()];m=next(r for r in rows if r['kind']=='maximum_T' and r['tid']==10);cases={r['bits']:r for r in rows if r['kind']=='case' and r['tid']==10}
print(json.dumps(dict(T=m['T'],costs={s:cases[s]['extra'] for s in range(512) if s&~79==0},full79=cases[79]['residual_cover'],selected71=cases[71]['residual_cover'],center13=next(a for a in m['attachment_maps'] if a['center']==13))))
groups=[{v} for v in m['vertices']]
for e in m['residual_edges']:
    hit=[g for g in groups if g&set(e)];new=set().union(*hit);groups=[g for g in groups if not g&set(e)]+[new]
for vs in groups:
    if any(v in vs for v in [1,14,10]):print(json.dumps(dict(vertices=sorted(vs),edges=[e for e in m['residual_edges'] if set(e)<=vs],source79=sorted(set(cases[79]['residual_cover'])&vs))))
