#!/usr/bin/env python3
"""Named raw-cover masks, ternary assignments and vertex matching envelope."""
from pathlib import Path
from functools import cache
from itertools import combinations
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_forced_banned_envelope.py';SOURCE='audits/phase28-rs0003-articulation-profiles/certificates.jsonl'
def say(**r):print(json.dumps(r,sort_keys=True))
def clean(E):return tuple(sorted(set(tuple(sorted(set(e))) for e in E)))
@cache
def cover(E):
    if not E:return ()
    if () in E:return None
    e=min(E,key=lambda x:(len(x),x));choices=[]
    for v in e:
        c=cover(tuple(f for f in E if v not in f))
        if c is not None:choices.append(tuple(sorted((v,*c))))
    return min(choices,key=lambda c:(len(c),c)) if choices else None
@cache
def matching(adj,s):
    if not s:return ()
    b=s&-s;i=b.bit_length()-1;t=s^b;choices=[matching(adj,t)];neighbors=adj[i]&t
    while neighbors:
        q=neighbors&-neighbors;neighbors-=q;j=q.bit_length()-1;choices.append(tuple(sorted(((i,j),*matching(adj,t^q)))))
    return min(choices,key=lambda M:(-len(M),M))
def raw_covers(V,E):
    index={v:i for i,v in enumerate(V)};masks=[sum(1<<index[v] for v in set(e)) for e in E];rows=[]
    for s in range(1<<len(V)):
        if all(s&e for e in masks):rows.append((s.bit_count(),s))
    return sorted(rows)
