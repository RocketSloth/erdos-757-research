import hashlib
import json
from pathlib import Path
import runpy
root=Path(__file__).resolve().parents[1]
for p,d in {
 'scripts/verify_rs0004_ext14.py':'30d3e7eb0d76004fd9deb9ba7a38d21fc2ffe216d02cfaf8c678f4a435727f37',
 'scripts/audit_rs0002_core8.py':'7639cbeb4b9cb4b1af597d42eef328eded7537e760eb9e2b11b713b56eb26d3c',
 'audits/phase28-rs0004/rank2.jsonl':'0155c8d33cf558657f315e96b21f5afe601af4274560169d1c48681ef4a8f74a',
}.items():assert hashlib.sha256((root/p).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==d,p
solver=runpy.run_path(str(root/'scripts/verify_rs0004_ext14.py'))
table=json.loads((root/'audits/phase28-rs0004/rank2.jsonl').read_text().splitlines()[0])
tree=((0,1,2),(3,4,5),(6,7,8),(9,10,11),(12,13,14),(0,3,6),(1,9,12))
row=table['rows'][152]
assert row['arithmetic']['status']=='undecided'
star=tuple(tuple(sorted((a-14,b-14,15))) for a,b in row['pairs'])
result=solver['arithmetic'](((15,tree),),tree,star,16,4096)
print(json.dumps({'row':152,'local_arithmetic':result},sort_keys=True),flush=True)
if result['status']=='integer':
    ext=solver['EXT']
    edges=ext+tuple(tuple(v+14 for v in e) for e in tree+star)
    mid=solver['viable'](14,ext)[0]+tuple(v+14 for v in result['mid'])
    full=solver['kernel_solver']()['realize'](30,edges,[mid])
    print(json.dumps({'full_arithmetic':full},sort_keys=True),flush=True)
