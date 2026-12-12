from pathlib import Path
from hashlib import sha256
from collections import Counter
import json
R=Path.cwd();I='audits/phase28-rs0003-extension-minima/next-repair-kernel-inputs.json'
def h(p):return sha256((R/p).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
assert h(I)=='28d04271181dcb47e210e510d8e546e301510a30e256e243584d60d7db28c5ad';inp=json.loads((R/I).read_bytes())
for p,pin in inp['sha256_lf'].items():assert h(p)==pin
inv=json.loads((R/inp['inventory_path']).read_bytes())
for p,pin in inv['sha256_lf'].items():assert h(p)==pin
r=json.loads((R/'audits/phase28-rs0003-extension-minima/repair-index.json').read_bytes())['repairs'];a=[x for x in r if x['added_selection']];j=[x for x in a if x['added_selection'].bit_count()>1]
print(json.dumps(dict(nontrivial=len(a),exchange_histogram=dict(Counter(str((len(x['residual_add']),len(x['residual_remove']))) for x in a)),selected_additions=dict(Counter(x['added_selection'].bit_count() for x in a)),first_joint=sorted(j,key=lambda x:(x['tid'],x['minimal_mask'],x['mask']))[:1]),sort_keys=True))
