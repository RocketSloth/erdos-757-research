#!/usr/bin/env python3
"""Exact grouped-center covers by edge branching and disjoint components."""
from pathlib import Path
from functools import cache
from collections import Counter
from hashlib import sha256
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_all_maximum_cubes.py'
SOURCE='audits/phase28-rs0003-all-private-edges/certificates.jsonl';GATE='audits/phase28-rs0003-all-maximum-cubes/geometry-replay-manifest.json';GATE_PIN='061cbd2c33ddbeb4692d12da1c7efd842a09cbc346fee50b80bf439b18bfa3dc'
def say(**r):print(json.dumps(r,sort_keys=True))
def mask(vs):return sum(1<<v for v in set(vs))
def normal(es):
    out=[]
    for e in sorted(set(es),key=lambda e:(e.bit_count(),e)):
        if not any(e&f==f for f in out):out.append(e)
    return tuple(sorted(out))
def parts(es):
    todo=list(es);out=[]
    while todo:
        current=[todo.pop()];union=current[0];changed=True
        while changed:
            changed=False
            for e in todo[:]:
                if e&union:current.append(e);union|=e;todo.remove(e);changed=True
        out.append(tuple(sorted(current)))
    return out
@cache
def cover(es):
    if not es:return 0
    pp=parts(es)
    if len(pp)>1:
        C=0
        for p in pp:C|=cover(p)
        return C
    deg=Counter(v for e in es for v in range(101) if e>>v&1);edge=min(es,key=lambda e:(e.bit_count(),-sum(deg[v] for v in range(101) if e>>v&1),e));out=[]
    while edge:
        b=edge&-edge;edge-=b;out.append(b|cover(normal(e for e in es if not e&b)))
    return min(out,key=lambda C:(C.bit_count(),C))
@cache
def independent_sets(s,adj):
    if not s:return 0,(0,)
    b=s&-s;i=b.bit_length()-1;na,A=independent_sets(s^b,adj);nb,B=independent_sets((s^b)&~adj[i],adj);nb+=1;B=tuple(t|b for t in B)
    if na>nb:return na,A
    if nb>na:return nb,B
    return na,tuple(sorted(A+B))
