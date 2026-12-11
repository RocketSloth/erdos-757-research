#!/usr/bin/env python3
"""Independent exact matching tables,full selection census and arbitrary profiles."""
from pathlib import Path
from functools import cache
from itertools import combinations,product,permutations
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_joint_boundary.py'
CERT='audits/phase28-rs0003-joint-boundary/certificates.jsonl';CERT_PIN='591a3408774083d09141a65dcb0a9bda07ff3b6aed4fa06e12b5cfeef5245d0d'
SOURCE='audits/phase28-rs0003-four-port-structure/certificates.jsonl';HOSTS='audits/phase28-rs0003-leaf-coupling/certificates.jsonl'
Z=(12,15,18);LEAVES=(53,55);W=set(range(12,21))|set(range(25,29))|set(range(41,53))|set(range(71,95));FV={13,14,16,17,19,20,25,26,27,28}
CORE=((0,1,2),(2,3,4),(1,4,5),(3,5,6),(0,6,7));P=(21,7,30);Q=(21,10,31)
GADGET=((30,53,54),(31,55,56),P,Q,(23,7,36),(36,61,62),(24,10,40),(40,69,70))
G=(0,0,0,0,0,0,1,1);H=(0,0,0,1,0,1,1,2);C=(0,1,1,2,1,2,2,3);D=(1,1,1,2,1,2,2,3)
def plus(a):return tuple(v+1 for v in a)
TYPES=((G,G,G,G),(G,G,plus(G),plus(G)),(H,H,H,H),(H,H,plus(H),plus(H)),(C,C,D,D),(G,G,H,H),(G,plus(G),G,plus(G)),(G,plus(G),plus(G),plus(G)),(H,plus(H),H,plus(H)))
STATES=0;SELECTION_STATES=0
def say(**r):print(json.dumps(r,sort_keys=True))
def components(vertices,edges):
    adj={v:set() for v in vertices}
    for e in edges:
        for v in e:adj[v].update(set(e)-{v})
    todo=set(vertices);out=[]
    while todo:
        seen={min(todo)};front=list(seen)
        while front:
            v=front.pop();new=adj[v]-seen;seen|=new;front.extend(new)
        todo-=seen;out.append(sorted(seen))
    return out
@cache
def mu(edges):
    global STATES
    adj=[sum(1<<j for j,f in enumerate(edges) if j!=i and set(e)&set(f)) for i,e in enumerate(edges)];dp=[0]*(1<<len(edges));STATES+=len(dp)
    for s in range(1,len(dp)):
        b=s&-s;i=b.bit_length()-1;r=s^b;value=dp[r];neighbors=adj[i]&r
        while neighbors:
            c=neighbors&-neighbors;neighbors-=c;value=max(value,1+dp[r^c])
        dp[s]=value
    return dp[-1]
@cache
def cover_minimum(remaining):
    if not remaining:return 0
    if any(not e for e in remaining):return None
    vertices={v for e in remaining for v in e};assert max(Counter(v for e in remaining for v in e).values())<=2
    total=0
    for vs in components(vertices,remaining):
        es=tuple(e for e in remaining if set(e)<=set(vs));total+=len(es)-mu(es)
    return total
def minimum(edges,forced=(),banned=()):
    F=set(forced);B=set(banned);assert not F&B
    remaining=tuple(sorted(tuple(sorted(set(e)-B)) for e in edges if not set(e)&F));n=cover_minimum(remaining)
    return None if n is None else len(F)+n
def verify_profiles(record,left=True):
    rows=record['profiles'] if left else [record['profile']];witnesses=record['witnesses'] if left else [record['witnesses']];vs=set(record['vertices']);es=record['edges']
    for r,(row,wrow) in enumerate(zip(rows,witnesses,strict=True)):
        F={v for j,v in enumerate(LEAVES) if r>>j&1};assert len(row)==len(wrow)==8
        for s,(value,C0) in enumerate(zip(row,wrow,strict=True)):
            S={v for j,v in enumerate(Z) if s>>j&1};assert minimum(es,F|S,set(Z)-S)==value
            if value is None:assert C0 is None;continue
            assert len(C0)==len(set(C0))==value and F|S<=set(C0)<=vs and set(C0)&set(Z)==S and all(set(e)&set(C0) for e in es)
