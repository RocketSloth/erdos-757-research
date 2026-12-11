#!/usr/bin/env python3
"""Template proof certificates,selection atlas,and direct forced minima."""
from pathlib import Path
from collections import Counter
from functools import cache
from itertools import combinations,product
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_four_port_structure.py';PORTS=(30,31,53,55)
ATTACH=((4,7,10),(4,8,11),(5,7,11),(5,8,10),(13,16,19),(13,17,20),(14,16,20),(14,17,19))
CORE={29,32,35,95,96,97,98,99};VARIABLE={4,5,7,8,10,11,21,22,23,24};FIXED={13,14,16,17,19,20,25,26,27,28}
GADGET=((30,53,54),(31,55,56),(21,7,30),(21,10,31),(23,7,36),(36,61,62),(24,10,40),(40,69,70))
def mask(vs):return sum(1<<v for v in set(vs))
def say(**r):print(json.dumps(r,sort_keys=True))
def template():
    es=[(3*i,3*i+1,3*i+2) for i in range(7)]+[(0,3,6),(1,9,12),(2,15,18)]
    es += [(21+i,v,29+3*i+j) for i,ports in enumerate(ATTACH) for j,v in enumerate(ports)]
    es += [(v,53+2*j,54+2*j) for j,v in enumerate(v for v in range(29,53) if v not in {29,32,35})]
    return es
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
def maxima(adj):
    @cache
    def rec(s):
        if not s:return 0,(0,)
        b=s&-s;v=b.bit_length()-1;rest=s^b;a,aa=rec(rest);c,cc=rec(rest&~adj[v]);c+=1;cc=tuple(x|b for x in cc)
        return (a,aa) if a>c else (c,cc) if c>a else (a,tuple(sorted(aa+cc)))
    return rec((1<<len(adj))-1)
