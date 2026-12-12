from pathlib import Path
from hashlib import sha256
import json
R=Path.cwd();P=R/'audits/phase28-rs0003-sibling-triples/next-type10-triples-inputs.json';assert sha256(P.read_bytes().replace(b'\r\n',b'\n')).hexdigest()=='45496b7311495f73d4ddd366d9a781d63909a621d3bd9fe7db636a19f8618ec5';inp=json.loads(P.read_bytes())
for p,h in inp['sha256_lf'].items():assert sha256((R/p).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==h
src=[json.loads(s) for s in (R/'audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl').read_bytes().splitlines()];T=next(r for r in src if r['kind']=='maximum_T' and r['tid']==10);cases={r['bits']:r for r in src if r['kind']=='case' and r['tid']==10};todo=set(T['vertices']);cc=[]
while todo:
    C={min(todo)}
    while True:
        D=C|set().union(*(set(e) for e in T['residual_edges'] if C&set(e)))
        if C==D:break
        C=D
    todo-=C;cc.append(sorted(C))
def packing(E):
    best=[]
    for s in range(1<<len(E)):
        chosen=[e for i,e in enumerate(E) if s>>i&1]
        if len(chosen)>len(best) and sum(map(len,chosen))==len(set().union(*map(set,chosen))):best=chosen
    return best
base=set(cases[0]['residual_cover'])
for V in cc:
    es=[e for e in T['residual_edges'] if set(e)<=set(V)];print(json.dumps(dict(kind='component',V=V,E=es,tau=len(base&set(V)),cover=sorted(base&set(V)),packing=packing(es))))
for d in inp['domain']['triples']:
    s=d['triple_mask'];pairs=[q['pair'] for m in T['attachment_maps'] if m['center'] in d['actual_centers'] for q in m['incident']];print(json.dumps(dict(kind='triple',mask=s,centers=d['actual_centers'],pairs=pairs,costs=[cases[k]['extra'] for k in d['slice_masks']])))
    for k in d['slice_masks']:
        C=set(cases[k]['residual_cover']);print(json.dumps(dict(kind='case',mask=k,tau=cases[k]['tau'],cost=cases[k]['extra'],cover=sorted(C),unhit=[e for e in pairs if not C&set(e)])))
