from pathlib import Path
from hashlib import sha256
from itertools import combinations
import json
R=Path.cwd();P=R/'audits/phase28-rs0003-cover-mechanism/next-shared-payment-inputs.json';assert sha256(P.read_bytes().replace(b'\r\n',b'\n')).hexdigest()=='b6cfcf679268793c21cf6fe39774b3efd4f62176e5bab5c091437e62391da49c';inp=json.loads(P.read_bytes())
for p,h in inp['sha256_lf'].items():assert sha256((R/p).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==h
src=[json.loads(s) for s in (R/'audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl').read_bytes().splitlines()];T=next(r for r in src if r['kind']=='maximum_T' and r['tid']==14);cases={r['bits']:r for r in src if r['kind']=='case' and r['tid']==14};todo=set(T['vertices']);cc=[]
while todo:
    C={min(todo)}
    while True:
        D=C|set().union(*(set(e) for e in T['residual_edges'] if set(e)&C))
        if D==C:break
        C=D
    todo-=C;cc.append(sorted(C))
def minimum(V,E):
    for k in range(len(V)+1):
        covers=[list(C) for C in combinations(V,k) if all(set(C)&set(e) for e in E)]
        if covers:return k,covers
for C in cc:
    E=[e for e in T['residual_edges'] if set(e)<=set(C)];k,c=minimum(C,E);print(json.dumps(dict(kind='component',vertices=C,edges=E,tau=k,covers=c)))
print(json.dumps(dict(kind='attachments',T=T['T'],baseline=T['base_tau'],maps=T['attachment_maps'])))
for s in inp['domain']['slice_masks']:
    r=cases[s];print(json.dumps(dict(kind='cover',bits=s,cost=r['extra'],tau=r['tau'],credit=r['credit'],residual_cover=r['residual_cover'],full_cover=r['full_cover'],parts=[sorted(set(r['residual_cover'])&set(C)) for C in cc])))
