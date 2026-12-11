#!/usr/bin/env python3
"""Independent vertex include/exclude optimization with singleton propagation."""
from pathlib import Path
from functools import cache
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_nine_center_cube.py'
CERT='audits/phase28-rs0003-nine-center-cube/certificates.jsonl';CERT_PIN='60fbcb015cfa1cf767bd94c4e57a0e2f6bb5a188bb0de538a33988e59fe8e949';SOURCE='audits/phase28-rs0003-all-private-edges/certificates.jsonl';GATE='audits/phase28-rs0003-nine-center-cube/geometry-replay-manifest.json';GATE_PIN='cb2dac4670064537a8f60ce988626b65483b3130d783b572e2d35746b7e3606f'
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
def emit():
    data=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];setup=data[0];summary=data[-1];cases=data[1:-1];g=next(r for r in map(json.loads,(ROOT/SOURCE).read_bytes().splitlines()) if r['kind']=='arithmetic_witness');T=g['T'];vs=set(range(101))-set(T);edges=g['edges'];res=[e for e in edges if not set(e)&set(T)]
    assert setup['T']==T and setup['vertices']==sorted(vs) and setup['residual_edges']==res==g['residual_edges'] and setup['full_edges']==edges and setup['coordinate_sha256_lf']==g['coordinate_sha256_lf']=='30e8568b7ad18bf623977f0c0bb63531ddbbae3bd088a3dd5c1414445b7736fb' and len(cases)==512 and optimum(clean(res))==26
    maps=[dict(center=t,incident=[dict(edge_index=i,edge=e,pair=sorted(v for v in e if v!=t)) for i,e in enumerate(edges) if t in e]) for t in T];assert maps==setup['attachment_maps'] and all(len(r['incident'])==3 for r in maps);hist=Counter();credits=Counter();costs=[]
    for s,r in enumerate(cases):
        S={T[j] for j in range(9) if s>>j&1};demands=[dict(center=t,edge_index=i,edge=e,pair=sorted(v for v in e if v!=t)) for t in T if t in S for i,e in enumerate(edges) if t in e];assert r['bits']==s and r['omitted_centers']==sorted(S) and r['demand_maps']==demands
        constraints=clean(res+[d['pair'] for d in demands]);minimum=optimum(constraints);C=r['residual_cover'];assert len(C)==len(set(C))==r['tau']==minimum and set(C)<=vs and all(set(e)&set(C) for e in constraints);cost=minimum-26;credit=len(S)-cost;full=set(C)|(set(T)-S)
        assert r['extra']==cost and r['credit']==credit and r['full_cover']==sorted(full) and len(full)==9-len(S)+minimum and all(set(e)&full for e in edges)
        assert sorted(sum(1<<v for v in e) for e in constraints)==r['normalized_constraints'];hist[len(S),cost]+=1;credits[credit]+=1;costs.append(cost);say(kind='case_checked',bits=s,tau=minimum,extra=cost,credit=credit,lower_bound=minimum,upper_bound=len(C))
    zero=[s for s,e in enumerate(costs) if e==0];zz=set(zero);minimal=[s for s,e in enumerate(costs) if e and all(costs[s^(1<<j)]==0 for j in range(9) if s>>j&1)];bases=[s for s in zero if not any(s!=q and s&q==s for q in zero)];maximum=max(credits);maximizers=[s for s in range(512) if s.bit_count()-costs[s]==maximum]
    assert summary['histogram']=={str(k):v for k,v in hist.items()} and summary['credit_histogram']=={str(k):v for k,v in credits.items()} and summary['zero_masks']==zero and summary['minimal_costly_masks']==minimal and summary['maximal_zero_masks']==bases and summary['maximizer_masks']==maximizers and maximum==4 and len(maximizers)==54 and len(zero)==72 and costs[-1]==6
    bad=summary['exchange_counterexample'];I,J=bad['I'],bad['J'];ext=[I|(1<<j) for j in range(9) if J>>j&1 and not I>>j&1];assert I in zz and J in zz and I.bit_count()<J.bit_count() and bad['extensions']==ext and all(costs[s]>0 for s in ext);assert I==2 and J==5
    assert summary['singleton_extras']=={str(t):costs[1<<j] for j,t in enumerate(T)} and summary['superadditive_to_singletons']==sum(costs[s]>sum(costs[1<<j] for j in range(9) if s>>j&1) for s in range(512))==332
    # Check monotonicity on every cube edge and the finite full-cover identity.
    assert all(costs[s]<=costs[s|(1<<j)] for s in range(512) for j in range(9) if not s>>j&1) and min(35-s.bit_count()+costs[s] for s in range(512))==g['tauH']==31 and g['maximum_degree3']==9 and g['k']==4 and g['W']==2821 and g['ledger']==5642
    say(kind='summary',cases=512,vertex_branch_states=optimum.cache_info().currsize,base_tau=26,full_tau=31,maximum_credit=4,maximizers=len(maximizers),zero_subsets=len(zero),minimal_costly_histogram=dict(Counter(s.bit_count() for s in minimal)),exchange_counterexample=bad,singleton29_extra=costs[256],all_centers_extra=costs[-1],superadditive_to_singletons=332,credit_histogram=dict(credits),full_ledger=5642,scope='independent exact vertex branching confirms all finite grouped minima/lower bounds and actual arithmetic-host incompatibilities;not universal closure or human/formal certification')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_nine_center_cube_io.py'))['run'](SELF,emit,{CERT:CERT_PIN,GATE:GATE_PIN},'independent')
