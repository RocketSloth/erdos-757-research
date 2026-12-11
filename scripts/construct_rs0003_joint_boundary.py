#!/usr/bin/env python3
"""Complete four-state boundary profiles by direct hyperedge branching."""
from pathlib import Path
from hashlib import sha256
from functools import cache
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_joint_boundary.py'
INPUT='audits/phase28-rs0003-boundary-profiles/next-joint-boundary-inputs.json';INPUT_PIN='7cc825d3cf131ebe252bf94b832c131388a2121151930f68d507e0cb85316aea'
SOURCE='audits/phase28-rs0003-four-port-structure/certificates.jsonl';HOSTS='audits/phase28-rs0003-leaf-coupling/certificates.jsonl'
Z=(12,15,18);LEAVES=(53,55);W=set(range(12,21))|set(range(25,29))|set(range(41,53))|set(range(71,95))
P=(21,7,30);Q=(21,10,31);FIXED={13,14,16,17,19,20,25,26,27,28}
GADGET=((30,53,54),(31,55,56),P,Q,(23,7,36),(36,61,62),(24,10,40),(40,69,70))
def say(**r):print(json.dumps(r,sort_keys=True))
def mask(vs):return sum(1<<v for v in set(vs))
def pins():
    lf=lambda b:b.replace(b'\r\n',b'\n')
    assert sha256(lf((ROOT/INPUT).read_bytes())).hexdigest()==INPUT_PIN
    data=json.loads((ROOT/INPUT).read_bytes());assert len(data['sha256_lf'])==6
    for p,h in data['sha256_lf'].items():assert sha256(lf((ROOT/p).read_bytes())).hexdigest()==h,p
@cache
def cover(edges):
    if not edges:return 0
    if not edges[0]:return None
    candidates=[];bits=edges[0]
    while bits:
        b=bits&-bits;bits-=b;c=cover(tuple(e for e in edges if not e&b))
        if c is not None:candidates.append(c|b)
    return min(candidates,key=lambda c:(c.bit_count(),c)) if candidates else None
def exact(edges,forced=(),banned=()):
    f=mask(forced);b=mask(banned);assert not f&b
    residual=tuple(sorted({mask(e)&~b for e in edges if not mask(e)&f},key=lambda e:(e.bit_count(),e)))
    C=cover(residual)
    return None if C is None else [v for v in range(130) if (C|f)>>v&1]
def profiles(edges,leaves=True):
    witnesses=[]
    for r in range(4 if leaves else 1):
        F={v for j,v in enumerate(LEAVES) if r>>j&1};row=[]
        for s in range(8):
            S={v for j,v in enumerate(Z) if s>>j&1};row.append(exact(edges,F|S,set(Z)-S))
        witnesses.append(row)
    return [[None if C is None else len(C) for C in row] for row in witnesses],witnesses
