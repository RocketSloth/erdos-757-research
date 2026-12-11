#!/usr/bin/env python3
"""Recursive assignments, original-constraint search and edge matching checks."""
from pathlib import Path
from functools import cache
from itertools import combinations
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_forced_banned_envelope.py';SOURCE='audits/phase28-rs0003-articulation-profiles/certificates.jsonl';CERT='audits/phase28-rs0003-forced-banned-envelope/certificates.jsonl';CERT_PIN='8d33ccacb2624bbc79dbca9d426948ffa72fdbf7046e28f860083449bd54d69d'
def say(**r):print(json.dumps(r,sort_keys=True))
@cache
def matching(J):
    if not J:return ()
    e=J[0];a=matching(J[1:]);b=tuple(sorted((e,*matching(tuple(f for f in J if not set(f)&set(e))))));return min((a,b),key=lambda M:(-len(M),M))
@cache
def search(E,A):
    # E retains original constraints. A grows only in the exclusion branch.
    if not E:return 0,()
    if any(set(e)<=set(A) for e in E):return None
    degree=Counter(v for e in E for v in e if v not in A);v=min(degree,key=lambda v:(-degree[v],v));a=search(tuple(e for e in E if v not in e),A);b=search(E,tuple(sorted((*A,v))));rows=[]
    if a is not None:rows.append((a[0]+1,tuple(sorted((*a[1],v)))))
    if b is not None:rows.append(b)
    return min(rows) if rows else None
def raw_minimum(E,R,A):
    if set(R)&set(A):return None
    x=search(tuple(sorted(tuple(sorted(set(e))) for e in E if not set(e)&set(R))),tuple(sorted(A)))
    return None if x is None else (len(R)+x[0],tuple(sorted((*R,*x[1]))))
def subsets(V):
    if not V:yield ();return
    for S in subsets(V[1:]):yield S;yield (V[0],*S)
def assignments(V,R=(),A=()):
    if not V:yield R,A;return
    yield from assignments(V[1:],R,A);yield from assignments(V[1:],(*R,V[0]),A);yield from assignments(V[1:],R,(*A,V[0]))