def emit():
    base=template();assert len(base)==55
    atlas=[];remaining=(4,5,8,11,22,23,24);table=[-1]*8
    for bits in range(128):
        X={v for j,v in enumerate(remaining) if bits>>j&1};legal=all(len(X&set(e))<=1 for e in base)
        available=[v for v in (29,32,35) if all(not(v in e and X&set(e)) for e in base)]
        score=len(X)+min(2,len(available)) if legal else None;centers=sum(1<<j for j,v in enumerate((22,23,24)) if v in X)
        atlas.append(dict(tree=sorted(X),independent=legal,eligible_core=available,score=score,center_mask=centers))
        if legal:table[centers]=max(table[centers],score)
    assert table==[5,3,4,3,4,4,4,4] and [r['tree'] for r in atlas if r['score']==5]==[[5,8,11]]
    gv=sorted(set().union(*map(set,GADGET)));gm=tuple(sorted(map(mask,GADGET)));gt=cover(gm).bit_count();forced=[]
    for bits in range(16):
        take=mask(v for j,v in enumerate(PORTS) if bits>>j&1);cm=take|cover(tuple(e for e in gm if not e&take));forced.append(dict(extra=cm.bit_count()-gt,cover=[v for v in gv if cm>>v&1]))
    assert len(gv)==17 and gt==4 and [q['extra'] for q in forced]==[0,0,0,0,1,1,1,1,1,1,1,1,1,2,2,2]
    src=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-root-profiles/certificates.jsonl').read_bytes().splitlines()]
    priorcat=[r for r in src if r['kind']=='component'];priorcases=[r for r in src if r['kind']=='case']
    leaf=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-leaf-coupling/certificates.jsonl').read_bytes().splitlines()][1:-1]
    used=sorted({x for r in priorcases for q in r['choices'] for x in q['old_components']});assert len(used)==679
    remap={old:new for new,old in enumerate(used)};catalog=[]
    for old in used:
        c=priorcat[old];vs,es=c['vertices'],c['edges'];mm=tuple(sorted(map(mask,es)));tau=cover(mm).bit_count();assert tau==c['tau'];ff=[]
        for bits in range(16):
            take=mask(v for j,v in enumerate(PORTS) if bits>>j&1 and v in vs);cm=take|cover(tuple(e for e in mm if not e&take));ff.append(dict(extra=cm.bit_count()-tau,cover=[v for v in vs if cm>>v&1]))
        catalog.append(dict(kind='component',id=remap[old],prior_id=old,vertices=vs,edges=es,tau=tau,forced=ff))
    keys={(tuple(c['vertices']),tuple(sorted(map(mask,c['edges'])))):c['id'] for c in catalog}
    cases=[];states=Counter();profiles=Counter();witness={};realwitness={};total=real=both=0
    for i,(r,a) in enumerate(zip(priorcases,leaf)):
        assert r['index']==a['index']==i and r['injection']==a['injection'];es=a['original_edges'];assert list(map(mask,es[:55]))==list(map(mask,base))
        core=es[55:];assert len(core)==5 and set().union(*map(set,core))==CORE and max(Counter(v for e in core for v in e).values())==2
        degree=Counter(v for e in es for v in e);d3=sorted(v for v,d in degree.items() if d==3);assert set(d3)<=VARIABLE|FIXED|{29,32,35}
        conflict=[sorted(set(e)&set(d3)) for e in es];local=[]
        for vs in parts(d3,[e for e in conflict if e]):
            adj=tuple(mask(j for j,w in enumerate(vs) if w!=v and any(v in e and w in e for e in es)) for v in vs);alpha,ss=maxima(adj)
            local.append(dict(vertices=vs,alpha=alpha,maxima=[[v for j,v in enumerate(vs) if s>>j&1] for s in sorted(ss)]))
        assert sum(q['alpha'] for q in local)==9 and [sorted(sum(q,[])) for q in product(*(x['maxima'] for x in local))]==[q['T'] for q in r['choices']]
        choices=[]
        for j,q in enumerate(r['choices']):
            T=set(q['T']);assert len(T)==9 and T<=set(d3) and all(len(T&set(e))<=1 for e in es)
            assert len(T&FIXED)<=4 and len(T&CORE)<=2 and sum(len(T&set(e)) for e in core)==2*len(T&CORE)
            residual=[e for e in es if not T&set(e)];present=set(map(frozenset,residual));p=int(frozenset(GADGET[2]) in present);s=int(frozenset(GADGET[3]) in present)
            ids=[keys[tuple(vs),tuple(sorted(mask(e) for e in residual if set(e)<=set(vs)))] for vs in parts(set(range(100))-T,residual)];assert ids==[remap[x] for x in q['old_components']]
            old=[sum(catalog[x]['forced'][b]['extra'] for x in ids) for b in range(16)];aa,bb=old[4],old[8]
            if not p:assert aa==0 and old[12]==bb
            if not s:assert bb==0 and old[12]==aa
            if p and s:
                assert T&(VARIABLE|CORE)=={5,8,11,29,32} and not T&{21,7,10}
                component=next(catalog[x] for x in ids if 21 in catalog[x]['vertices']);assert component['vertices']==gv and set(map(frozenset,component['edges']))==set(map(frozenset,GADGET));assert aa==bb==old[12]==1;both+=1
            expected=[0,0,0,0,aa,1,aa,1,bb,bb,1,1,max(aa,bb),1+bb,1+aa,2];assert old==expected==q['old_four_port']
            tau=sum(catalog[x]['tau'] for x in ids);assert tau==q['values'][0];delta=q['values'][3];new=[0,bb-delta,aa-delta,1-delta];assert new==q['new_roots']
            nt=q['values'][1];assert delta==min(1,aa,bb) and nt-tau==delta and (19796-600*nt)-954+600*(nt-22)==5642
            choices.append(dict(T=q['T'],components=ids,spokes=[p,s],a=aa,b=bb,old_four_port=old,old_tau=tau,inherited_new_tau=nt,inherited_full_ledger=5642))
            states[str((p,s,aa,bb))]+=1;profiles[str(tuple(new))]+=1;point=[i,j,q['T']];witness.setdefault(str((p,s,aa,bb)),point)
            if r['realized']:real+=1;realwitness.setdefault(str((p,s,aa,bb)),point)
            total+=1
        cases.append(dict(kind='case',index=i,injection=r['injection'],realized=r['realized'],local_maxima=local,choices=choices))
    assert total==10170 and real==9570 and both==480 and sum(v for k,v in states.items() if k.startswith('(0, 0,'))==4860
    say(kind='setup',base_edges=base,ports=PORTS,catalog_size=679,selection_atlas=atlas,center_subset_maxima=table,gadget_vertices=gv,gadget_edges=GADGET,gadget_tau=gt,gadget_forced=forced,
        gadget_packings=[dict(force=b,edges=e) for b,e in ((0,[0,1,5,7]),(4,[2,1,5,7]),(8,[3,0,5,7]),(12,[2,5,7]))])
    for c in catalog:say(**c)
    for r in cases:say(**r)
    say(kind='summary',graphs=336,selections=total,realized_selections=real,graph_only_selections=total-real,catalog_size=679,local_forced_entries=679*16,old_four_port_checks=16*total,
        spoke_states=dict(states),new_root_profiles=dict(profiles),both_spokes_closed_components=both,witnesses=witness,realized_witnesses=realwitness,ledger=5642,t=9,
        scope='uniform conditional literal-template proof and full finite old-profile audit;global ledger inherited,no unrestricted recovery/density or new geometry')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_four_port_structure_io.py'))['run'](SELF,emit,{},'certificates')
