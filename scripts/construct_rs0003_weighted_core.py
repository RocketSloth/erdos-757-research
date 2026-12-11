#!/usr/bin/env python3
"""Complete subset tables and shortest-edge exterior branching."""
from pathlib import Path
from functools import cache
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/construct_rs0003_weighted_core.py'
SOURCE='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl'
PRIOR='audits/phase28-rs0003-articulation-profiles/certificates.jsonl'
DIR='audits/phase28-rs0003-weighted-core'

def say(**r):print(json.dumps(r,sort_keys=True))
def clean(es):return tuple(sorted(set(tuple(sorted(e)) for e in es)))
@cache
def cover(es):
    if not es:return ()
    if () in es:return None
    e=min(es,key=lambda e:(len(e),e));choices=[]
    for v in e:
        C=cover(tuple(f for f in es if v not in f))
        if C is not None:choices.append(tuple(sorted((*C,v))))
    return min(choices,key=lambda C:(len(C),C)) if choices else None

def emit():
    source=[json.loads(r) for r in (ROOT/SOURCE).read_bytes().splitlines()]
    prior=[json.loads(r) for r in (ROOT/PRIOR).read_bytes().splitlines()]
    inp=json.loads((ROOT/'audits/phase28-rs0003-articulation-profiles/next-weighted-core-inputs.json').read_bytes())
    T=[5,7,10,14,17,20,22,25,29];q=next(r for r in source if r['kind']=='maximum_T' and r['T']==T)
    old={r['bits']:r for r in source if r['kind']=='case' and r['tid']==q['tid']};pc={r['bits']:r for r in prior if r['kind']=='case'}
    V=inp['root']['vertices'];B=inp['root']['boundary'];A=inp['root']['support'];core=set(V)
    tagged=[(None,tuple(e)) for e in q['residual_edges']]+[(m['center'],tuple(d['pair'])) for m in q['attachment_maps'] for d in m['incident']]
    root=[(a,e) for a,e in tagged if set(e)<=core];ext=set(q['vertices'])-core;adj={v:set() for v in ext}
    for a,e in tagged:
        for v in set(e)&ext:adj[v].update((set(e)&ext)-{v})
    todo=set(ext);branches={}
    while todo:
        comp={min(todo)};front=list(comp)
        while front:
            v=front.pop();new=adj[v]-comp;comp|=new;front.extend(new)
        todo-=comp;ee=[(a,e) for a,e in tagged if set(e)&comp];touch=set().union(*(set(e)&core for a,e in ee));assert len(touch)==1
        z=touch.pop();assert z not in branches and all(set(e)<=comp|{z} for a,e in ee)
        branches[z]=(sorted(comp),ee);assert sum(z in e for a,e in ee)==1
    assert sorted(branches)==B and sum(len(vv) for vv,ee in branches.values())==75
    assert sum(len(ee) for vv,ee in branches.values())+len(root)==len(tagged)==61
    assert sorted({a for a,e in root if a is not None})==A
    say(kind='setup',T=T,vertices=V,boundary=B,support=A,root_constraints=[dict(center=a,edge=e) for a,e in root],branches=[dict(boundary=z,vertices=vv,constraints=[dict(center=a,edge=e) for a,e in ee]) for z,(vv,ee) in sorted(branches.items())],scope='one saved arithmetic host;abstract masks not asserted realizable')
    profiles=[];values=[0]*(1<<len(V));boundary=[0]*len(values);pos={v:j for j,v in enumerate(B)}
    for s in range(1,len(values)):
        b=s&-s;j=b.bit_length()-1;r=s^b;values[s]=values[r]|(1<<V[j]);boundary[s]=boundary[r]|((1<<pos[V[j]]) if V[j] in pos else 0)
    for a in range(16):
        active={v for j,v in enumerate(A) if a>>j&1};es=[sum(1<<v for v in e) for c,e in root if c is None or c in active];best=[None]*256
        for s,C in enumerate(values):
            if all(C&e for e in es):
                b=boundary[s];candidate=(s.bit_count(),s)
                if best[b] is None or candidate<best[b]:best[b]=candidate
        profiles.append(best)
        say(kind='core_exact_boundary',activation=a,values=[None if r is None else r[0] for r in best],covers=[None if r is None else [v for j,v in enumerate(V) if r[1]>>j&1] for r in best])
    response={};ghist=Counter()
    for a in range(16):
        for e in range(256):
            cost,s=min((r[0]-(b&e).bit_count(),r[1]) for b,r in enumerate(profiles[a]) if r is not None)
            C=[v for j,v in enumerate(V) if s>>j&1];response[a,e]=(cost,C);ghist[cost]+=1
            say(kind='weighted_response',activation=a,epsilon=e,g=cost,cover=C)
    slopes=Counter();actual=Counter();signatures=set();absolute=set();tauhist=Counter();maxinc=0
    for bits in range(512):
        S={v for j,v in enumerate(T) if bits>>j&1};a=sum(1<<j for j,v in enumerate(A) if v in S);ms=[];cs=[];inc=[]
        for z in B:
            vv,ee=branches[z];es=[e for c,e in ee if c is None or c in S];inc.append(sum(z in e for e in es));maxinc=max(maxinc,inc[-1])
            c0=cover(clean(tuple(v for v in e if v!=z) for e in es));c1=cover(clean(e for e in es if z not in e));assert c0 is not None and c1 is not None
            m=[len(c0),len(c1)];assert m[1]-m[0] in (-1,0);assert m==pc[bits]['incoming_messages'][str(z)]
            ms.append(m);cs.append([list(c0),sorted((*c1,z))]);slopes[m[1]-m[0]]+=1
        epsilon=sum(1<<j for j,m in enumerate(ms) if m[0]-m[1]);K=sum(m[0] for m in ms);g,C=response[a,epsilon];tau=K+g
        exterior=[cs[j][int(z in C)] for j,z in enumerate(B)];union=sorted(set(C).union(*(set(c) for c in exterior)))
        es=[e for c,e in tagged if c is None or c in S];assert tau==len(union)==old[bits]['tau']==pc[bits]['source_tau'] and all(set(e)&set(union) for e in es)
        lifted=sorted(set(union)|(set(T)-S));assert all(set(e)&set(lifted) for e in source[0]['full_edges']) and len(lifted)==tau+9-len(S)
        actual[a,epsilon]+=1;signatures.add((a,epsilon));absolute.add((a,tuple(map(tuple,ms))));tauhist[tau]+=1
        say(kind='case',bits=bits,activation=a,epsilon=epsilon,K=K,g=g,tau=tau,extra=tau-26,credit=len(S)-(tau-26),messages=ms,conditional_covers=cs,active_exterior_incidence=inc,core_cover=C,residual_cover=union,full_cover=lifted)
    controls=[]
    for name,es in [('two-incidence',[(0,1),(0,2)]),('singleton',[(0,)]),('extra-ban',[(0,1)])]:
        banned={0,1} if name=='extra-ban' else {0};c0=cover(clean(tuple(v for v in e if v not in banned) for e in es));c1=cover(clean(e for e in es if 0 not in e));m0=None if c0 is None else len(c0);m1=len(c1);delta=None if m0 is None else m1-m0
        controls.append(dict(name=name,edges=es,banned_additionally=[1] if name=='extra-ban' else [],m0=m0,m1=m1,delta=delta))
    assert controls[0]['delta']==-2 and controls[1]['m0'] is None and controls[2]['m0'] is None
    say(kind='controls',cases=controls,empty_core_negative_weight_optimum=-1,incorrect_deletion_value=0,scope='auxiliary constraints only')
    assert len(response)==4096 and len(pc)==512 and len(absolute)==192 and tauhist[26]==72 and maxinc==1
    say(kind='summary',abstract_states=4096,exact_boundary_profiles=4096,core_subsets=16*(1<<17),actual_cases=512,actual_normalized_signatures=len(signatures),actual_absolute_signatures=len(absolute),actual_state_multiplicities={str(k):v for k,v in actual.items()},slope_histogram={str(k):v for k,v in slopes.items()},g_histogram={str(k):v for k,v in ghist.items()},tau_histogram={str(k):v for k,v in tauhist.items()},edge_branch_states=cover.cache_info().currsize,exterior_points=75,root_points=17,boundary_points=8,full_tau=31,base_tau=26,maximumT=9,W=2821,full_ledger=5642,scope='conditional normalization plus finite saved-T evidence;not universal recovery')

if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_weighted_core_io.py'))['run'](SELF,emit,{},'certificates')
