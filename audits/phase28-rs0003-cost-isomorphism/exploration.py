from pathlib import Path
from hashlib import sha256
from collections import Counter
from itertools import combinations
import json
R=Path.cwd();p=R/'audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';assert sha256(p.read_bytes().replace(b'\r\n',b'\n')).hexdigest()=='71c0478ccd37eaee40bc537465ef6d59baf4df5ef6917f58493609efcb69f4be';src=[json.loads(s) for s in p.read_bytes().splitlines()];summaries={r['tid']:r for r in src if r['kind']=='T_summary'};representatives=[0,4,5,9,10,14,15,19,20,21,28,29,30,34,35,39,40,44];costs={t:summaries[t]['costs'] for t in representatives}
def hist(f):return tuple(sorted(Counter((s.bit_count(),c) for s,c in enumerate(f)).items()))
def profile(f,v):return tuple(sorted(Counter((s.bit_count(),c) for s,c in enumerate(f) if s>>v&1).items()))
histograms={t:hist(f) for t,f in costs.items()};groups={h:[t for t in costs if histograms[t]==h] for h in set(histograms.values())};print(json.dumps(dict(histogram_classes=sorted(groups.values()))))
for a,b in combinations(representatives,2):
    if histograms[a]!=histograms[b]:continue
    f,g=costs[a],costs[b];domains=[[v for v in range(9) if profile(f,u)==profile(g,v)] for u in range(9)];nodes=0;leaves=0
    def search(p,images,used):
        global nodes,leaves
        nodes+=1
        if len(p)==9:leaves+=1;return p
        u=len(p)
        for v in domains[u]:
            if v in used:continue
            new=[s|(1<<v) for s in images]
            if all(f[(1<<u)+i]==g[s] for i,s in enumerate(new)):
                answer=search(p+[v],images+new,used|{v})
                if answer is not None:return answer
        return None
    answer=search([],[0],set());print(json.dumps(dict(left=a,right=b,domains=domains,map=answer,nodes=nodes,complete_solutions_seen=leaves)))
