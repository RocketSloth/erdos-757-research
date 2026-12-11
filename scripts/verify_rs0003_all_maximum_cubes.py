#!/usr/bin/env python3
"""Independent vertex include/exclude optimization with singleton propagation."""
from pathlib import Path
from functools import cache
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_all_maximum_cubes.py'
CERT='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';CERT_PIN='71c0478ccd37eaee40bc537465ef6d59baf4df5ef6917f58493609efcb69f4be';SOURCE='audits/phase28-rs0003-all-private-edges/certificates.jsonl';GATE='audits/phase28-rs0003-all-maximum-cubes/geometry-replay-manifest.json';GATE_PIN='061cbd2c33ddbeb4692d12da1c7efd842a09cbc346fee50b80bf439b18bfa3dc'
def say(**r):print(json.dumps(r,sort_keys=True))
def clean(edges):
    unique={tuple(sorted(set(e))) for e in edges};return tuple(sorted(e for e in unique if not any(set(f)<set(e) for f in unique)))
def components(edges):
    owner={v:{i for i,e in enumerate(edges) if v in e} for e in edges for v in e};todo=set(range(len(edges)));out=[]
    while todo:
        start=min(todo);indices={start};front=[start]
        while front:
            i=front.pop()
            for v in edges[i]:
                for j in owner[v]-indices:indices.add(j);front.append(j)
        todo-=indices;out.append(tuple(edges[i] for i in sorted(indices)))
    return out
@cache
def optimum(edges):
    if not edges:return 0
    if () in edges:return 102
    units=[e[0] for e in edges if len(e)==1]
    if units:
        F=set(units);return len(F)+optimum(clean(e for e in edges if not set(e)&F))
    pp=components(edges)
    if len(pp)>1:return sum(optimum(p) for p in pp)
    freq=Counter(v for e in edges for v in e);v=min(freq,key=lambda w:(-freq[w],w));included=1+optimum(clean(e for e in edges if v not in e));excluded=optimum(clean(tuple(w for w in e if w!=v) for e in edges));return min(included,excluded)
from hashlib import sha256
from itertools import product
def maximum_selections(edges):
    degree=Counter(v for e in edges for v in e);D=sorted(v for v,n in degree.items() if n==3);adj={v:{w for w in D if w!=v and any(v in e and w in e for e in edges)} for v in D};todo=set(D);choices=[];rank=states=0
    while todo:
        seen={min(todo)};front=list(seen)
        while front:
            v=front.pop();new=adj[v]-seen;seen|=new;front.extend(new)
        todo-=seen;vs=sorted(seen);aa=[sum(1<<j for j,w in enumerate(vs) if w in adj[v]) for v in vs];valid=[False]*(1<<len(vs));valid[0]=True;best=0;rows=[];states+=len(valid)
        for s in range(1,len(valid)):
            b=s&-s;i=b.bit_length()-1;r=s^b;valid[s]=valid[r] and not aa[i]&r
            if valid[s]:best=max(best,s.bit_count())
        rows=[tuple(v for j,v in enumerate(vs) if s>>j&1) for s,ok in enumerate(valid) if ok and s.bit_count()==best];rank+=best;choices.append(rows)
    return D,rank,sorted(tuple(sorted(v for part in row for v in part)) for row in product(*choices)),states
