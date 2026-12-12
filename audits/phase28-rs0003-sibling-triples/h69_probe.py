from pathlib import Path
from hashlib import sha256
import json
R=Path.cwd();P=R/'audits/phase28-rs0003-first-triple/next-sibling-triples-inputs.json';assert sha256(P.read_bytes().replace(b'\r\n',b'\n')).hexdigest()=='572e7d7c2ba2fb81f72951b8784365a967bf7017a4f413c5ba9ac0e73da426e0';inp=json.loads(P.read_bytes())
for p,h in inp['sha256_lf'].items():assert sha256((R/p).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==h
src=[json.loads(s) for s in (R/'audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl').read_bytes().splitlines()];T=next(r for r in src if r['kind']=='maximum_T' and r['tid']==35);cases={r['bits']:r for r in src if r['kind']=='case' and r['tid']==35}
for d in inp['domain']['siblings']:
    y=d['actual_centers'][1];b=1<<d['selected_indices'][1];s=d['triple_mask'];pairs=[q['pair'] for m in T['attachment_maps'] if m['center'] in [11,y,21] for q in m['incident']];C=set(cases[b]['residual_cover']);prepared=(C-{31,53})|{30,55};paid=prepared|{10}
    assert len(prepared)==25 and all(prepared&set(e) for e in T['residual_edges']) and all(paid&set(e) for e in T['residual_edges']+pairs)
    print(json.dumps(dict(y=y,port=d['candidate_core_port'],prepared=sorted(prepared),paid=sorted(paid),source_paid=cases[s]['residual_cover'],equal=paid==set(cases[s]['residual_cover']),hits=[sorted(paid&set(e)) for e in pairs],unhit=[e for e in pairs if not prepared&set(e)],costs=[cases[k]['extra'] for k in d['slice_masks']])))
    for label,C in [('no-path-swap',C|{10}),('wrong-free-baseline',(set(cases[2]['residual_cover'])-{31,53})|{30,55,10}),('z-only-source',set(cases[32]['residual_cover']))]:print(json.dumps(dict(y=y,label=label,unhit=[e for e in pairs if not C&set(e)])))
