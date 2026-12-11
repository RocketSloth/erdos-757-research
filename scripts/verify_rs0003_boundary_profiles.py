#!/usr/bin/env python3
"""Separate edge-intersection matching minima and exhaustive response controls."""
from pathlib import Path
from functools import cache
from collections import Counter
from itertools import product,permutations
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_boundary_profiles.py'
CERT='audits/phase28-rs0003-boundary-profiles/certificates.jsonl';CERT_PIN='020681d2ee8785ce0477b290abd362a500c6c4646070a81cfd5b4314b40e2176'
Z={12,15,18};ORDER=(12,15,18);W=set(range(12,21))|set(range(25,29))|set(range(41,53))|set(range(71,95))
VECTORS={'F':((0,1,1,2,1,2,2,3),(1,1,1,2,1,2,2,3)),
 'E0':((0,0,0,0,0,0,1,1),(0,0,0,1,0,1,1,2)),
 'E1':((0,0,0,1,0,1,1,2),(1,1,1,2,1,2,2,3))}
STATES=0
def say(**r):print(json.dumps(r,sort_keys=True))
@cache
def matching_number(edges):
    global STATES
    if not edges:return 0
    adj=[sum(1<<j for j,f in enumerate(edges) if i!=j and set(e)&set(f)) for i,e in enumerate(edges)]
    # Separate connected edge-intersection components before full-subset tables.
    todo=set(range(len(edges)));total=0
    while todo:
        component={min(todo)};front=list(component)
        while front:
            v=front.pop();new={j for j in todo if adj[v]>>j&1}-component;component|=new;front.extend(new)
        todo-=component;vertices=sorted(component);local=[sum(1<<j for j,w in enumerate(vertices) if adj[v]>>w&1) for v in vertices];dp=[0]*(1<<len(vertices));STATES+=len(dp)
        for s in range(1,len(dp)):
            b=s&-s;i=b.bit_length()-1;r=s^b;best=dp[r];neighbors=local[i]&r
            while neighbors:
                c=neighbors&-neighbors;neighbors-=c;best=max(best,1+dp[r^c])
            dp[s]=best
        total+=dp[-1]
    return total
def minimum(edges,forced=(),banned=()):
    F=set(forced);B=set(banned);assert not F&B
    remain=tuple(sorted(tuple(sorted(set(e)-B)) for e in edges if not set(e)&F))
    if any(not e for e in remain):return None
    counts=Counter(v for e in remain for v in e);assert max(counts.values(),default=0)<=2
    return len(F)+len(remain)-matching_number(remain)
def profiles(record,forced=False):
    vals=record['forced_profile' if forced else 'profile'];witnesses=record['forced_witnesses' if forced else 'witnesses'];edges=record['edges'];vs=set(record['vertices'])
    for s,(value,C) in enumerate(zip(vals,witnesses,strict=True)):
        S={v for j,v in enumerate(ORDER) if s>>j&1};F=S|({55} if forced else set());B=Z-S
        assert minimum(edges,F,B)==value
        if value is None:assert C is None;continue
        assert len(C)==len(set(C))==value and set(C)<=vs and set(C)&Z==S and F<=set(C) and all(set(e)&set(C) for e in edges)
def glue(a,b):return min(a[s]+b[s]-s.bit_count() for s in range(8) if a[s] is not None and b[s] is not None)
def response(kind,b):
    inf=float('inf');q=[inf if v is None else v for v in b]
    if kind=='E1':return 1
    if kind=='F':return int(q[0]<min(q[1:]))
    return int(min(q[3]-2,q[5]-2,q[7]-2)<min(q[0],q[1]-1,q[2]-1,q[4]-1,q[6]-1))
