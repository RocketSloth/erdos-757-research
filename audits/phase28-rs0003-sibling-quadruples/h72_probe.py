from pathlib import Path
from hashlib import sha256
import json
R=Path.cwd();P=R/'audits/phase28-rs0003-type10-quadruples/next-sibling-quadruples-inputs.json';assert sha256(P.read_bytes().replace(b'\r\n',b'\n')).hexdigest()=='ca4f9abaaa985aefd9f61066ac01cfea52efeff5749043378dbda33ae36ed301';inp=json.loads(P.read_bytes())
for p,h in inp['sha256_lf'].items():assert sha256((R/p).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==h
src=[json.loads(s) for s in (R/'audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl').read_bytes().splitlines()];T=next(r for r in src if r['kind']=='maximum_T' and r['tid']==10);cases={r['bits']:r for r in src if r['kind']=='case' and r['tid']==10}
for d in inp['domain']['quadruples']:
    s=d['quadruple_mask'];pairs=[q['pair'] for m in T['attachment_maps'] if m['center'] in d['actual_centers'] for q in m['incident']];source=24 if s==90 else 33;prepared=set(cases[source]['residual_cover']);prepared=prepared if s==90 else (prepared-{31,53})|{30,55};payment=7 if s==90 else 10;paid=prepared|{payment}
    assert len(prepared)==26 and all(prepared&set(e) for e in T['residual_edges']) and len(paid)==27 and all(paid&set(e) for e in T['residual_edges']+pairs)
    print(json.dumps(dict(kind='quadruple',mask=s,centers=d['actual_centers'],pairs=pairs,costs=[cases[k]['extra'] for k in d['slice_masks']],zero_masks=[k for k in d['slice_masks'] if cases[k]['extra']==0],prepared=sorted(prepared),paid=sorted(paid),equals_source=paid==set(cases[s]['residual_cover']),unhit=[e for e in pairs if not prepared&set(e)],hits=[sorted(paid&set(e)) for e in pairs])))
    candidates=[('missing-paid-point',prepared),('wrong-free-pair',set(cases[18]['residual_cover'])|{7}),('z-only-source',set(cases[64]['residual_cover']))] if s==90 else [('missing-path-swap',set(cases[33]['residual_cover'])|{10}),('wrong-free-pair',(set(cases[36]['residual_cover'])-{31,53})|{30,55,10}),('z-only-source',set(cases[64]['residual_cover']))]
    for label,C in candidates:print(json.dumps(dict(kind='failed',mask=s,label=label,unhit=[e for e in pairs if not C&set(e)])))
    if s==90:
        C=(set(cases[18]['residual_cover'])-{31,53})|{30,55,10};failed=[e for e in pairs if not C&set(e)];assert failed==[[12,14]];print(json.dumps(dict(kind='failed-transport',source_mask=86,target_mask=90,cover=sorted(C),unhit=failed)))
