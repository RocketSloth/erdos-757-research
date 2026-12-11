#!/usr/bin/env python3
"""Direct forced-cover tables and complete root response profiles."""
from pathlib import Path
from collections import Counter
from functools import cache
from itertools import product
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_root_profiles.py';PORTS=(30,31,53,55)
def mask(vs):return sum(1<<v for v in set(vs))
def say(**r):print(json.dumps(r,sort_keys=True))
def parts(vertices,edges):
    out=[];rem=set(vertices)
    while rem:
        vs={min(rem)};before=set()
        while before!=vs:before=vs.copy();vs|=set().union(*(set(e) for e in edges if set(e)&vs))
        rem-=vs;out.append(sorted(vs))
    return out
@cache
def cover(es):
    if not es:return 0
    return min(((1<<v)|cover(tuple(f for f in es if not f>>v&1)) for v in range(101) if es[0]>>v&1),key=lambda c:(c.bit_count(),c))
def emit():
    control_edges=[[0,1,2],[2,3,4],[5,6,7],[7,8,9]];control_ports=[2,7,0,5];control=[]
    for n,es in ((10,control_edges),(11,control_edges+[[0,5,10]])):
        mm=tuple(sorted(map(mask,es)));base=cover(mm).bit_count();entries=[]
        for bits in range(16 if n==10 else 4):
            take=mask(v for j,v in enumerate(control_ports) if bits>>j&1);cm=take|cover(tuple(e for e in mm if not e&take))
            entries.append(dict(extra=cm.bit_count()-base,cover=[v for v in range(n) if cm>>v&1]))
        control.append(dict(n=n,edges=es,tau=base,forced=entries))
    assert [q['tau'] for q in control]==[2,3] and [q['extra'] for q in control[0]['forced']][:4]==[0]*4 and control[0]['forced'][12]['extra']==2 and [q['extra'] for q in control[1]['forced']]==[0]*4
    src=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-leaf-responses/certificates.jsonl').read_bytes().splitlines()]
    priorcat=[r for r in src if r['kind']=='component'];priorcases=[r for r in src if r['kind']=='case']
    leaf=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-leaf-coupling/certificates.jsonl').read_bytes().splitlines()][1:-1]
    assert len(priorcat)==703 and len(priorcases)==len(leaf)==336
    catalog=[];keys={};localprofiles=0
    for idx,c in enumerate(priorcat):
        vs,es=c['vertices'],c['edges'];mm=tuple(sorted(map(mask,es)));tau=cover(mm).bit_count();assert tau==c['tau']
        forced=[]
        for bits in range(16):
            take=mask(v for j,v in enumerate(PORTS) if bits>>j&1 and v in vs);cm=take|cover(tuple(e for e in mm if not e&take))
            forced.append(dict(extra=cm.bit_count()-tau,cover=[v for v in vs if cm>>v&1]));localprofiles+=1
        catalog.append(dict(kind='component',id=idx,vertices=vs,edges=es,tau=tau,W=c['W'],L=c['L'],forced=forced));keys[tuple(vs),mm]=idx
    hist=Counter();oldhist=Counter();leafhist=Counter();fulltypes=Counter();realhist=Counter();defects=Counter();bad=Counter();witness={};realwitness={};cases=[];total=real=occ=0
    for r,a in zip(priorcases,leaf):
        assert r['index']==a['index'] and r['injection']==a['injection'];es=a['original_edges'];full=es+[[53,55,100]];C=set(a['C']);choices=[]
        degree=Counter(v for e in es for v in e);assert all(degree[v]==2 for v in (30,31)) and all(degree[v]==1 for v in (53,55))
        assert [30,53,54] in es and [31,55,56] in es and len(C)==31 and all(C&set(e) for e in full)
        domain=[sorted(sum(v,[])) for v in product(*(q['maxima'] for q in r['local_components']))];assert domain==[q['T'] for q in r['choices']]
        for j,q in enumerate(r['choices']):
            T=set(q['T']);assert not T&set(PORTS) and len(T)==9 and all(degree[v]==3 for v in T) and all(len(T&set(e))<=1 for e in full)
            oe=[e for e in es if not T&set(e)];ne=oe+[[53,55,100]];assert len(oe)==33 and all(sum(v in e for e in oe)==1 for v in (53,55))
            for vertices,edges,field in ((set(range(100))-T,oe,'old_components'),(set(range(101))-T,ne,'new_components')):
                ids=[keys[tuple(vs),tuple(sorted(mask(e) for e in edges if set(e)<=set(vs)))] for vs in parts(vertices,edges)];assert ids==q[field]
            old=[sum(catalog[x]['forced'][b]['extra'] for x in q['old_components']) for b in range(16)]
            new=[sum(catalog[x]['forced'][b]['extra'] for x in q['new_components']) for b in range(4)]
            ot=sum(catalog[x]['tau'] for x in q['old_components']);nt=sum(catalog[x]['tau'] for x in q['new_components']);delta=nt-ot;a0,b0=old[4],old[8]
            assert [ot,nt,nt-22,delta]==q['values'][:4] and delta==min(1,a0,b0)
            assert old[:4]==[0,0,0,0] and old[9]==b0 and old[6]==a0
            pattern=[0,0,0,0,a0,1,a0,1,b0,b0,1,1,max(a0,b0),1+b0,1+a0,2];assert old==pattern
            predicted=[min(1+old[b],old[b|4],old[b|8])-delta for b in range(4)];assert new==predicted==[0,b0-delta,a0-delta,1-delta]
            D=T-C;asks=set(min(C&set(e)) for v in D for e in full if v in e);cost=iso=nonpos=icost=gamma=loss=0
            for idx in q['new_components']:
                c=catalog[idx];mm=tuple(sorted(map(mask,c['edges'])));take=mask(asks&set(c['vertices']));extra=take.bit_count()+cover(tuple(e for e in mm if not e&take)).bit_count()-c['tau']
                cost+=extra;iso+=not c['edges'];gamma+=2*c['W'];loss+=c['L'];occ+=1
                if c['L']<=0:nonpos+=extra
                if not c['edges']:icost+=extra
            assert len(D)-cost==nt-22 and gamma-954+600*(nt-22)==5642 and loss==3074-gamma
            assert [iso,gamma,loss,len(D),cost]==q['values'][4:9] and [nonpos,icost]==q['values'][10:12]
            rootdefect=new[3]-new[1]-new[2];values=[ot,nt,nt-22,delta,iso,gamma,loss,len(D),cost,nonpos,icost]
            choices.append(dict(T=q['T'],old_components=q['old_components'],new_components=q['new_components'],old_four_port=old,new_roots=new,root_joint_defect=rootdefect,values=values))
            key=str(tuple(new));hist[key]+=1;oldhist[str(tuple(old[:4]))]+=1;leafhist[str((a0,b0))]+=1;fulltypes[str(tuple(old))]+=1;realhist[str((r['realized'],tuple(new)))]+=1;defects[str(rootdefect)]+=1
            bad['uniform_canonical_choices']+=new!=[old[b]+int(b==3) for b in range(4)];bad['omitted_delta_entries']+=sum(new[b]!=predicted[b]+delta for b in range(4))
            point=[r['index'],j,q['T'],old,new,delta];witness.setdefault(key,point)
            if r['realized']:real+=1;realwitness.setdefault(key,point)
            total+=1
        assert choices[r['canonical_index']]['T']==a['T'] and choices[r['canonical_index']]['new_roots']==[0,0,0,1]
        cases.append(dict(kind='case',index=r['index'],injection=r['injection'],realized=r['realized'],canonical_index=r['canonical_index'],choices=choices))
    assert hist=={'(0, 0, 0, 1)':5148,'(0, 1, 0, 1)':3582,'(0, 0, 1, 1)':960,'(0, 0, 0, 0)':480} and total==10170 and real==9570 and occ==245820
    assert bad=={'uniform_canonical_choices':5022,'omitted_delta_entries':1920}
    say(kind='setup',ports=PORTS,root_bits=[30,31],catalog_size=703,local_forced_entries=localprofiles,source='audits/phase28-rs0003-leaf-responses/certificates.jsonl',graph_only_control_ports=control_ports,graph_only_control=control)
    for c in catalog:say(**c)
    for c in cases:say(**c)
    say(kind='summary',graphs=336,selections=total,realized_selections=real,graph_only_selections=total-real,catalog_size=703,local_forced_entries=localprofiles,
        old_four_port_checks=16*total,new_root_checks=4*total,new_component_occurrences=occ,old_root_profiles=dict(oldhist),new_root_profiles=dict(hist),leaf_profiles=dict(leafhist),
        old_four_port_types=dict(fulltypes),realized_profiles=dict(realhist),joint_defects=dict(defects),failed_rules=dict(bad),witnesses=witness,realized_witnesses=realwitness,
        ledger=5642,t=9,W=2821,scope='general forced-edge update,conditional private-leaf reduction,and complete finite root profiles;no universal recovery/density or new geometry')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_root_profiles_io.py'))['run'](SELF,emit,{},'certificates')
