from pathlib import Path
from hashlib import sha256
import json,runpy
R=Path.cwd();P=R/'audits/phase28-rs0003-common-kernel/next-dual-kernel-inputs.json';assert sha256(P.read_bytes().replace(b'\r\n',b'\n')).hexdigest()=='9029680a9d0819356c61a4bca1bebf26461358239046ffec85e69c12c0d8a599';inp=json.loads(P.read_bytes())
for p,h in inp['sha256_lf'].items():assert sha256((R/p).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==h
math=runpy.run_path(str(R/'scripts/construct_rs0003_common_kernel.py'));components,packing=math['components'],math['packing'];src=[json.loads(s) for s in (R/'audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl').read_bytes().splitlines()];ts={r['tid']:r for r in src if r['kind']=='maximum_T'};cases={(r['tid'],r['bits']):r for r in src if r['kind']=='case'}
for model in inp['domain']['models']:
    t=model['tid'];T=ts[t];cc=components(T['vertices'],T['residual_edges']);base=set(cases[t,0]['residual_cover']);M=(base-{31,53})|{30,55};paid=M|{10};pairs=[q['pair'] for m in T['attachment_maps'] if m['center'] in [11,21] for q in m['incident']];assert len(M)==T['base_tau'] and all(M&set(e) for e in T['residual_edges']) and all(paid&set(e) for e in T['residual_edges']+pairs)
    for F in [{9},{10},{7},{30,31}]:
        V=next(V for V in cc if F<=set(V));es=[e for e in T['residual_edges'] if set(e)<=set(V) and not set(e)&F];pack=packing(es);print(json.dumps(dict(tid=t,forced=sorted(F),component=V,baseline=len(base&set(V)),forced_lower=len(F)+len(pack),packing=pack)))
    print(json.dumps(dict(tid=t,T=T['T'],baseline=T['base_tau'],prepared_minimum=sorted(M),paid_cover=sorted(paid),actual_source_pair=cases[t,model['pair_mask']]['residual_cover'],unhit=[e for e in pairs if not M&set(e)],hits=[sorted(paid&set(e)) for e in pairs],cases=[dict(mask=s,cost=cases[t,s]['extra'],cover=cases[t,s]['residual_cover']) for s in model['slice_masks']])))
