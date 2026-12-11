#!/usr/bin/env python3
"""Exact hyperedge branching; complete source boundary profiles and controls."""
from pathlib import Path
from functools import cache
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_boundary_profiles.py'
Z=(12,15,18);W=set(range(12,21))|set(range(25,29))|set(range(41,53))|set(range(71,95))
FV={13,14,16,17,19,20,25,26,27,28};CROSS={(1,9,12),(2,15,18)}
SOURCE='audits/phase28-rs0003-one-spoke-exposure/certificates.jsonl'
HOSTS='audits/phase28-rs0003-leaf-coupling/certificates.jsonl'
def say(**r):print(json.dumps(r,sort_keys=True))
def mask(vs):return sum(1<<v for v in set(vs))
@cache
def cover(edges):
    if not edges:return 0
    if not edges[0]:return None
    candidates=[];bits=edges[0]
    while bits:
        b=bits&-bits;bits-=b;c=cover(tuple(e for e in edges if not e&b))
        if c is not None:candidates.append(c|b)
    return min(candidates,key=lambda c:(c.bit_count(),c)) if candidates else None
def exact(edges,forced,banned):
    f=mask(forced);b=mask(banned);assert not f&b
    remaining=tuple(sorted({mask(e)&~b for e in edges if not mask(e)&f},key=lambda e:(e.bit_count(),e)))
    c=cover(remaining)
    return None if c is None else [v for v in range(130) if (c|f)>>v&1]
def profile(edges,extra=()):
    witnesses=[exact(edges,set(extra)|{v for j,v in enumerate(Z) if s>>j&1},{v for j,v in enumerate(Z) if not s>>j&1}) for s in range(8)]
    return [None if c is None else len(c) for c in witnesses],witnesses
def glue(a,b):return min(a[s]+b[s]-s.bit_count() for s in range(8) if a[s] is not None and b[s] is not None)
def emit():
    src=[json.loads(s) for s in (ROOT/SOURCE).read_bytes().splitlines()];source=[r for r in src if r['kind']=='case']
    hosts=[json.loads(s) for s in (ROOT/HOSTS).read_bytes().splitlines()][1:-1]
    left=[];right=[];lkeys={};rkeys={};cases=[];hist=Counter();normalized=Counter()
    for r,h in zip(source,hosts,strict=True):
        assert r['index']==h['index'] and r['injection']==h['injection'];es=list(map(tuple,h['original_edges']));branch=[e for e in es if set(e)<=W];outer=[e for e in es if e not in branch]
        assert len(W)==49 and len(branch)==27 and len(outer)==33 and {e for e in outer if set(e)&W}==CROSS
        for q in r['choices']:
            if q['pattern'] not in ('Q-E','Q-F'):continue
            T=set(q['T']);A=[e for e in outer if not T&set(e)];B=[e for e in branch if not T&set(e)]
            av=sorted((set(range(100))-W-T)|set(Z));bv=sorted(W-T)
            assert len(T)==9 and len(T&FV)==4 and len(av)==49 and len(bv)==45 and set(av)&set(bv)==set(Z) and len(A)==18 and len(B)==15 and CROSS<=set(A)
            assert all(set(e)<=set(av) for e in A) and all(set(e)<=set(bv) for e in B)
            for catalog,keys,vs,ee,isleft in ((left,lkeys,av,A,True),(right,rkeys,bv,B,False)):
                key=(tuple(vs),tuple(sorted(map(mask,ee))))
                if key not in keys:
                    p,w=profile(ee);record=dict(kind='left' if isleft else 'right',id=len(catalog),vertices=vs,edges=ee,profile=p,witnesses=w)
                    if isleft:
                        fp,fw=profile(ee,(55,));record.update(forced_profile=fp,forced_witnesses=fw)
                    keys[key]=len(catalog);catalog.append(record)
            li=lkeys[(tuple(av),tuple(sorted(map(mask,A))))];ri=rkeys[(tuple(bv),tuple(sorted(map(mask,B))))];a=left[li];b=right[ri]
            tau=glue(a['profile'],b['profile']);ft=glue(a['forced_profile'],b['profile']);extra=ft-tau
            direct=exact(A+B,(),());forced=exact(A+B,(55,),());assert len(direct)==tau==q['inherited_old_tau'] and len(forced)==ft and extra==q['extra']
            assert q['inherited_new_tau']==tau and q['inherited_full_ledger']==5642
            core=next(e for e in es[55:] if not T&set(e));has=29 in core
            expected='F' if q['pattern']=='Q-F' else 'E1' if has else 'E0'
            amin=min(a['profile']);norm=tuple(v-amin for v in a['profile']);fnorm=tuple(v-amin for v in a['forced_profile']);normalized[expected,norm,fnorm]+=1
            assert b['profile']==([15]*8 if q['fixed_index']==4 else [12+s.bit_count() for s in range(8)])
            hist[q['pattern'],q['fixed_index'],has,extra]+=1
            cases.append(dict(kind='case',index=r['index'],source_choice=q['source_choice'],injection=r['injection'],realized=r['realized'],T=q['T'],pattern=q['pattern'],fixed_index=q['fixed_index'],left=li,right=ri,core_contains29=has,old_tau=tau,forced_tau=ft,extra=extra,inherited_full_ledger=5642))
    assert len(cases)==960 and sum(q['extra']==0 for q in cases)==288
    # Same scalar branch minimum15, but different exact profiles: auxiliary graphs only.
    low=next(r for r in right if r['profile'][0]==12);high=next(r for r in right if r['profile'][0]==15)
    control_edges=low['edges']+[(101,102,103),(104,105,106),(107,108,109)];cp,cw=profile(control_edges);assert min(cp)==min(high['profile'])==15
    controls=[]
    for tag in ('Q-E','Q-F'):
        c=next(q for q in cases if q['pattern']==tag and (tag=='Q-F' or not q['core_contains29']));a=left[c['left']]
        responses=[glue(a['forced_profile'],p)-glue(a['profile'],p) for p in (cp,high['profile'])];assert len(set(responses))==2
        controls.append(dict(kind='control',pattern=tag,left=c['left'],branch_edges=control_edges,branch_profile=cp,branch_witnesses=cw,comparison_right=high['id'],scalar_minimum=15,responses=responses,scope='auxiliary hypergraph only;no arithmetic/full-host extension assertion'))
    # Explicit infeasibility: banning all boundary vertices on a boundary-only edge.
    ip,iw=profile([Z]);assert ip==[None,1,1,2,1,2,2,3]
    say(kind='setup',boundary=Z,branch_vertices=sorted(W),crossing_edges=sorted(CROSS),source_cases=len(source),source_selections=10170,left_count=len(left),right_count=len(right))
    for r in left+right+cases+controls:say(**r)
    say(kind='infeasibility_control',edges=[Z],profile=ip,witnesses=iw)
    say(kind='summary',occurrences=960,free=288,costly=672,QE_free=192,QF_free=96,left_count=len(left),right_count=len(right),normalized={str(k):v for k,v in normalized.items()},histogram={str(k):v for k,v in hist.items()},controls=2,inherited_full_ledger=5642,t=9,scope='general exact-profile marginal theorem;conditional source template;finite AI audit;no new geometry/unrestricted recovery/density')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_boundary_profiles_io.py'))['run'](SELF,emit,{},'certificates')