def emit():
    global STATES
    data=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];setup=data[0];summary=data[-1]
    left=[r for r in data if r['kind']=='left'];right=[r for r in data if r['kind']=='right'];cases=[r for r in data if r['kind']=='case'];controls=[r for r in data if r['kind']=='control']
    assert setup['boundary']==list(ORDER) and setup['branch_vertices']==sorted(W) and setup['crossing_edges']==[[1,9,12],[2,15,18]]
    assert len(left)==26 and len(right)==5 and len(cases)==960 and len(controls)==2
    for kind,records in (('left',left),('right',right)):
        for i,r in enumerate(records):
            assert r['id']==i and len(r['vertices'])==(49 if kind=='left' else 45) and len(r['edges'])==(18 if kind=='left' else 15)
            assert all(len(e)==3 and set(e)<=set(r['vertices']) for e in r['edges']);profiles(r)
            if kind=='left':profiles(r,True)
    sources=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-one-spoke-exposure/certificates.jsonl').read_bytes().splitlines()];sources=[r for r in sources if r['kind']=='case']
    hosts=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-leaf-coupling/certificates.jsonl').read_bytes().splitlines()][1:-1]
    expected={(r['index'],q['source_choice']):q for r in sources for q in r['choices'] if q['pattern'] in ('Q-E','Q-F')}
    assert len(sources)==len(hosts)==336 and {tuple(r['injection']) for r in sources}==set(permutations(range(8),3))
    assert {(r['index'],r['source_choice']) for r in cases}==set(expected) and len(expected)==960
    hist=Counter();normalized=Counter();seenleft=set();seenright=set();realized=Counter()
    for c in cases:
        i=c['index'];q=expected[i,c['source_choice']];h=hosts[i];T=set(c['T']);a=left[c['left']];b=right[c['right']];seenleft.add(c['left']);seenright.add(c['right'])
        assert c['T']==q['T'] and c['injection']==sources[i]['injection']==h['injection'] and c['realized']==sources[i]['realized']==(h['source_chart'] is not None) and c['fixed_index']==q['fixed_index'] and c['pattern']==q['pattern']
        es=h['original_edges'];branch=[e for e in es if set(e)<=W];outer=[e for e in es if not set(e)<=W]
        assert len(branch)==27 and len(outer)==33 and {tuple(e) for e in outer if set(e)&W}=={(1,9,12),(2,15,18)}
        actualA=[e for e in outer if not set(e)&T];actualB=[e for e in branch if not set(e)&T]
        assert a['vertices']==sorted((set(range(100))-W-T)|Z) and b['vertices']==sorted(W-T) and set(a['vertices'])&set(b['vertices'])==Z
        assert set(map(frozenset,actualA))==set(map(frozenset,a['edges'])) and set(map(frozenset,actualB))==set(map(frozenset,b['edges']))
        assert len(T)==9 and all(len(T&set(e))<=1 for e in es) and all(Counter(v for e in es for v in e)[v]==3 for v in T)
        tau=minimum(actualA+actualB);forced=minimum(actualA+actualB,(55,));assert tau==c['old_tau']==q['inherited_old_tau']==q['inherited_new_tau'] and forced==c['forced_tau'] and forced-tau==c['extra']==q['extra']
        assert tau==glue(a['profile'],b['profile']) and forced==glue(a['forced_profile'],b['profile']) and c['inherited_full_ledger']==q['inherited_full_ledger']==5642
        remaining=[e for e in es[55:] if not T&set(e)];assert len(remaining)==1;has=29 in remaining[0];assert c['core_contains29']==has
        kind='F' if c['pattern']=='Q-F' else 'E1' if has else 'E0';k=min(a['profile']);actual=(tuple(v-k for v in a['profile']),tuple(v-k for v in a['forced_profile']));assert actual==VECTORS[kind] and k==(14 if kind=='E0' else 13)
        assert response(kind,b['profile'])==c['extra'];normalized[kind,actual[0],actual[1]]+=1;hist[c['pattern'],c['fixed_index'],has,c['extra']]+=1;realized[c['realized'],c['extra']]+=1
        assert b['profile']==([15]*8 if c['fixed_index']==4 else [12+s.bit_count() for s in range(8)])
    assert seenleft==set(range(26)) and seenright==set(range(5))
    for c in controls:
        a=left[c['left']];b=right[c['comparison_right']];aux=dict(edges=c['branch_edges'],vertices=sorted(Z|{v for e in c['branch_edges'] for v in e}),profile=c['branch_profile'],witnesses=c['branch_witnesses']);profiles(aux)
        assert c['branch_edges'][-3:]==[[101,102,103],[104,105,106],[107,108,109]] and aux['profile']==[15+s.bit_count() for s in range(8)] and min(aux['profile'])==min(b['profile'])==c['scalar_minimum']==15
        actual=[minimum(a['edges']+edges,(55,))-minimum(a['edges']+edges) for edges in (aux['edges'],b['edges'])];assert actual==c['responses']==([0,1] if c['pattern']=='Q-E' else [1,0])
    inf=next(r for r in data if r['kind']=='infeasibility_control');assert inf['profile']==[None,1,1,2,1,2,2,3];profiles(dict(vertices=list(ORDER),**inf))
    # Numeric auxiliary profiles need not be realizable; infinity included explicitly.
    count=0
    for b in product((None,0,1,2),repeat=8):
        if all(v is None for v in b):continue
        for kind,(a,f) in VECTORS.items():assert glue(f,b)-glue(a,b)==response(kind,b);count+=1
    assert count==196605 and summary['normalized']=={str(k):v for k,v in normalized.items()} and summary['histogram']=={str(k):v for k,v in hist.items()}
    assert sum(r['extra']==0 for r in cases)==288 and sum(r['extra']==0 for r in cases if r['pattern']=='Q-E')==192 and sum(r['extra']==0 for r in cases if r['pattern']=='Q-F')==96
    for key,value in {'occurrences':960,'free':288,'costly':672,'QE_free':192,'QF_free':96,'left_count':26,'right_count':5,'controls':2,'inherited_full_ledger':5642,'t':9}.items():assert summary[key]==value,key
    say(kind='summary',occurrences=960,free=288,costly=672,left_catalogs=26,right_catalogs=5,exact_profile_constraints=456,matching_subset_states=STATES,numeric_profile_controls=count,auxiliary_graph_controls=2,infeasibility_controls=1,realized_states={str(k):v for k,v in realized.items()},inherited_full_ledger=5642,t=9,scope='general gluing/marginal proof;finite source profiles;AI separate implementation;no arithmetic/global-host extension')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_boundary_profiles_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