def emit():
    data=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];families={r['fid']:r for r in data if r['kind']=='family'};cases={(r['domain'],tuple(r['identity'])):r for r in data if r['kind']=='case'};summary=data[-1];assert len(cases)==sum(r['kind']=='case' for r in data) and set(families)==set(range(len(families)));counts=Counter();references=Counter();used=set();familyused=set();uniquecandidates=0
    assert len({tuple(map(tuple,f['E'])) for f in families.values()})==len(families)
    for fid,f in sorted(families.items()):
        E=tuple(map(tuple,f['E']));assert E==tuple(sorted(set(E))) and all(e and e==tuple(sorted(set(e))) for e in E);degree=Counter(v for e in E for v in e);Q=sorted(v for v,d in degree.items() if d>=3);assert Q==f['Q'];J=tuple((i,j) for i in range(len(E)) for j in range(i+1,len(E)) if set(E[i])&set(E[j]));rows={tuple(r['F']):r for r in f['candidates']};assert len(rows)==len(f['candidates'])==1<<len(Q);values=[];minimum=raw_minimum(E,(),());assert minimum is not None
        for F in subsets(Q):
            r=rows[F];B=[i for i,e in enumerate(E) if set(e)&set(F)];Jd=tuple(e for e in J if not set(e)&set(B));M=tuple(map(tuple,r['matching']));flat=[v for e in M for v in e];nu=len(matching(Jd));assert len(M)==nu and len(flat)==len(set(flat)) and all(e in Jd for e in M);value=len(F)+len(E)-len(B)-nu;C=r['cover'];assert r['B']==B and r['value']==value and set(F)<=set(C) and len(C)==len(set(C))<=value and all(set(e)&set(C) for e in E);assert minimum[0]<=value;values.append(value);uniquecandidates+=1
        assert f['value']==min(values)==minimum[0] and len(f['cover'])==len(set(f['cover']))==f['value'] and all(set(e)&set(f['cover']) for e in E);assert len(f['generic_cover'])==len(set(f['generic_cover']))==minimum[0] and all(set(e)&set(f['generic_cover']) for e in E)
        say(kind='family_checked',fid=fid,constraints=len(E),high_points=len(Q),value=minimum[0],candidates=len(values))
    def check(domain,identity,V,E,R,A,saved=None):
        key=(domain,tuple(identity));assert key not in used;used.add(key);r=cases[key];R=set(R);A=set(A);assert r['R']==sorted(R) and r['A']==sorted(A) and R|A<=set(V);groups={};hits=set();empty=[]
        for i,e in enumerate(E):
            if R.intersection(e):hits.add(i);continue
            e2=tuple(v for v in sorted(set(e)) if v not in A);groups.setdefault(e2,[]).append(i)
            if not e2:empty.append(i)
        K=tuple(sorted(groups));indices={e:i for i,e in enumerate(K)};mapping=[None]*len(E)
        for i in hits:mapping[i]=-1
        for e,origins in groups.items():
            for i in origins:mapping[i]=indices[e]
        reason='overlap' if R&A else 'empty_constraint' if empty else None;assert r['overlap']==sorted(R&A) and r['empty_origins']==empty and r['original_map']==mapping and r['reason']==reason;raw=raw_minimum(E,tuple(sorted(R)),tuple(sorted(A)));assert (raw is None)==bool(reason)
        if raw is None:assert r['fid'] is r['value'] is r['cover'] is None
        else:
            f=families[r['fid']];familyused.add(f['fid']);assert f['E']==list(map(list,K));value=len(R)+f['value'];C=r['cover'];assert raw[0]==r['value']==value and len(C)==len(set(C))==value and R<=set(C)<=set(V) and not set(C)&A and all(set(e)&set(C) for e in E);references[domain]+=len(f['candidates'])
        if saved is not None:
            assert saved['value']==r['value'];C=saved['cover'];assert (C is None)==(raw is None)
            if C is not None:assert len(C)==len(set(C))==raw[0] and R<=set(C)<=set(V) and not set(C)&A and all(set(e)&set(C) for e in E)
        counts[domain]+=1;counts[domain+'_infeasible']+=raw is None
    src=[json.loads(s) for s in (ROOT/SOURCE).read_bytes().splitlines()];setup=src[0];root=next(r for r in src if r['kind']=='bag' and r['id']==setup['root_bag']);V=root['vertices'];boundary=root['boundary'];support=root['support'];saved={(p['activation'],p['boundary']):p for p in root['profiles']};assert len(saved)==4096 and len(V)==17 and len(boundary)==8 and len(support)==4
    residual=[e for e in setup['full_edges'] if set(e)<=set(V) and not any(t in e for t in setup['T'])];assert residual==root['residual_edges']
    for activated in subsets(support):
        a=sum(1<<j for j,v in enumerate(support) if v in activated);pairs=[]
        for t in activated:
            pairs.extend([v for v in e if v!=t] for e in setup['full_edges'] if t in e and set(e)-{t}<=set(V))
        E=[*residual,*pairs]
        for R in subsets(boundary):
            b=sum(1<<j for j,v in enumerate(boundary) if v in R);check('root',[a,b],V,E,R,sorted(set(boundary)-set(R)),saved[a,b])
    for n in range(5):
        V=tuple(range(n));possible=list(combinations(V,2))+list(combinations(V,3))
        def families_walk(i,E,mask):
            if i<len(possible):yield from families_walk(i+1,E,mask);yield from families_walk(i+1,(*E,possible[i]),mask|(1<<i));return
            yield E,mask
        for E,mask in families_walk(0,(),0):
            counts['small_hypergraphs']+=1
            for R,A in assignments(V):
                code=sum(3**v for v in R)+sum(2*3**v for v in A);check('small',[n,mask,code],V,E,R,A)
    controls=[('overlap',[0],[],[0],[0],None),('empty',[0],[[]],[],[],None),('banned-singleton',[0],[[0]],[],[0],None),('forced-isolate',[0],[],[0],[],1),('duplicate-shrinks',[0,1,2],[[0,1],[0,2]],[],[1,2],1),('star',[0,1,2,3],[[0,1],[0,2],[0,3]],[],[],1),('hit-before-shrink',[0],[[0]],[0],[],1)]
    for name,V,E,R,A,value in controls:check('control',[name],V,E,R,A);assert cases['control',(name,)]['value']==value
    assert used==set(cases) and familyused==set(families) and counts['small']==83398 and counts['small_hypergraphs']==1044 and counts['root']==4096 and counts['root_infeasible']==512 and dict(counts)==summary['counts'] and dict(references)==summary['candidate_references'] and uniquecandidates==summary['unique_candidates']
    say(kind='summary',counts=dict(counts),candidate_references=dict(references),canonical_families=len(families),unique_candidates=uniquecandidates,matching_edge_states=matching.cache_info().currsize,original_constraint_search_states=search.cache_info().currsize,scope='separate recursive domain/raw-constraint cover and graph-edge matching audit;not human/formal certification/global recovery')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_forced_banned_envelope_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
