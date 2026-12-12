from pathlib import Path
from hashlib import sha256
import json
R=Path.cwd();P=R/'audits/phase28-rs0003-sibling-quadruples/next-final-quadruples-inputs.json';assert sha256(P.read_bytes().replace(b'\r\n',b'\n')).hexdigest()=='959649a05c729df5fdd167510c230e6337d956540bcb128d4d79442a00fc07c4';inp=json.loads(P.read_bytes())
for p,h in inp['sha256_lf'].items():assert sha256((R/p).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==h
src=[json.loads(s) for s in (R/'audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl').read_bytes().splitlines()];T=next(r for r in src if r['kind']=='maximum_T' and r['tid']==10);cases={r['bits']:r for r in src if r['kind']=='case' and r['tid']==10};alternate=(set(cases[34]['residual_cover'])-{31,53})|{30,55,10}
for d in inp['domain']['quadruples']:
    s=d['quadruple_mask'];pairs=[q['pair'] for m in T['attachment_maps'] if m['center'] in d['actual_centers'] for q in m['incident']];source=36 if s==102 else 40;prepared=set(cases[source]['residual_cover']);paid=prepared|{7}
    assert len(prepared)==26 and all(prepared&set(e) for e in T['residual_edges']) and len(paid)==27 and all(paid&set(e) for e in T['residual_edges']+pairs)
    print(json.dumps(dict(kind='quadruple',mask=s,centers=d['actual_centers'],pairs=pairs,costs=[cases[k]['extra'] for k in d['slice_masks']],zero_masks=[k for k in d['slice_masks'] if cases[k]['extra']==0],prepared=sorted(prepared),paid=sorted(paid),equals_source=paid==set(cases[s]['residual_cover']),unhit=[e for e in pairs if not prepared&set(e)],hits=[sorted(paid&set(e)) for e in pairs])))
    for label,C in [('missing-paid-point',prepared),('wrong-free-pair',set(cases[34]['residual_cover'])|{7}),('z-only-source',set(cases[64]['residual_cover']))]:print(json.dumps(dict(kind='failed',mask=s,label=label,unhit=[e for e in pairs if not C&set(e)])))
    failed=[e for e in pairs if not alternate&set(e)];assert len(alternate)==27 and all(alternate&set(e) for e in T['residual_edges']) and failed==([] if s==102 else [[12,14]]);print(json.dumps(dict(kind='alternate',mask=s,cover=sorted(alternate),paid_point=10,unhit=failed)))
