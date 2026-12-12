from pathlib import Path
from hashlib import sha256
import json
R=Path.cwd();P=R/'audits/phase28-rs0003-dual-kernel/next-first-triple-inputs.json';assert sha256(P.read_bytes().replace(b'\r\n',b'\n')).hexdigest()=='ce918fac057e15c4fc703d5abf1902ec6810c138ae3b627cf9bb46317729c37c';inp=json.loads(P.read_bytes())
for p,h in inp['sha256_lf'].items():assert sha256((R/p).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==h
src=[json.loads(s) for s in (R/'audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl').read_bytes().splitlines()];T=next(r for r in src if r['kind']=='maximum_T' and r['tid']==35);cases={r['bits']:r for r in src if r['kind']=='case' and r['tid']==35};todo=set(T['vertices']);cc=[]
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
for F in [{10},{14},{7},{30,31},{9,12}]:
    V=next(V for V in cc if F<=set(V));es=[e for e in T['residual_edges'] if set(e)<=set(V) and not set(e)&F];M=packing(es);print(json.dumps(dict(forced=sorted(F),component=V,baseline=len(base&set(V)),forced_lower=len(F)+len(M),packing=M)))
pairs=[q['pair'] for m in T['attachment_maps'] if m['center'] in [11,13,21] for q in m['incident']];prepared=(set(cases[4]['residual_cover'])-{31,53})|{30,55};paid=prepared|{10};assert all(prepared&set(e) for e in T['residual_edges']) and len(prepared)==25 and all(paid&set(e) for e in T['residual_edges']+pairs)
print(json.dumps(dict(kind='prepared',baseline=sorted(prepared),paid=sorted(paid),source_paid=cases[38]['residual_cover'],unhit=[e for e in pairs if not prepared&set(e)],hits=[sorted(paid&set(e)) for e in pairs])))
for label,C in [('no-path-swap',set(cases[4]['residual_cover'])|{10}),('wrong-free-baseline',((set(cases[2]['residual_cover'])-{31,53})|{30,55,10})),('z-only-source',set(cases[32]['residual_cover']))]:print(json.dumps(dict(kind='failed',label=label,unhit=[e for e in pairs if not C&set(e)])))
for s in inp['domain']['slice_masks']:
    r=cases[s];print(json.dumps(dict(mask=s,cost=r['extra'],tau=r['tau'],credit=r['credit'],cover=r['residual_cover'])))
