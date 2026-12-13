from pathlib import Path
from hashlib import sha256
import json
R=Path(r'C:\Users\bkbwa\.codex\worktrees\phase28-dual-kernel\erdos-757-research')
def h(p):return sha256((R/p).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
p='audits/phase28-rs0003-support-composition/next-paid-support-inputs.json';assert h(p)=='da58c2034e5840859cd12bfa6033bf6822e3b5ef69f40178d7d3caea678fb4ee';x=json.loads((R/p).read_bytes());assert len(x['sha256_lf'])==9
for p,pin in x['sha256_lf'].items():assert h(p)==pin,p
inv=json.loads((R/x['inventory_path']).read_bytes());assert len(inv['sha256_lf'])==34
for p,pin in inv['sha256_lf'].items():assert h(p)==pin,p
rows=[json.loads(s) for s in (R/'audits/phase28-rs0003-support-composition/certificates.jsonl').read_bytes().splitlines()];cs=[r for r in rows if r['kind']=='component_profiles'];assert len(cs)==120 and sum(len(c['profiles']) for c in cs)==220
print(json.dumps(dict(top_pins=9,nested_pins=34,components=len(cs),zero_profiles=220,boundary_queries=sum(2**len(c['boundary']) for c in cs),max_boundary=max(len(c['boundary']) for c in cs),max_component_vertices=max(len(c['vertices']) for c in cs),isolated4_component=next(c for c in cs if c['tid']==10 and c['vertices']==[4])),sort_keys=True))
