from pathlib import Path
from hashlib import sha256
from itertools import combinations
import json
R=Path.cwd();P=R/'audits/phase28-rs0003-paid-factors/next-cover-mechanism-inputs.json';assert sha256(P.read_bytes().replace(b'\r\n',b'\n')).hexdigest()=='455e72f95bc38233300d4bd1d51435a858a16408b4f7ff890ffe09dbfaad6509';inp=json.loads(P.read_bytes())
for p,h in inp['sha256_lf'].items():assert sha256((R/p).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==h
src=[json.loads(s) for s in (R/'audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl').read_bytes().splitlines()];T=next(r for r in src if r['kind']=='maximum_T' and r['tid']==0)
todo=set(T['vertices']);components=[]
while todo:
    C={min(todo)}
    while True:
        D=C|set().union(*(set(e) for e in T['residual_edges'] if set(e)&C))
        if D==C:break
        C=D
    todo-=C;components.append(sorted(C))
def minimum(V,E):
    for k in range(len(V)+1):
        covers=[list(C) for C in combinations(V,k) if all(set(C)&set(e) for e in E)]
        if covers:return k,covers
for C in components:
    edges=[e for e in T['residual_edges'] if set(e)<=set(C)];k,cc=minimum(C,edges);print(json.dumps(dict(vertices=C,tau=k,min_covers=cc)))
A=components[0];D=next(C for C in components if 8 in C);U=sorted(set(A+D+[5]));edges=[e for e in T['residual_edges'] if set(e)<=set(U)]+[[3,5],[6,8]];k,c=minimum(U,edges);print(json.dumps(dict(kind='disjoint_region',vertices=U,tau=k,first=c[0],all_count=len(c))))