def glued(a,b):return [min(row[s]+b[s]-s.bit_count() for s in range(8) if row[s] is not None and b[s] is not None) for row in a]
def emit():
    pins();src=[json.loads(s) for s in (ROOT/SOURCE).read_bytes().splitlines()];sources=[r for r in src if r['kind']=='case'];hosts=[json.loads(s) for s in (ROOT/HOSTS).read_bytes().splitlines()][1:-1]
    base=src[0]['base_edges'];remaining=(4,5,8,11,22,23,24);atlas=[];bounds=[-1]*8
    for bits in range(128):
        X={v for j,v in enumerate(remaining) if bits>>j&1};legal=all(len(X&set(e))<=1 for e in base);available=[v for v in (29,32,35) if all(not(v in e and X&set(e)) for e in base)];score=len(X)+min(2,len(available)) if legal else None;center_mask=sum(1<<j for j,v in enumerate((22,23,24)) if v in X)
        atlas.append(dict(tree=sorted(X),independent=legal,eligible_core=available,score=score,center_mask=center_mask))
        if legal:bounds[center_mask]=max(bounds[center_mask],score)
    assert bounds==[5,3,4,3,4,4,4,4] and [r['tree'] for r in atlas if r['score']==5]==[[5,8,11]]
    gadget_covers=[exact(GADGET,[v for j,v in enumerate(LEAVES) if b>>j&1]) for b in range(4)];assert list(map(len,gadget_covers))==[4,5,5,5]
    left=[];right=[];types=[];lk={};rk={};tk={};cases=[];hist=Counter();thist=Counter();states=Counter();root_states=Counter();realhist=Counter()
    for r,h in zip(sources,hosts,strict=True):
        assert r['index']==h['index'] and r['injection']==h['injection'];es=list(map(tuple,h['original_edges']));branch=[e for e in es if set(e)<=W];outer=[e for e in es if not set(e)<=W]
        assert len(branch)==27 and len(outer)==33 and {e for e in outer if set(e)&W}=={(1,9,12),(2,15,18)}
        for j,q in enumerate(r['choices']):
            T=set(q['T']);A=[e for e in outer if not T&set(e)];B=[e for e in branch if not T&set(e)];av=sorted((set(range(100))-W-T)|set(Z));bv=sorted(W-T)
            assert len(T)==9 and len(T&FIXED)==4 and len(av)==49 and len(bv)==45 and set(av)&set(bv)==set(Z) and len(A)==18 and len(B)==15
            key=(tuple(av),tuple(sorted(map(mask,A))))
            if key not in lk:
                pp,ww=profiles(A);k=min(pp[0]);norm=tuple(tuple(v-k for v in row) for row in pp)
                if norm not in tk:tk[norm]=len(types);types.append(dict(kind='type',id=len(types),normalized=norm))
                p,qflag=int(P in A),int(Q in A);diff=[[pp[r0][s]-pp[0][s] for s in range(8)] for r0 in range(4)]
                if not p:assert diff[1]==[0]*8 and diff[3]==diff[2]
                if not qflag:assert diff[2]==[0]*8 and diff[3]==diff[1]
                if p and qflag:assert all(row==[1]*8 for row in diff[1:]) and T-FIXED=={5,8,11,29,32}
                lk[key]=len(left);left.append(dict(kind='left',id=len(left),vertices=av,edges=A,profiles=pp,witnesses=ww,base=k,type=tk[norm],spokes=[p,qflag]))
            li=lk[key];key=(tuple(bv),tuple(sorted(map(mask,B))))
            if key not in rk:
                pp,ww=profiles(B,False);rk[key]=len(right);right.append(dict(kind='right',id=len(right),vertices=bv,edges=B,profile=pp[0],witnesses=ww[0]))
            ri=rk[key];a=left[li];b=right[ri];values=glued(a['profiles'],b['profile']);tau=values[0];excess=[v-tau for v in values];old=q['old_four_port'];assert excess==[old[x] for x in (0,4,8,12)]
            assert excess[3]==max(excess[1:3]) and tau==q['old_tau'] and q['inherited_full_ledger']==5642
            delta=min(1,excess[1],excess[2]);roots=[0,excess[2]-delta,excess[1]-delta,1-delta];assert tau+delta==q['inherited_new_tau']
            c=dict(kind='case',index=r['index'],source_choice=j,injection=r['injection'],realized=r['realized'],T=q['T'],left=li,right=ri,old_tau=tau,excess=excess,delta=delta,new_roots=roots,inherited_full_ledger=5642)
            cases.append(c);thist[a['type']]+=1;hist[tuple(excess)]+=1;states[tuple(a['spokes'])]+=1;root_states[tuple(roots)]+=1;realhist[r['realized']]+=1
    assert len(cases)==10170 and len(right)==5 and sum(realhist.values())==10170 and realhist=={True:9570,False:600}
    # Two literal auxiliary degree2 controls exhibit both strict joint-excess regimes.
    controls=[]
    for name,edges in [('incompatible-free-leaves',[(53,12,101),(12,15,102),(55,15,103)]),('independent-costly-leaves',[(101,102,103),(102,104,53),(105,106,107),(106,108,55)])]:
        pp,ww=profiles(edges);values=glued(pp,[s.bit_count() for s in range(8)]);extras=[v-values[0] for v in values];assert extras[3]>max(extras[1:3])
        controls.append(dict(kind='control',name=name,vertices=sorted(set(Z)|{v for e in edges for v in e}),edges=edges,profiles=pp,witnesses=ww,right_profile=[s.bit_count() for s in range(8)],values=values,excess=extras,scope='auxiliary graph only;not source host/arithmetic extension'))
    say(kind='setup',boundary=Z,leaves=LEAVES,branch_vertices=sorted(W),source_hosts=336,source_selections=10170,left_count=len(left),right_count=5,type_count=len(types),gadget_edges=GADGET)
    say(kind='selection_lemma',remaining_tree=remaining,atlas=atlas,center_bounds=bounds,gadget_covers=gadget_covers,gadget_tau=[4,5,5,5])
    for record in types+left+right+cases+controls:say(**record)
    say(kind='summary',hosts=336,selections=len(cases),left_count=len(left),right_count=5,type_count=len(types),type_occurrences={str(k):v for k,v in thist.items()},excess_states={str(k):v for k,v in hist.items()},spoke_states={str(k):v for k,v in states.items()},new_root_profiles={str(k):v for k,v in root_states.items()},realized_selections=9570,graph_only_selections=600,controls=2,inherited_full_ledger=5642,t=9,scope='general four-state gluing;conditional literal-template joint=max theorem;complete finite profiles;no new geometry/global recovery/density')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_joint_boundary_io.py'))['run'](SELF,emit,{},'certificates')