def emit():
    gate=json.loads((ROOT/GATE).read_bytes());assert gate['exit']==0 and gate['stderr']['lf']==sha256(b'').hexdigest();assert sha256((ROOT/'audits/phase28-rs0003-all-maximum-cubes/geometry-replay-stdout.log').read_bytes().replace(b'\r\n',b'\n')).hexdigest()==gate['stdout']['lf']
    src=list(map(json.loads,(ROOT/SOURCE).read_bytes().splitlines()));g=next(r for r in src if r['kind']=='arithmetic_witness');edges=g['edges'];degrees=Counter(v for e in edges for v in e);D=sorted(v for v,n in degrees.items() if n==3);adj=tuple(sum(1<<j for j,w in enumerate(D) if v!=w and any(v in e and w in e for e in edges)) for v in D);alpha,mm=independent_sets((1<<len(D))-1,adj);Ts=sorted(tuple(v for j,v in enumerate(D) if s>>j&1) for s in mm);old={tuple(r['T']):r['source_choice'] for r in src if r['kind']=='case' and r['index']==1};assert alpha==9 and len(Ts)==45 and set(Ts)==set(old)
    prior=list(map(json.loads,(ROOT/'audits/phase28-rs0003-nine-center-cube/certificates.jsonl').read_bytes().splitlines()));saved=prior[1:-1];assert g['n']==101 and g['m']==61 and g['source_chart']==242 and g['tauH']==31
    say(kind='setup',source=SOURCE,index=1,injection=g['injection'],chart=242,full_edges=edges,coordinate_sha256_lf=g['coordinate_sha256_lf'],degree3=D,degree3_adjacency=adj,maximum_degree3=alpha,maximum_sets=Ts,independent_set_dp_states=independent_sets.cache_info().currsize,geometry_gate=GATE,geometry_gate_sha256_lf=GATE_PIN)
    baseline_hist=Counter();credit_hist=Counter();total_hist=Counter();minhist=Counter();zero_hist=Counter();maximizer_hist=Counter();nonmatroid=0;superadd=0;signatures=set();allrows=0;recovered=0
    for tid,T in enumerate(Ts):
        TT=set(T);vs=sorted(set(range(101))-TT);res=[e for e in edges if not set(e)&TT];maps=[dict(center=t,incident=[dict(edge_index=i,edge=e,pair=sorted(set(e)-{t})) for i,e in enumerate(edges) if t in e]) for t in T];assert len(res)==34 and len(vs)==92 and all(len(r['incident'])==3 for r in maps)
        base=cover(normal(map(mask,res))).bit_count();say(kind='maximum_T',tid=tid,T=T,source_choice=old[T],vertices=vs,residual_edges=res,base_tau=base,attachment_maps=maps);costs=[];hist=Counter();credits=Counter()
        for s in range(512):
            S={t for j,t in enumerate(T) if s>>j&1};constraints=normal(list(map(mask,res))+[mask(d['pair']) for r in maps if r['center'] in S for d in r['incident']]);C=cover(constraints);cc=[v for v in vs if C>>v&1];tau=len(cc);extra=tau-base;credit=len(S)-extra;full=sorted(set(cc)|(TT-S));assert all(set(e)&set(full) for e in edges)
            digest=sha256((json.dumps(constraints,separators=(',',':'))+'\n').encode()).hexdigest();say(kind='case',tid=tid,bits=s,tau=tau,extra=extra,credit=credit,constraints_sha256_lf=digest,residual_cover=cc,full_cover=full);costs.append(extra);hist[len(S),extra]+=1;credits[credit]+=1;allrows+=1
            if list(T)==g['T']:assert (tau,extra,credit)==(saved[s]['tau'],saved[s]['extra'],saved[s]['credit']);recovered+=1
        zz={s for s,e in enumerate(costs) if not e};minimal=[s for s,e in enumerate(costs) if e and all(s^(1<<j) in zz for j in range(9) if s>>j&1)];bases=[s for s in sorted(zz) if all(s|(1<<j) not in zz for j in range(9) if not s>>j&1)];bad=next((dict(I=I,J=J,extensions=[I|(1<<j) for j in range(9) if J>>j&1 and not I>>j&1]) for I in sorted(zz) for J in sorted(zz) if I.bit_count()<J.bit_count() and not any(I|(1<<j) in zz for j in range(9) if J>>j&1 and not I>>j&1)),None);maximum=max(credits);maximizers=[s for s,e in enumerate(costs) if s.bit_count()-e==maximum];assert maximum==9-(31-base) and min(9-s.bit_count()+base+e for s,e in enumerate(costs))==31
        supra=sum(costs[s]>sum(costs[1<<j] for j in range(9) if s>>j&1) for s in range(512));say(kind='T_summary',tid=tid,base_tau=base,k=maximum,costs=costs,zero_masks=sorted(zz),minimal_costly_masks=minimal,maximal_zero_masks=bases,exchange_counterexample=bad,maximizer_masks=maximizers,credit_histogram=dict(credits),cost_histogram={str(k):v for k,v in hist.items()},superadditive_to_singletons=supra)
        baseline_hist[base]+=1;credit_hist.update(credits);total_hist.update(hist);minhist.update(s.bit_count() for s in minimal);zero_hist[len(zz)]+=1;maximizer_hist[len(maximizers)]+=1;nonmatroid+=bad is not None;superadd+=supra;signatures.add(tuple(costs))
    assert allrows==23040 and recovered==512
    say(kind='summary',maximum_T_sets=45,cases=allrows,recovered_saved_cases=recovered,baseline_histogram=dict(baseline_hist),credit_histogram=dict(credit_hist),cost_histogram={str(k):v for k,v in total_hist.items()},minimal_costly_histogram=dict(minhist),zero_family_size_histogram=dict(zero_hist),maximizer_count_histogram=dict(maximizer_hist),nonmatroid_T=nonmatroid,superadditive_cases=superadd,ordered_cost_signatures=len(signatures),edge_branch_states=cover.cache_info().currsize,full_tau=31,maximum_degree3=9,W=2821,full_ledger=5642,scope='complete all-maximum-T grouped cubes on one existing arithmetic host;finite AI audit,not universal recovery/density')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_all_maximum_cubes_io.py'))['run'](SELF,emit,{GATE:GATE_PIN},'certificates')
