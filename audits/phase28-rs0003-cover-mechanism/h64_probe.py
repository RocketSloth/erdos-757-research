from pathlib import Path
from hashlib import sha256
import json
R=Path.cwd();P=R/'audits/phase28-rs0003-paid-factors/next-cover-mechanism-inputs.json';assert sha256(P.read_bytes().replace(b'\r\n',b'\n')).hexdigest()=='455e72f95bc38233300d4bd1d51435a858a16408b4f7ff890ffe09dbfaad6509';inp=json.loads(P.read_bytes())
for p,h in inp['sha256_lf'].items():assert sha256((R/p).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==h
src=[json.loads(s) for s in (R/'audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl').read_bytes().splitlines()];pf=[json.loads(s) for s in (R/'audits/phase28-rs0003-paid-factors/certificates.jsonl').read_bytes().splitlines()];Ts={r['tid']:r for r in src if r['kind']=='maximum_T'};cases={(r['tid'],r['bits']):r for r in src if r['kind']=='case'};reps={r['tid']:r for r in pf if r['kind']=='representative'}
def say(**r):print(json.dumps(r,sort_keys=True))
def components(vertices,edges):
    todo=set(vertices);answer=[]
    while todo:
        seen={min(todo)};changed=True
        while changed:
            more=set().union(*(set(e) for e in edges if set(e)&seen));changed=not more<=seen;seen|=more
        todo-=seen;answer.append(sorted(seen))
    return answer
for t in [0,10,14,35,39]:
    T=Ts[t];cc=components(T['vertices'],T['residual_edges']);say(kind='components',tid=t,T=T['T'],baseline=T['base_tau'],components=[dict(vertices=C,edges=[e for e in T['residual_edges'] if set(e)<=set(C)]) for C in cc if len(C)>1],isolates=[C[0] for C in cc if len(C)==1],attachments=T['attachment_maps'])
t=0;T=Ts[t];say(kind='type0',relevant=reps[t]['witnesses']['disappearance'])
for s in range(16):
    r=cases[t,s];say(kind='cover',bits=s,cost=r['extra'],tau=r['tau'],credit=r['credit'],residual_cover=r['residual_cover'],full_cover=r['full_cover'])
for t,r in reps.items():
    for m in r['minimal_coalitions']:say(kind='minimal',tid=t,coalition=m)
