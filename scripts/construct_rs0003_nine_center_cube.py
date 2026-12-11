#!/usr/bin/env python3
"""Exact grouped-center covers by edge branching and disjoint components."""
from pathlib import Path
from functools import cache
from collections import Counter
from hashlib import sha256
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_nine_center_cube.py'
SOURCE='audits/phase28-rs0003-all-private-edges/certificates.jsonl';GATE='audits/phase28-rs0003-nine-center-cube/geometry-replay-manifest.json';GATE_PIN='cb2dac4670064537a8f60ce988626b65483b3130d783b572e2d35746b7e3606f'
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
def emit():
    gate=json.loads((ROOT/GATE).read_bytes());assert gate['exit']==0 and gate['stderr']['lf']==sha256(b'').hexdigest();stdout=(ROOT/'audits/phase28-rs0003-nine-center-cube/geometry-replay-stdout.log').read_bytes();assert sha256(stdout.replace(b'\r\n',b'\n')).hexdigest()==gate['stdout']['lf']
    g=next(r for r in map(json.loads,(ROOT/SOURCE).read_bytes().splitlines()) if r['kind']=='arithmetic_witness');T=g['T'];edges=g['edges'];res=g['residual_edges'];vs=g['residual_vertices'];assert g['index']==1 and g['source_chart']==242 and T==[5,7,10,14,17,20,22,25,29] and len(edges)==61 and len(vs)==92 and len(res)==34 and all(len(set(e)&set(T))<=1 for e in edges)
    maps=[dict(center=t,incident=[dict(edge_index=i,edge=e,pair=sorted(set(e)-{t})) for i,e in enumerate(edges) if t in e]) for t in T];assert all(len(r['incident'])==3 for r in maps)
    tau0=cover(normal(map(mask,res))).bit_count();assert tau0==26;cases=[];hist=Counter();credits=Counter()
    say(kind='setup',source=SOURCE,index=1,injection=g['injection'],chart=242,coordinate_sha256_lf=g['coordinate_sha256_lf'],T=T,vertices=vs,residual_edges=res,full_edges=edges,attachment_maps=maps,base_tau=tau0,geometry_gate=GATE,geometry_gate_sha256_lf=GATE_PIN)
    for s in range(512):
        S=[t for j,t in enumerate(T) if s>>j&1];demands=[dict(center=r['center'],**e) for r in maps if r['center'] in S for e in r['incident']];constraints=normal(list(map(mask,res))+[mask(d['pair']) for d in demands]);C=cover(constraints);cc=sorted(v for v in vs if C>>v&1);tau=len(cc);cost=tau-tau0;credit=len(S)-cost;full=sorted(set(cc)| (set(T)-set(S)));assert all(set(e)&set(full) for e in edges) and len(full)==9-len(S)+tau
        row=dict(kind='case',bits=s,omitted_centers=S,demand_maps=demands,normalized_constraints=constraints,tau=tau,extra=cost,credit=credit,residual_cover=cc,full_cover=full);cases.append(row);hist[len(S),cost]+=1;credits[credit]+=1;say(**row)
    costs=[r['extra'] for r in cases];zero=[s for s,e in enumerate(costs) if not e];zz=set(zero);minimal=[s for s,e in enumerate(costs) if e and all(s^(1<<j) in zz for j in range(9) if s>>j&1)];bases=[s for s in zero if all(s|(1<<j) not in zz for j in range(9) if not s>>j&1)];bad=next((dict(I=I,J=J,extensions=[I|(1<<j) for j in range(9) if J>>j&1 and not I>>j&1]) for I in zero for J in zero if I.bit_count()<J.bit_count() and not any(I|(1<<j) in zz for j in range(9) if J>>j&1 and not I>>j&1)),None)
    maxcredit=max(credits);maximizers=[s for s,r in enumerate(cases) if r['credit']==maxcredit];assert maxcredit==4 and min(len(r['full_cover']) for r in cases)==31==g['tauH'] and g['k']==4 and g['ledger']==5642
    say(kind='summary',cases=512,base_tau=26,full_tau=31,histogram={str(k):v for k,v in hist.items()},credit_histogram=dict(credits),zero_masks=zero,maximal_zero_masks=bases,minimal_costly_masks=minimal,exchange_counterexample=bad,maximum_credit=4,maximizer_masks=maximizers,all_centers_extra=costs[-1],singleton_extras={str(t):costs[1<<j] for j,t in enumerate(T)},superadditive_to_singletons=sum(costs[s]>sum(costs[1<<j] for j in range(9) if s>>j&1) for s in range(512)),solver_states=cover.cache_info().currsize,geometry_coordinate_sha256_lf=g['coordinate_sha256_lf'],maximumT=9,W=2821,full_ledger=5642,scope='complete finite grouped-recovery cube on one existing certified arithmetic host plus general cover partition proof;not universal recovery/density')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_nine_center_cube_io.py'))['run'](SELF,emit,{GATE:GATE_PIN},'certificates')