def emit():
    data=list(map(json.loads,(ROOT/CERT).read_bytes().splitlines()));setup=data[0];summary=data[-1];src=list(map(json.loads,(ROOT/SOURCE).read_bytes().splitlines()));g=next(r for r in src if r['kind']=='arithmetic_witness');edges=g['edges'];D,alpha,Ts,states=maximum_selections(edges);old={tuple(r['T']):r['source_choice'] for r in src if r['kind']=='case' and r['index']==1};assert D==setup['degree3'] and alpha==setup['maximum_degree3']==9 and Ts==list(map(tuple,setup['maximum_sets'])) and len(Ts)==45 and set(Ts)==set(old) and setup['full_edges']==edges
    trows={r['tid']:r for r in data if r['kind']=='maximum_T'};cases={};summaries={r['tid']:r for r in data if r['kind']=='T_summary'}
    for r in data:
        if r['kind']=='case':assert (r['tid'],r['bits']) not in cases;cases[r['tid'],r['bits']]=r
    assert set(trows)==set(summaries)==set(range(45)) and set(cases)=={(t,s) for t in range(45) for s in range(512)}
    baseline_hist=Counter();credit_hist=Counter();total_hist=Counter();minhist=Counter();zero_hist=Counter();maximizer_hist=Counter();nonmatroid=superadd=recovered=0;signatures=set();prior=list(map(json.loads,(ROOT/'audits/phase28-rs0003-nine-center-cube/certificates.jsonl').read_bytes().splitlines()))[1:-1]
    for tid,T in enumerate(Ts):
        q=trows[tid];TT=set(T);vs=set(range(101))-TT;res=[e for e in edges if not set(e)&TT];maps=[dict(center=t,incident=[dict(edge_index=i,edge=e,pair=sorted(v for v in e if v!=t)) for i,e in enumerate(edges) if t in e]) for t in T];base=optimum(clean(res));assert q['T']==list(T) and q['source_choice']==old[T] and q['vertices']==sorted(vs) and q['residual_edges']==res and q['attachment_maps']==maps and q['base_tau']==base
        costs=[];hist=Counter();credits=Counter()
        for s in range(512):
            r=cases[tid,s];S={t for j,t in enumerate(T) if s>>j&1};constraints=clean(res+[d['pair'] for m in maps if m['center'] in S for d in m['incident']]);minimum=optimum(constraints);C=r['residual_cover'];extra=minimum-base;credit=len(S)-extra;full=set(C)|(TT-S)
            assert len(C)==len(set(C))==minimum==r['tau'] and set(C)<=vs and all(set(e)&set(C) for e in constraints) and r['extra']==extra and r['credit']==credit and r['full_cover']==sorted(full) and len(full)==9-len(S)+minimum and all(set(e)&full for e in edges)
            ints=sorted(sum(1<<v for v in e) for e in constraints);digest=sha256((json.dumps(ints,separators=(',',':'))+'\n').encode()).hexdigest();assert digest==r['constraints_sha256_lf'];costs.append(extra);hist[len(S),extra]+=1;credits[credit]+=1
            if list(T)==g['T']:assert (r['tau'],extra,credit)==(prior[s]['tau'],prior[s]['extra'],prior[s]['credit']);recovered+=1
        ss=summaries[tid];zz={s for s,e in enumerate(costs) if not e};minimal=[s for s,e in enumerate(costs) if e and all(costs[s^(1<<j)]==0 for j in range(9) if s>>j&1)];bases=[s for s in sorted(zz) if not any(s!=q and s&q==s for q in zz)];maximum=max(credits);maximizers=[s for s,e in enumerate(costs) if s.bit_count()-e==maximum];supra=sum(costs[s]>sum(costs[1<<j] for j in range(9) if s>>j&1) for s in range(512))
        assert ss['costs']==costs and ss['zero_masks']==sorted(zz) and ss['minimal_costly_masks']==minimal and ss['maximal_zero_masks']==bases and ss['maximizer_masks']==maximizers and ss['k']==maximum==9-(31-base) and min(9-s.bit_count()+base+e for s,e in enumerate(costs))==31 and ss['credit_histogram']=={str(k):v for k,v in credits.items()} and ss['cost_histogram']=={str(k):v for k,v in hist.items()} and ss['superadditive_to_singletons']==supra
        bad=ss['exchange_counterexample'];allbad=[(I,J) for I in sorted(zz) for J in sorted(zz) if I.bit_count()<J.bit_count() and not any(I|(1<<j) in zz for j in range(9) if J>>j&1 and not I>>j&1)]
        if bad:
            assert allbad and (bad['I'],bad['J'])==allbad[0] and bad['extensions']==[bad['I']|(1<<j) for j in range(9) if bad['J']>>j&1 and not bad['I']>>j&1] and all(costs[s]>0 for s in bad['extensions'])
        else:assert not allbad
        assert all(costs[s]<=costs[s|(1<<j)] for s in range(512) for j in range(9) if not s>>j&1)
        baseline_hist[base]+=1;credit_hist.update(credits);total_hist.update(hist);minhist.update(s.bit_count() for s in minimal);zero_hist[len(zz)]+=1;maximizer_hist[len(maximizers)]+=1;nonmatroid+=bool(bad);superadd+=supra;signatures.add(tuple(costs));say(kind='maximum_T_checked',tid=tid,T=T,base_tau=base,k=maximum,exact_minima=512,zero_subsets=len(zz),maximizers=len(maximizers),exchange_failure=bool(bad))
    for key,value in [('baseline_histogram',baseline_hist),('credit_histogram',credit_hist),('minimal_costly_histogram',minhist),('zero_family_size_histogram',zero_hist),('maximizer_count_histogram',maximizer_hist)]:assert summary[key]=={str(k):v for k,v in value.items()}
    assert summary['cost_histogram']=={str(k):v for k,v in total_hist.items()} and summary['nonmatroid_T']==nonmatroid and summary['superadditive_cases']==superadd and summary['ordered_cost_signatures']==len(signatures) and recovered==512 and g['tauH']==31 and g['W']==2821 and g['ledger']==5642
    say(kind='summary',maximum_T_sets=45,cases=23040,independent_set_subset_states=states,vertex_branch_states=optimum.cache_info().currsize,recovered_saved_cases=recovered,baseline_histogram=dict(baseline_hist),credit_histogram=dict(credit_hist),minimal_costly_histogram=dict(minhist),zero_family_size_histogram=dict(zero_hist),maximizer_count_histogram=dict(maximizer_hist),nonmatroid_T=nonmatroid,superadditive_cases=superadd,ordered_cost_signatures=len(signatures),full_tau=31,maximum_degree3=9,W=2821,full_ledger=5642,scope='independent component subset enumeration and vertex-branch cover minima;complete finite one-host all-T evidence,not universal recovery/human/formal certification')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_all_maximum_cubes_io.py'))['run'](SELF,emit,{CERT:CERT_PIN,GATE:GATE_PIN},'independent')
