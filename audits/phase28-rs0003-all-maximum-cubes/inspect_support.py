"""Ancillary exact connectivity/cut inspection;not a cover or universal proof."""
from pathlib import Path
from hashlib import sha256
import json
ROOT=Path(__file__).resolve().parents[2]
p=ROOT/'audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';assert sha256(p.read_bytes().replace(b'\r\n',b'\n')).hexdigest()=='71c0478ccd37eaee40bc537465ef6d59baf4df5ef6917f58493609efcb69f4be';a=list(map(json.loads,p.read_bytes().splitlines()));rows=[];saved=None
def count(adj,ban=None):
    todo=set(adj)-({ban} if ban is not None else set());parts=0
    while todo:
        seen={min(todo)};front=list(seen)
        while front:
            v=front.pop();new=(adj[v]-({ban} if ban is not None else set()))-seen;seen|=new;front.extend(new)
        todo-=seen;parts+=1
    return parts
for t in (r for r in a if r['kind']=='maximum_T'):
    es=t['residual_edges']+[d['pair'] for m in t['attachment_maps'] for d in m['incident']];adj={v:set() for v in t['vertices']}
    for e in es:
        for v in e:adj[v].update(set(e)-{v})
    n=count(adj);assert n==1;rows.append(dict(tid=t['tid'],potential_constraint_components=n))
    if t['T']==[5,7,10,14,17,20,22,25,29]:saved=dict(tid=t['tid'],T=t['T'],articulation_points=[v for v in adj if count(adj,v)>1])
assert len(rows)==45 and saved and len(saved['articulation_points'])==37
print(json.dumps(dict(maximum_sets=rows,saved_T_cuts=saved,scope='ancillary finite inspection;all-demand connected-component factorization is trivial on this host;cut profiles are prospective'),sort_keys=True))