def emit():
    families={};stats=Counter();candidate_refs=Counter()
    def family(E):
        if E in families:return families[E]
        m=len(E);degree=Counter(v for e in E for v in e);Q=sorted(v for v,d in degree.items() if d>=3);adj=tuple(sum(1<<j for j,f in enumerate(E) if i!=j and set(e)&set(f)) for i,e in enumerate(E));rows=[]
        for s in range(1<<len(Q)):
            F={v for i,v in enumerate(Q) if s>>i&1};B=[i for i,e in enumerate(E) if F&set(e)];M=matching(adj,((1<<m)-1)^sum(1<<i for i in B));value=len(F)+m-len(B)-len(M);C=set(F);hit=set(B)
            for i,j in M:C.add(min(set(E[i])&set(E[j])));hit|={i,j}
            for i,e in enumerate(E):
                if i not in hit:C.add(min(e))
            assert all(C&set(e) for e in E) and len(C)<=value;rows.append(dict(F=sorted(F),B=B,matching=M,value=value,cover=sorted(C)))
        best=min(rows,key=lambda r:(r['value'],r['F'],r['cover']));generic=cover(E);assert len(generic)==best['value']==len(best['cover']);r=dict(kind='family',fid=len(families),E=E,Q=Q,candidates=rows,value=best['value'],cover=best['cover'],generic_cover=generic);families[E]=r;say(**r);return r
    def case(domain,identity,V,E,R,A,expected):
        R=set(R);A=set(A);overlap=sorted(R&A);hit=[i for i,e in enumerate(E) if set(e)&R];shrunk=[tuple(sorted(set(e)-A)) for i,e in enumerate(E) if i not in hit];K=clean(shrunk);lookup={e:i for i,e in enumerate(K)};mapping=[-1 if i in hit else lookup[tuple(sorted(set(e)-A))] for i,e in enumerate(E)];empty=[i for i,e in enumerate(E) if i not in hit and not set(e)-A];reason='overlap' if overlap else 'empty_constraint' if empty else None
        f=None if reason else family(K);value=None if f is None else len(R)+f['value'];C=None if f is None else sorted(R|set(f['cover']));assert value==expected
        if C is not None:assert len(C)==value and R<=set(C)<=set(V) and not set(C)&A and all(set(e)&set(C) for e in E)
        stats[domain]+=1;stats[domain+'_infeasible']+=value is None;candidate_refs[domain]+=0 if f is None else len(f['candidates']);say(kind='case',domain=domain,identity=identity,R=sorted(R),A=sorted(A),original_map=mapping,empty_origins=empty,overlap=overlap,reason=reason,fid=None if f is None else f['fid'],value=value,cover=C)
    src=[json.loads(x) for x in (ROOT/SOURCE).read_bytes().splitlines()];setup=src[0];root=next(r for r in src if r['kind']=='bag' and r['id']==setup['root_bag']);V=root['vertices'];boundary=root['boundary'];support=root['support'];assert (len(V),len(boundary),len(support))==(17,8,4);saved={(p['activation'],p['boundary']):p for p in root['profiles']};index={v:i for i,v in enumerate(V)}
    # Reconstruct literal root constraints from full host/center maps before comparison.
    residual=[e for e in setup['full_edges'] if not set(e)&set(setup['T']) and set(e)<=set(V)];assert clean(residual)==clean(root['residual_edges'])
    demands={str(t):[q['pair'] for a in setup['attachment_maps'] if a['center']==t for q in a['incident'] if set(q['pair'])<=set(V)] for t in support};assert {k:clean(v) for k,v in demands.items()}=={k:clean(v) for k,v in root['demands'].items()}
    for a in range(16):
        E=[*root['residual_edges'],*(e for j,t in enumerate(support) if a>>j&1 for e in root['demands'][str(t)])];raw=raw_covers(V,E);best={}
        for value,s in raw:
            b=sum(1<<j for j,v in enumerate(boundary) if s>>index[v]&1)
            if b not in best:best[b]=(value,s)
        for b in range(256):
            R=[v for j,v in enumerate(boundary) if b>>j&1];A=sorted(set(boundary)-set(R));old=saved[a,b];expected=best.get(b);assert old['value']==(None if expected is None else expected[0]);oldC=old['cover'];assert (oldC is None)==(expected is None)
            if oldC is not None:assert len(oldC)==len(set(oldC))==old['value'] and set(oldC)<=set(V) and set(oldC)&set(boundary)==set(R) and all(set(e)&set(oldC) for e in E)
            case('root',[a,b],V,E,R,A,old['value'])
    for n in range(5):
        V=list(range(n));possible=list(combinations(V,2))+list(combinations(V,3))
        for mask in range(1<<len(possible)):
            E=[e for j,e in enumerate(possible) if mask>>j&1];raw=raw_covers(V,E);stats['small_hypergraphs']+=1
            for code in range(3**n):
                q=code;R=[];A=[]
                for v in V:
                    q,s=divmod(q,3)
                    if s==1:R.append(v)
                    if s==2:A.append(v)
                rm=sum(1<<v for v in R);am=sum(1<<v for v in A);found=next((x for x in raw if x[1]&rm==rm and not x[1]&am),None);case('small',[n,mask,code],V,E,R,A,None if found is None else found[0])
    controls=[('overlap',[0],[],[0],[0],None),('empty',[0],[[]],[],[],None),('banned-singleton',[0],[[0]],[],[0],None),('forced-isolate',[0],[],[0],[],1),('duplicate-shrinks',[0,1,2],[[0,1],[0,2]],[],[1,2],1),('star',[0,1,2,3],[[0,1],[0,2],[0,3]],[],[],1),('hit-before-shrink',[0],[[0]],[0],[],1)]
    for name,V,E,R,A,value in controls:case('control',[name],V,E,R,A,value)
    expected=sum((1<<(n*(n-1)//2+n*(n-1)*(n-2)//6))*3**n for n in range(5));assert expected==stats['small']==83398 and stats['small_hypergraphs']==1044 and stats['root']==4096 and stats['root_infeasible']==512
    say(kind='summary',counts=dict(stats),candidate_references=dict(candidate_refs),canonical_families=len(families),unique_candidates=sum(len(f['candidates']) for f in families.values()),maximum_high_points=max(len(f['Q']) for f in families.values()),matching_states=matching.cache_info().currsize,cover_states=cover.cache_info().currsize,scope='finite unit-cover proof and forced/banned root/small census;not global recovery/density/assigned-seat execution')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_forced_banned_envelope_io.py'))['run'](SELF,emit,{},'certificates')
