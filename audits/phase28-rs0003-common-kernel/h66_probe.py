from pathlib import Path
from hashlib import sha256
import json
R=Path.cwd();P=R/'audits/phase28-rs0003-shared-payment-corrected/next-common-kernel-inputs.json';assert sha256(P.read_bytes().replace(b'\r\n',b'\n')).hexdigest()=='8e248484e1fc68ef7758a6d134b3d91b18b752281224adf2e7c784ba29e83827';inp=json.loads(P.read_bytes())
for p,h in inp['sha256_lf'].items():assert sha256((R/p).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==h
src=[json.loads(s) for s in (R/'audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl').read_bytes().splitlines()];ts={r['tid']:r for r in src if r['kind']=='maximum_T'};cases={(r['tid'],r['bits']):r for r in src if r['kind']=='case'}
def packing(E):
    best=[]
    for s in range(1<<len(E)):
        chosen=[e for i,e in enumerate(E) if s>>i&1]
        if len(chosen)>len(best) and sum(map(len,chosen))==len(set().union(*map(set,chosen))):best=chosen
    return best
for model in inp['domain']['models']:
    t=model['tid'];r=ts[t];todo=set(r['vertices']);cc=[]
    while todo:
        C={min(todo)}
        while True:
            D=C|set().union(*(set(e) for e in r['residual_edges'] if set(e)&C))
            if D==C:break
            C=D
        todo-=C;cc.append(sorted(C))
    base=set(cases[t,0]['residual_cover']);pair=set(cases[t,model['pair_mask']]['residual_cover']);summary=[]
    for j,C in enumerate(cc):
        E=[e for e in r['residual_edges'] if set(e)<=set(C)];M=packing(E);assert len(M)==len(base&set(C));summary.append(dict(vertices=C,tau=len(M),pair_extra=len(pair&set(C))-len(M)))
    for F in [{6},{7},{10},{30,31}]:
        C=next(C for C in cc if F<=set(C));E=[e for e in r['residual_edges'] if set(e)<=set(C) and not set(e)&F];M=packing(E);print(json.dumps(dict(tid=t,forced=sorted(F),component=C,baseline=len(base&set(C)),packing=M,forced_lower=len(F)+len(M))))
    print(json.dumps(dict(kind='model',tid=t,T=r['T'],baseline=r['base_tau'],largest_component=max(map(len,cc)),components=summary,paid_pair_cover=sorted(pair),costs=[cases[t,s]['extra'] for s in model['slice_masks']],single_covers=[cases[t,s]['residual_cover'] for s in model['slice_masks']])))
