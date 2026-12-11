#!/usr/bin/env python3
"""Independent boundary searches and vertex include/exclude cover verification."""
from pathlib import Path
from functools import cache
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_weighted_core.py'
SOURCE='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl'
PRIOR='audits/phase28-rs0003-articulation-profiles/certificates.jsonl'
CERT='audits/phase28-rs0003-weighted-core/certificates.jsonl';CERT_PIN='3c54e3af37323e20274ec3759d8833ef6b3333fe2ab36999583272bf297ffe52'
def say(**r):print(json.dumps(r,sort_keys=True))
def simplify(es):
    ss={tuple(sorted(set(e))) for e in es}
    return tuple(sorted(e for e in ss if not any(set(f)<set(e) for f in ss)))
@cache
def solve(es):
    if not es:return ()
    if () in es:return None
    forced={e[0] for e in es if len(e)==1}
    if forced:
        rest=solve(simplify(e for e in es if not set(e)&forced))
        return None if rest is None else tuple(sorted(set(rest)|forced))
    counts=Counter(v for e in es for v in e);v=min(counts,key=lambda w:(-counts[w],w))
    take=solve(simplify(e for e in es if v not in e));ban=solve(simplify(tuple(w for w in e if w!=v) for e in es));choices=[]
    if take is not None:choices.append(tuple(sorted((*take,v))))
    if ban is not None:choices.append(ban)
    return min(choices,key=lambda C:(len(C),C)) if choices else None
def valid(C,es,allowed):return len(C)==len(set(C)) and set(C)<=set(allowed) and all(set(e)&set(C) for e in es)

