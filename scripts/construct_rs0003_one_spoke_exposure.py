#!/usr/bin/env python3
"""Structural one-spoke models,exact matching witnesses,and direct covers."""
from pathlib import Path
from functools import cache
from collections import Counter
from itertools import permutations,product,combinations
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_one_spoke_exposure.py'
CORE=((0,1,2),(2,3,4),(1,4,5),(3,5,6),(0,6,7));CV={29,32,35,95,96,97,98,99}
FIXED=((14,17,20,25),(14,16,19,26),(13,17,19,27),(13,16,20,28),(25,26,27,28));FV=set().union(*map(set,FIXED))
PATTERNS={'P-A':(8,10,23,29,32),'P-B':(5,8,10,29,32),'Q-A':(4,7,11,24,35),'Q-B':(5,7,11,29,32),'Q-C':(7,11,24,29,32),'Q-D':(7,11,24,29,35),'Q-E':(7,11,24,32,35),'Q-F':(7,22,24,29,35)}
def mask(vs):return sum(1<<v for v in set(vs))
def say(**r):print(json.dumps(r,sort_keys=True))
def parts(vertices,edges):
    rem=set(vertices);out=[]
    while rem:
        vs={min(rem)};old=set()
        while old!=vs:old=vs.copy();vs|=set().union(*(set(e) for e in edges if set(e)&vs))
        rem-=vs;out.append(sorted(vs))
    return out
@cache
def cover(es):
    if not es:return 0
    return min(((1<<v)|cover(tuple(f for f in es if not f>>v&1)) for v in range(100) if es[0]>>v&1),key=lambda c:(c.bit_count(),c))
@cache
def matching(adj,s):
    if not s:return ()
    b=s&-s;v=b.bit_length()-1;rest=s^b;candidates=[matching(adj,rest)];neighbors=adj[v]&rest
    while neighbors:
        b=neighbors&-neighbors;neighbors^=b;w=b.bit_length()-1;candidates.append(((v,w),)+matching(adj,rest^b))
    return max(candidates,key=lambda q:(len(q),q))
def model(pattern,fixed,K):
    if pattern in ('P-A','Q-A','Q-C','Q-D'):return 'PAIR',{},[],None,[],[]
    if pattern in ('P-B','Q-B'):
        triples=((23,7,36),(23,11,37),(22,11,34)) if pattern=='P-B' else ((24,10,40),(24,8,39),(22,8,33))
        completion={36:(36,61,62),37:(37,63,64),34:(34,59,60),40:(40,69,70),39:(39,67,68),33:(33,57,58)}
        names={**{'S'+str(i):e for i,e in enumerate(triples)},**{'L'+str(i):completion[e[2]] for i,e in enumerate(triples)}}
        return 'CHAIN',names,[('S0','S1'),('S1','S2'),('S0','L0'),('S1','L1'),('S2','L2')],'S0',['S0','S1','S2'],['S1','S2']
    names={'B':(3,4,5),'G':(0,3,6),'C':(0,1,2),'D':(1,9,12),'H':(2,15,18)}
    if pattern=='Q-F':
        names.update(X=(9,10,11),Y=(23,11,37),Z=(37,63,64));edges=[('X','Y'),('Y','Z'),('X','D'),('D','C'),('C','G'),('G','B'),('C','H')];mark='X'
        before,after=(['Y','D','G','H'],['Y','D','G','H']) if fixed==4 else (['Y','X','C','G'],['Y','C','G']);kind='F-HIGH' if fixed==4 else 'F-LOW'
    else:
        assert pattern=='Q-E';names['N']=(21,4,29);edges=[('N','B'),('B','G'),('G','C'),('C','D'),('C','H')];mark='N';has=29 in K
        if has:names['K']=tuple(K);edges.append(('N','K'))
        kind='C-'+('HIGH' if fixed==4 else 'LOW')+str(int(has))
        if fixed==4:before=['N','G','D','H'] if has else ['B','C','D','H'];after=['G','D','H']
        else:before=['N','G','C'] if has else ['B','C'];after=['G','C']
    if fixed==4:
        names.update(F0=(12,13,14),F1=(15,16,17),F2=(18,19,20));edges += [('D','F0'),('H','F1'),('H','F2')]
    return kind,names,edges,mark,before,after
