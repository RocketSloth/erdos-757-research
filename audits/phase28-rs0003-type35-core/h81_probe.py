from pathlib import Path
from hashlib import sha256
from itertools import combinations
import json
R=Path(r'C:\Users\bkbwa\.codex\worktrees\phase28-dual-kernel\erdos-757-research')
def h(p):return sha256((R/p).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
p='audits/phase28-rs0003-uniform-core/next-type35-core-inputs.json';assert h(p)=='136bdc7f78abbfe162a649c2eab2a8c796cd5cc986fca086de5e90d56d015963'
x=json.loads((R/p).read_bytes());assert len(x['sha256_lf'])==9
for p,pin in x['sha256_lf'].items():assert h(p)==pin,p
inv=json.loads((R/x['inventory_path']).read_bytes());assert len(inv['sha256_lf'])==34
for p,pin in inv['sha256_lf'].items():assert h(p)==pin,p
rows=[json.loads(s) for s in (R/'audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl').read_bytes().splitlines()];m=next(r for r in rows if r['kind']=='maximum_T' and r['tid']==35)
groups=[{v} for v in m['vertices']]
for e in m['residual_edges']:
    hit=[g for g in groups if g&set(e)];groups=[g for g in groups if g not in hit]+[set().union(*hit)]
core=next(g for g in groups if 0 in g);es=[e for e in m['residual_edges'] if set(e)<=core]
covers=[list(c) for c in combinations(sorted(core),5) if all(set(c)&set(e) for e in es)]
cases={r['bits']:r for r in rows if r['kind']=='case' and r['tid']==35}
print(json.dumps(dict(core=sorted(core),edges=es,minimum_covers=covers,core_count=len(covers),always=sorted(set.intersection(*map(set,covers))),never=sorted(core-set.union(*map(set,covers))),port_projections=sorted({tuple(sorted(set(c)&{9,12,15,18})) for c in covers}),base_cover=cases[0]['residual_cover'],singleton_covers={s:cases[s]['residual_cover'] for s in [2,4,8,16]},components=len(groups)),sort_keys=True))
