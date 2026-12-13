from pathlib import Path
from hashlib import sha256
from functools import lru_cache
from itertools import combinations
import json
R=Path(r'C:\Users\bkbwa\.codex\worktrees\phase28-dual-kernel\erdos-757-research')
def h(p):return sha256((R/p).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
p='audits/phase28-rs0003-budget-convolution/next-arithmetic-gluing-inputs.json';assert h(p)=='615f31ab8f41e77d73663ec4f953acfb696b3e4bfa133cceeb74b17814b60f20';x=json.loads((R/p).read_bytes());assert len(x['sha256_lf'])==10
for p,pin in x['sha256_lf'].items():assert h(p)==pin,p
inv=json.loads((R/x['inventory_path']).read_bytes());assert len(inv['sha256_lf'])==34
for p,pin in inv['sha256_lf'].items():assert h(p)==pin,p
first=json.loads((R/'audits/phase28-rs0003-budget-convolution/certificates.jsonl').read_bytes().splitlines()[0]);c=first['copies'][0];V=c['vertices'];E=c['edges'];eligible=[v for v in V if sum(v in e for e in E)==3];adj={v:sum(1<<u for u in eligible if u!=v and any(v in e and u in e for e in E)) for v in eligible}
@lru_cache(None)
def alpha(mask):
    assert alpha.cache_info().currsize<500000
    if not mask:return 0
    v=max((v for v in eligible if mask>>v&1),key=lambda v:(adj[v]&mask).bit_count());return max(alpha(mask&~(1<<v)),1+alpha(mask&~((1<<v)|adj[v])))
maximum=alpha(sum(1<<v for v in eligible));fail=[];calls=0
for u,v in combinations(V,2):
    blocked={u,v};owner={}
    def augment(i,seen):
        global calls
        calls+=1;assert calls<2000000
        for w in E[i]:
            if w in blocked or w in seen:continue
            seen.add(w)
            if w not in owner or augment(owner[w],seen):owner[w]=i;return True
        return False
    if not all(augment(i,set()) for i in range(len(E))):fail.append([u,v]);break
print(json.dumps(dict(eligible=len(eligible),one_copy_maximum=maximum,MIS_states=alpha.cache_info().currsize,hereditary_matching_failures=fail,matching_augment_calls=calls,pair_cases_checked=4950 if not fail else None),sort_keys=True))