def emit():
    src=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-four-port-structure/certificates.jsonl').read_bytes().splitlines()];source=[r for r in src if r['kind']=='case'];base=src[0]['base_edges']
    leaf=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-leaf-coupling/certificates.jsonl').read_bytes().splitlines()][1:-1];assert len(source)==len(leaf)==336
    generic=sorted({4,5,7,8,10,11,21,22,23,24,29,32,35});best=0;patterns=set()
    for bits in range(1<<13):
        T={v for j,v in enumerate(generic) if bits>>j&1}
        if len(T&{29,32,35})>2 or any(len(T&set(e))>1 for e in base):continue
        best=max(best,len(T));p=not T&{21,7};q=not T&{21,10}
        if len(T)==5 and p!=q:patterns.add(tuple(sorted(T)))
    assert best==5 and patterns==set(PATTERNS.values())
    degree=Counter(v for e in CORE for v in e);pairs=[(u,v) for u,v in permutations(range(8),2) if degree[u]==degree[v]==2 and all(not {u,v}<=set(e) for e in CORE)];assert len(pairs)==16
    exterior=[];ekeys={};components=[];ckeys={};cases=[];hist=Counter();phist=Counter();rowhist=Counter();realhist=Counter();witness={};n=free=total_source=0;seen_injections=set()
    for i,(r,a) in enumerate(zip(source,leaf)):
        assert r['index']==a['index']==i and r['injection']==a['injection'];inj=tuple(r['injection']);seen_injections.add(inj)
        mapping=dict(zip(inj,(29,32,35)));mapping.update({v:95+j for j,v in enumerate(v for v in range(8) if v not in inj)});es=a['original_edges'];core=es[55:]
        assert list(map(mask,es[:55]))==list(map(mask,base)) and list(map(mask,core))==[mask(mapping[v] for v in e) for e in CORE]
        assert [sorted(sum(q,[])) for q in product(*(x['maxima'] for x in r['local_maxima']))]==[q['T'] for q in r['choices']]
        choices=[];total_source+=len(r['choices'])
        for j,q in enumerate(r['choices']):
            if sum(q['spokes'])!=1:continue
            T=set(q['T']);V=tuple(sorted(T-FV));name=next(k for k,v in PATTERNS.items() if v==V);fi=FIXED.index(tuple(sorted(T&FV)));side=name[0];u=53 if side=='P' else 55
            assert len(T)==9 and all(len(T&set(e))<=1 for e in es)
            residual=[e for e in es if not T&set(e)];A=(30,53,54) if side=='P' else (31,55,56);P=(21,7,30) if side=='P' else (21,10,31)
            assert frozenset(A) in set(map(frozenset,residual)) and frozenset(P) in set(map(frozenset,residual))
            vs=next(v for v in parts(set(range(100))-T,residual) if u in v);full=[e for e in residual if set(e)<=set(vs)];cm=tuple(sorted(map(mask,full)));key=(tuple(vs),cm,u)
            if key not in ckeys:
                C=cover(cm);FC=(1<<u)|cover(tuple(e for e in cm if not e>>u&1));cid=len(components);ckeys[key]=cid
                components.append(dict(kind='component',id=cid,vertices=vs,edges=full,leaf=u,tau=C.bit_count(),cover=[v for v in vs if C>>v&1],forced_cover=[v for v in vs if FC>>v&1],extra=FC.bit_count()-C.bit_count()))
            cid=ckeys[key];component=components[cid];K=next((e for e in core if not T&set(e)),[]) if len(T&CV)==2 else []
            kind,names,edges,mark,vc,aftervc=model(name,fi,K);ordered=sorted(names);triples=[names[x] for x in ordered];em=tuple(sorted(map(mask,triples)));actual=set(map(frozenset,full))-{frozenset(A),frozenset(P)}
            assert actual==set(map(frozenset,triples))
            actual_adj={(ordered[x],ordered[y]) for x,y in combinations(range(len(ordered)),2) if set(triples[x])&set(triples[y])};assert actual_adj=={tuple(sorted(e)) for e in edges}
            neighbors=[x for x in ordered if set(names[x])&set(P)];assert neighbors==([] if mark is None else [mark])
            ek=(tuple(ordered),tuple(map(mask,triples)),mark)
            if ek not in ekeys:
                adj=tuple(mask(j for j,y in enumerate(ordered) if y!=x and tuple(sorted((x,y))) in actual_adj) for x in ordered);allbits=(1<<len(ordered))-1;afterbits=allbits^(1<<ordered.index(mark)) if mark else allbits
                M=matching(adj,allbits);MA=matching(adj,afterbits);beforelen,afterlen=len(M),len(MA)
                assert mark not in aftervc
                assert beforelen==len(vc) and afterlen==len(aftervc) and all(set(e)&set(vc) for e in edges) and all(set(e)&set(aftervc) for e in edges if mark not in e)
                eid=len(exterior);ekeys[ek]=eid;exterior.append(dict(kind='exterior',id=eid,model=kind,names=ordered,hyperedges=triples,edges=sorted(actual_adj),mark=mark,nu=beforelen,nu_after=afterlen,matching=[[ordered[v],ordered[w]] for v,w in M],after_matching=[[ordered[v],ordered[w]] for v,w in MA],vertex_cover=vc,after_vertex_cover=aftervc))
            eid=ekeys[ek];e=exterior[eid];pred=1-int(mark is not None and e['nu_after']==e['nu']);assert component['extra']==pred==q['a']+q['b']
            structural_free=(name=='Q-F' and fi==4) or (name=='Q-E' and fi<4 and 29 not in K);assert structural_free==(pred==0)
            choices.append(dict(source_choice=j,T=q['T'],pattern=name,fixed_index=fi,core_remaining=K,component=cid,exterior=eid,extra=pred,inherited_old_tau=q['old_tau'],inherited_new_tau=q['inherited_new_tau'],inherited_full_ledger=5642))
            assert q['inherited_full_ledger']==5642 and q['inherited_new_tau']==q['old_tau']
            hist[kind,pred]+=1;phist[name]+=1;rowhist[name,fi,pred]+=1;realhist[r['realized'],pred]+=1;witness.setdefault(str((kind,pred)),[i,j,q['T']]);n+=1;free+=pred==0
        assert [q['source_choice'] for q in choices]==[j for j,q in enumerate(r['choices']) if sum(q['spokes'])==1]
        cases.append(dict(kind='case',index=i,injection=r['injection'],realized=r['realized'],choices=choices))
    assert seen_injections==set(permutations(range(8),3)) and total_source==10170 and n==4830 and free==288
    assert phist=={k:(1470 if k=='Q-A' else 480) for k in PATTERNS} and hist=={('PAIR',1):2910,('CHAIN',1):960,('F-LOW',1):384,('F-HIGH',0):96,('C-LOW0',0):192,('C-LOW1',1):192,('C-HIGH0',1):48,('C-HIGH1',1):48}
    say(kind='setup',core_model=CORE,ordered_core_pairs=pairs,generic_variable_vertices=generic,generic_variable_maximum=best,patterns=PATTERNS,fixed_rows=FIXED,source_selections=total_source,component_count=len(components),exterior_count=len(exterior))
    for e in exterior:say(**e)
    for c in components:say(**c)
    for r in cases:say(**r)
    say(kind='summary',graphs=336,one_spoke_selections=n,free=free,costly=n-free,p_only_free=0,q_only_free=free,models={str(k):v for k,v in hist.items()},patterns=dict(phist),fixed_row_states={str(k):v for k,v in rowhist.items()},realized_states={str(k):v for k,v in realhist.items()},component_count=len(components),exterior_count=len(exterior),witnesses=witness,inherited_full_ledger=5642,t=9,
        scope='general private-pendant identity and conditional template asymmetry proof;all full costs inherited,no unrestricted recovery/density or new geometry')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_one_spoke_exposure_io.py'))['run'](SELF,emit,{},'certificates')
