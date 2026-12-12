from pathlib import Path
from hashlib import sha256
import json
R=Path.cwd();P=R/'audits/phase28-rs0003-type10-triples/next-type10-quadruples-inputs.json';assert sha256(P.read_bytes().replace(b'\r\n',b'\n')).hexdigest()=='8eeab2ee47a01ede7928fd511e9fffb40fd9cecad438fd28b11b077c740e7dd9';inp=json.loads(P.read_bytes())
for p,h in inp['sha256_lf'].items():assert sha256((R/p).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==h
src=[json.loads(s) for s in (R/'audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl').read_bytes().splitlines()];T=next(r for r in src if r['kind']=='maximum_T' and r['tid']==10);cases={r['bits']:r for r in src if r['kind']=='case' and r['tid']==10}
for d in inp['domain']['quadruples']:
    s=d['quadruple_mask'];pairs=[q['pair'] for m in T['attachment_maps'] if m['center'] in d['actual_centers'] for q in m['incident']];source=17 if s==85 else 20;prepared=set(cases[source]['residual_cover']);prepared=(prepared-{31,53})|{30,55} if s==85 else prepared;payment=10 if s==85 else 7;paid=prepared|{payment}
    assert len(prepared)==26 and all(prepared&set(e) for e in T['residual_edges']) and len(paid)==27 and all(paid&set(e) for e in T['residual_edges']+pairs)
    print(json.dumps(dict(kind='quadruple',mask=s,centers=d['actual_centers'],pairs=pairs,costs=[cases[k]['extra'] for k in d['slice_masks']],zero_masks=[k for k in d['slice_masks'] if cases[k]['extra']==0],prepared=sorted(prepared),paid=sorted(paid),equals_source=paid==set(cases[s]['residual_cover']),unhit=[e for e in pairs if not prepared&set(e)],hits=[sorted(paid&set(e)) for e in pairs])))
    candidates=[('missing-path-swap',set(cases[17]['residual_cover'])|{10}),('wrong-free-pair',(set(cases[20]['residual_cover'])-{31,53})|{30,55,10}),('z-only-source',set(cases[64]['residual_cover']))] if s==85 else [('missing-paid-point',prepared),('wrong-free-pair',set(cases[18]['residual_cover'])|{7}),('z-only-source',set(cases[64]['residual_cover']))]
    for label,C in candidates:print(json.dumps(dict(kind='failed',mask=s,label=label,unhit=[e for e in pairs if not C&set(e)])))
    for k in d['slice_masks']:print(json.dumps(dict(kind='case',mask=k,tau=cases[k]['tau'],cost=cases[k]['extra'],cover=cases[k]['residual_cover'])))
alternate=((set(cases[18]['residual_cover'])-{31,53})|{30,55,10});pairs=[q['pair'] for m in T['attachment_maps'] if m['center'] in [8,11,16,21] for q in m['incident']];assert len(alternate)==27 and all(alternate&set(e) for e in T['residual_edges']+pairs);print(json.dumps(dict(kind='alternate-upper',mask=86,cover=sorted(alternate),paid_point=10)))