def glue(rows,b):return [min(row[s]+b[s]-s.bit_count() for s in range(8) if row[s] is not None and b[s] is not None) for row in rows]
def full_maxima(es):
    global SELECTION_STATES
    d=Counter(v for e in es for v in e);vertices=sorted(v for v,n in d.items() if n==3);conflict=[sorted(set(e)&set(vertices)) for e in es];local=[]
    for vs in components(vertices,conflict):
        adj=[sum(1<<j for j,w in enumerate(vs) if v!=w and any(v in e and w in e for e in es)) for v in vs];valid=[False]*(1<<len(vs));valid[0]=True;best=0;maxima=[];SELECTION_STATES+=len(valid)
        for s in range(len(valid)):
            if s:
                b=s&-s;i=b.bit_length()-1;r=s^b;valid[s]=valid[r] and not adj[i]&r
            if not valid[s]:continue
            size=s.bit_count()
            if size>best:best=size;maxima=[]
            if size==best:maxima.append([v for j,v in enumerate(vs) if s>>j&1])
        local.append(dict(vertices=vs,alpha=best,maxima=maxima))
    assert sum(r['alpha'] for r in local)==9
    return local,[sorted(sum(q,[])) for q in product(*(r['maxima'] for r in local))]
def emit():
    data=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];setup=data[0];summary=data[-1];left=[r for r in data if r['kind']=='left'];right=[r for r in data if r['kind']=='right'];types=[r for r in data if r['kind']=='type'];cases=[r for r in data if r['kind']=='case'];controls=[r for r in data if r['kind']=='control']
    assert setup['boundary']==list(Z) and setup['leaves']==list(LEAVES) and setup['branch_vertices']==sorted(W) and setup['gadget_edges']==list(map(list,GADGET))
    assert len(left)==720 and len(right)==5 and len(types)==9 and len(cases)==10170 and len(controls)==2
    assert [r['id'] for r in types]==list(range(9)) and tuple(tuple(tuple(row) for row in r['normalized']) for r in types)==TYPES
    lemma=next(r for r in data if r['kind']=='selection_lemma');assert lemma['remaining_tree']==[4,5,8,11,22,23,24] and lemma['center_bounds']==[5,3,4,3,4,4,4,4] and len(lemma['atlas'])==128
    for records,isleft in ((left,True),(right,False)):
        for i,r in enumerate(records):
            assert r['id']==i and r['vertices']==sorted(set(r['vertices'])) and len(r['vertices'])==(49 if isleft else 45) and len(r['edges'])==(18 if isleft else 15)
            assert all(len(e)==3 and set(e)<=set(r['vertices']) for e in r['edges']);verify_profiles(r,isleft)
            if isleft:
                assert r['base']==min(r['profiles'][0]) and tuple(tuple(v-r['base'] for v in row) for row in r['profiles'])==TYPES[r['type']]
                p,q=int(list(P) in r['edges']),int(list(Q) in r['edges']);assert r['spokes']==[p,q];rows=r['profiles']
                for spoke,completion,leaf in ((p,(30,53,54),53),(q,(31,55,56),55)):
                    if not spoke:assert [e for e in r['edges'] if set(e)&set(completion)]==[list(completion)]
                if p and q:
                    gv=set().union(*map(set,GADGET));actual=next(vs for vs in components(r['vertices'],r['edges']) if 21 in vs)
                    assert set(actual)==gv and not gv&set(Z) and {frozenset(e) for e in r['edges'] if set(e)<=gv}==set(map(frozenset,GADGET))
                    assert [minimum(GADGET,[v for j,v in enumerate(LEAVES) if b>>j&1]) for b in range(4)]==[4,5,5,5]
                for s in range(8):
                    dif=[row[s]-rows[0][s] for row in rows]
                    if not p:assert dif[1]==0 and dif[3]==dif[2]
                    if not q:assert dif[2]==0 and dif[3]==dif[1]
                    if p and q:assert dif==[0,1,1,1]
    src=[json.loads(s) for s in (ROOT/SOURCE).read_bytes().splitlines()];sources=[r for r in src if r['kind']=='case'];hosts=[json.loads(s) for s in (ROOT/HOSTS).read_bytes().splitlines()][1:-1]
    bounds=[-1]*8;winners=[]
    for bits,r in enumerate(lemma['atlas']):
        X={v for j,v in enumerate(lemma['remaining_tree']) if bits>>j&1};legal=all(len(X&set(e))<=1 for e in src[0]['base_edges']);available=[v for v in (29,32,35) if not any(v in e and X&set(e) for e in src[0]['base_edges'])];score=len(X)+min(2,len(available)) if legal else None;center_mask=sum(1<<j for j,v in enumerate((22,23,24)) if v in X)
        assert r==dict(tree=sorted(X),independent=legal,eligible_core=available,score=score,center_mask=center_mask)
        if legal:bounds[center_mask]=max(bounds[center_mask],score)
        if score==5:winners.append(sorted(X))
    assert bounds==[5,3,4,3,4,4,4,4] and winners==[[5,8,11]] and lemma['gadget_tau']==[4,5,5,5]
    for b,C0 in enumerate(lemma['gadget_covers']):
        F={v for j,v in enumerate(LEAVES) if b>>j&1};assert len(C0)==len(set(C0))==minimum(GADGET,F)==lemma['gadget_tau'][b] and F<=set(C0) and all(set(e)&set(C0) for e in GADGET)
    assert len(sources)==len(hosts)==336 and {tuple(r['injection']) for r in sources}==set(permutations(range(8),3))
    expected={};subsets=0
    for r,h in zip(sources,hosts,strict=True):
        assert r['index']==h['index'] and r['injection']==h['injection'];es=h['original_edges'];assert es[:55]==src[0]['base_edges'];inj=r['injection'];mapping=dict(zip(inj,(29,32,35)));mapping.update({v:95+j for j,v in enumerate(v for v in range(8) if v not in inj)})
        assert es[55:]==[[mapping[v] for v in e] for e in CORE]
        local,maxima=full_maxima(es);assert local==r['local_maxima'] and maxima==[q['T'] for q in r['choices']]
        for j,q in enumerate(r['choices']):expected[r['index'],j]=q
    assert {(c['index'],c['source_choice']) for c in cases}==set(expected) and len(expected)==10170
    hist=Counter();thist=Counter();spokes=Counter();roots=Counter();real=Counter();baseline=Counter();usedl=set();usedr=set();oldroots=Counter();newtauhist=Counter()
    for c in cases:
        i=c['index'];q=expected[i,c['source_choice']];h=hosts[i];a=left[c['left']];b=right[c['right']];T=set(c['T']);es=h['original_edges'];usedl.add(c['left']);usedr.add(c['right'])
        assert c['T']==q['T'] and c['injection']==sources[i]['injection']==h['injection'] and c['realized']==sources[i]['realized']==(h['source_chart'] is not None) and len(T)==9 and len(T&FV)==4
        A=[e for e in es if not set(e)<=W and not T&set(e)];B=[e for e in es if set(e)<=W and not T&set(e)];residual=A+B
        assert a['vertices']==sorted((set(range(100))-W-T)|set(Z)) and b['vertices']==sorted(W-T) and set(a['vertices'])&set(b['vertices'])==set(Z)
        assert set(map(frozenset,a['edges']))==set(map(frozenset,A)) and set(map(frozenset,b['edges']))==set(map(frozenset,B)) and len(residual)==33
        assert b['profile'] in ([15]*8,[12+s.bit_count() for s in range(8)])
        values=[minimum(residual,[v for j,v in enumerate(LEAVES) if r>>j&1]) for r in range(4)];assert values==glue(a['profiles'],b['profile']);tau=values[0];extra=[v-tau for v in values]
        assert tau==q['old_tau']==c['old_tau'] and extra==c['excess']==[q['old_four_port'][x] for x in (0,4,8,12)] and extra[3]==max(extra[1:3])
        p,qq=a['spokes'];assert q['spokes']==a['spokes']
        if p and qq:assert T-FV=={5,8,11,29,32}
        # Freshly recover old zero root costs and actual post-edge root profiles.
        before=[minimum(residual,[v for j,v in enumerate((30,31)) if r>>j&1])-tau for r in range(4)];assert before==[0]*4
        added=residual+[[53,55,100]];aftervalues=[minimum(added,[v for j,v in enumerate((30,31)) if r>>j&1]) for r in range(4)];nt=aftervalues[0];delta=nt-tau;newroots=[v-nt for v in aftervalues]
        assert delta==c['delta']==min(1,extra[1],extra[2]) and nt==q['inherited_new_tau'] and newroots==c['new_roots']==[0,extra[2]-delta,extra[1]-delta,1-delta]
        assert c['inherited_full_ledger']==q['inherited_full_ledger']==(19796-600*nt)-954+600*(nt-22)==5642
        hist[tuple(extra)]+=1;thist[a['type']]+=1;spokes[tuple(a['spokes'])]+=1;roots[tuple(newroots)]+=1;real[c['realized']]+=1;baseline[delta]+=1;oldroots[tuple(before)]+=1;newtauhist[nt]+=1
    assert usedl==set(range(720)) and usedr==set(range(5)) and hist=={(0,0,0,0):5148,(0,0,1,1):3582,(0,1,0,1):960,(0,1,1,1):480} and baseline=={0:9690,1:480}
    for c,expected_extra in zip(controls,((0,0,0,1),(0,1,1,2)),strict=True):
        es=c['edges'];assert all(len(e)==3 for e in es) and all(len(set(e)&set(f))<=1 for e,f in combinations(es,2));assert max(Counter(v for e in es for v in e).values())<=2;verify_profiles(c)
        values=[minimum(es,[v for j,v in enumerate(LEAVES) if r>>j&1]) for r in range(4)];extra=tuple(v-values[0] for v in values);assert values==c['values']==glue(c['profiles'],c['right_profile']) and extra==expected_extra==tuple(c['excess'])
    count=0
    for b in product((None,0,1,2),repeat=8):
        if all(v is None for v in b):continue
        for rows in TYPES:
            values=glue(rows,b);extra=[v-values[0] for v in values];assert extra[3]==max(extra[1:3]);count+=1
    assert count==589815
    for field,counter in (('excess_states',hist),('type_occurrences',thist),('spoke_states',spokes),('new_root_profiles',roots)):assert summary[field]=={str(k):v for k,v in counter.items()},field
    for key,value in {'hosts':336,'selections':10170,'left_count':720,'right_count':5,'type_count':9,'realized_selections':9570,'graph_only_selections':600,'controls':2,'inherited_full_ledger':5642,'t':9}.items():assert summary[key]==value,key
    say(kind='summary',hosts=336,selections=10170,left_catalogs=720,right_catalogs=5,normalized_types=9,exact_profile_constraints=23080,matching_subset_states=STATES,selection_subsets=SELECTION_STATES,numeric_branch_controls=count,auxiliary_graph_controls=2,baseline_states={str(k):v for k,v in baseline.items()},old_root_profiles={str(k):v for k,v in oldroots.items()},new_root_profiles={str(k):v for k,v in roots.items()},new_tau_histogram={str(k):v for k,v in newtauhist.items()},inherited_full_ledger=5642,t=9,scope='general gluing;conditional template joint=max for any branch;finite AI separate computation;not unrestricted recovery or new geometry')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_joint_boundary_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
