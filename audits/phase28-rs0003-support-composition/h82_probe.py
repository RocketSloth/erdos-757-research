from pathlib import Path
from hashlib import sha256
import json
R=Path(r'C:\Users\bkbwa\.codex\worktrees\phase28-dual-kernel\erdos-757-research')
def h(p):return sha256((R/p).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
p='audits/phase28-rs0003-type35-core/next-support-composition-inputs.json';assert h(p)=='a0c19b77e0ae83f7f46c6ea480cb56b34026aad114106c6ae67e19db1044cfea'
x=json.loads((R/p).read_bytes());assert len(x['sha256_lf'])==9
for p,pin in x['sha256_lf'].items():assert h(p)==pin,p
inv=json.loads((R/x['inventory_path']).read_bytes());assert len(inv['sha256_lf'])==34
for p,pin in inv['sha256_lf'].items():assert h(p)==pin,p
rows=[json.loads(s) for s in (R/'audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl').read_bytes().splitlines()]
for dom in x['domains']:
    m=next(r for r in rows if r['kind']=='maximum_T' and r['tid']==dom['tid']);gs=[{v} for v in m['vertices']];pairs=[q['pair'] for i,a in enumerate(m['attachment_maps']) if dom['domain_mask']>>i&1 for q in a['incident']];U=set(v for p in pairs for v in p)
    for e in m['residual_edges']:
        hit=[g for g in gs if g&set(e)];gs=[g for g in gs if g not in hit]+[set().union(*hit)]
    print(json.dumps(dict(tid=dom['tid'],T=m['T'],domain=dom['domain_mask'],components=[dict(vertices=sorted(g),edge_count=sum(set(e)<=g for e in m['residual_edges']),boundary=sorted(g&U)) for g in sorted(gs,key=min)]),sort_keys=True))
old=next(r for r in rows if r['kind']=='maximum_T' and r['T']==[5,7,10,14,17,20,22,25,29]);cases={r['bits']:r for r in rows if r['kind']=='case' and r['tid']==old['tid']}
print(json.dumps(dict(original_nonmatroid_tid=old['tid'],costs={s:cases[s]['extra'] for s in [2,5,3,6]},baseline=old['base_tau']),sort_keys=True))