def emit():
    data=[json.loads(r) for r in (ROOT/CERT).read_bytes().splitlines()];setup=data[0];summary=data[-1]
    src=[json.loads(r) for r in (ROOT/SOURCE).read_bytes().splitlines()];prior=[json.loads(r) for r in (ROOT/PRIOR).read_bytes().splitlines()]
    T=[5,7,10,14,17,20,22,25,29];q=next(r for r in src if r['kind']=='maximum_T' and r['T']==T)
    old={r['bits']:r for r in src if r['kind']=='case' and r['tid']==q['tid']};pc={r['bits']:r for r in prior if r['kind']=='case'}
    V=[0,1,2,3,4,6,9,11,12,23,32,35,37,95,96,97,98];B=[2,4,6,11,12,23,37,98];A=[5,10,22,29];core=set(V)
    tagged=[(None,tuple(e)) for e in q['residual_edges']]+[(m['center'],tuple(d['pair'])) for m in q['attachment_maps'] for d in m['incident']]
    inside=[(a,e) for a,e in tagged if set(e)<=core];outside=[(a,e) for a,e in tagged if not set(e)<=core];branches={}
    for z in B:
        seen={z};front=[z]
        while front:
            v=front.pop();hit=[e for a,e in outside if v in e];new=set().union(*(set(e) for e in hit))-seen
            assert not (new&core)-{z};seen|=new;front.extend(new)
        es=[(a,e) for a,e in outside if set(e)&seen];assert all(set(e)<=seen for a,e in es)
        assert sum(z in e for a,e in es)==1;branches[z]=(seen,es)
    assert set().union(*(vv-{z} for z,(vv,es) in branches.items()))==set(q['vertices'])-core
    assert sum(len(vv)-1 for vv,es in branches.values())==75 and sum(len(es) for vv,es in branches.values())==len(outside)
    expected=[dict(boundary=z,vertices=sorted(vv-{z}),constraints=[dict(center=a,edge=list(e)) for a,e in es]) for z,(vv,es) in branches.items()]
    assert setup['branches']==expected and setup['vertices']==V and setup['boundary']==B and setup['support']==A and setup['T']==T
    assert setup['root_constraints']==[dict(center=a,edge=list(e)) for a,e in inside]
    profiles=[r for r in data if r['kind']=='core_exact_boundary'];weighted=[r for r in data if r['kind']=='weighted_response'];cases=[r for r in data if r['kind']=='case']
    assert len(profiles)==16 and len(weighted)==4096 and len(cases)==512
    for a,p in enumerate(profiles):
        active={v for j,v in enumerate(A) if a>>j&1};es=[e for c,e in inside if c is None or c in active]
        assert p['activation']==a and len(p['values'])==len(p['covers'])==256
        for b in range(256):
            F={v for j,v in enumerate(B) if b>>j&1};U=set(B)-F
            optimum=solve(simplify(set(e)-U for e in es if not set(e)&F));value=None if optimum is None else len(F)+len(optimum)
            assert p['values'][b]==value
            C=p['covers'][b]
            if value is None:assert C is None
            else:assert valid(C,es,V) and len(C)==value and F<=set(C) and not U&set(C)
    responses={};ghist=Counter()
    for i,r in enumerate(weighted):
        a,e=divmod(i,256);assert (r['activation'],r['epsilon'])==(a,e)
        active={v for j,v in enumerate(A) if a>>j&1};es=[edge for c,edge in inside if c is None or c in active];Z={v for j,v in enumerate(B) if e>>j&1}
        remaining=simplify(edge for edge in es if not set(edge)&Z);optimum=solve(remaining);assert optimum is not None and not set(optimum)&Z
        g=len(optimum);C=r['cover'];assert valid(C,es,V) and len(set(C)-Z)==r['g']==g
        assert valid(sorted(set(optimum)|Z),es,V)
        responses[a,e]=g;ghist[g]+=1;say(kind='weighted_checked',activation=a,epsilon=e,g=g,deleted_edges=len(es)-len([edge for edge in es if not set(edge)&Z]),unit_cover=list(optimum),free_boundary=sorted(Z))
    slopes=Counter();actual=Counter();absolute=set();hist=Counter();zero=0
    for bits,r in enumerate(cases):
        S={v for j,v in enumerate(T) if bits>>j&1};a=sum(1<<j for j,v in enumerate(A) if v in S);messages=[]
        assert r['bits']==bits and r['activation']==a and len(r['conditional_covers'])==len(r['messages'])==8
        for j,z in enumerate(B):
            vv,ee=branches[z];es=[e for c,e in ee if c is None or c in S]
            c0=solve(simplify(set(e)-{z} for e in es));c1=solve(simplify(e for e in es if z not in e));assert c0 is not None and c1 is not None
            m=[len(c0),len(c1)];messages.append(m);assert m==r['messages'][j]==pc[bits]['incoming_messages'][str(z)] and m[1]-m[0] in (-1,0)
            assert r['active_exterior_incidence'][j]==sum(z in e for e in es) in (0,1)
            for b,C in enumerate(r['conditional_covers'][j]):assert valid(C,es,vv) and (z in C)==bool(b) and len(C)==m[b]+b
            slopes[m[1]-m[0]]+=1
        epsilon=sum(1<<j for j,m in enumerate(messages) if m[0]-m[1]);K=sum(m[0] for m in messages);g=responses[a,epsilon];tau=K+g
        assert r['epsilon']==epsilon and r['K']==K and r['g']==g and r['tau']==tau==old[bits]['tau']==pc[bits]['source_tau']
        C=r['core_cover'];Z={z for j,z in enumerate(B) if epsilon>>j&1};es=[e for c,e in inside if c is None or c in S];assert valid(C,es,V) and len(set(C)-Z)==g
        union=sorted(set(C).union(*(set(r['conditional_covers'][j][int(z in C)]) for j,z in enumerate(B))));active=[e for c,e in tagged if c is None or c in S]
        assert union==r['residual_cover'] and valid(union,active,q['vertices']) and len(union)==tau
        lift=sorted(set(union)|(set(T)-S));assert lift==r['full_cover'] and valid(lift,src[0]['full_edges'],range(101)) and len(lift)==tau+9-len(S)
        assert r['extra']==tau-26 and r['credit']==len(S)-(tau-26);actual[a,epsilon]+=1;absolute.add((a,tuple(map(tuple,messages))));hist[tau]+=1;zero+=tau==26
        say(kind='case_checked',bits=bits,activation=a,epsilon=epsilon,K=K,g=g,tau=tau)
    ctl=next(r for r in data if r['kind']=='controls')
    for r in ctl['cases']:
        es=r['edges'];U={0}|set(r['banned_additionally']);c0=solve(simplify(set(e)-U for e in es));c1=solve(simplify(e for e in es if 0 not in e));m0=None if c0 is None else len(c0);m1=len(c1)
        assert r['m0']==m0 and r['m1']==m1 and r['delta']==(None if m0 is None else m1-m0)
    assert ctl['cases'][0]['delta']==-2 and all(r['m0'] is None for r in ctl['cases'][1:])
    assert min(0,-1)==ctl['empty_core_negative_weight_optimum']==-1 and len(solve(()))==ctl['incorrect_deletion_value']==0
    assert cases[2]['extra']==cases[5]['extra']==0 and cases[3]['extra']==cases[6]['extra']==1 and all(cases[s]['extra']==0 for s in (1,4,16,5,17,20)) and cases[21]['extra']==1
    assert len(absolute)==summary['actual_absolute_signatures']==192 and len(actual)==summary['actual_normalized_signatures'] and zero==72
    for name,counter in [('slope_histogram',slopes),('actual_state_multiplicities',actual),('g_histogram',ghist),('tau_histogram',hist)]:assert summary[name]=={str(k):v for k,v in counter.items()}
    assert summary['core_subsets']==16*(1<<17) and summary['abstract_states']==4096 and summary['actual_cases']==512
    say(kind='summary',verified_exact_boundary_profiles=4096,verified_weighted_states=4096,verified_actual_cases=512,independent_vertex_states=solve.cache_info().currsize,actual_normalized_signatures=len(actual),absolute_signatures=192,free_cases=zero,slope_histogram={str(k):v for k,v in slopes.items()},g_histogram={str(k):v for k,v in ghist.items()},exterior_points=75,full_tau=31,base_tau=26,maximumT=9,W=2821,full_ledger=5642,scope='independent vertex recursion and zero-weight edge deletion;conditional/finite evidence,not scientific approval')

if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_weighted_core_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
