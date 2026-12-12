#!/usr/bin/env python3
"""Shared canonical adjacency refinement and explicit full colored orbit proof."""
from pathlib import Path
from collections import Counter
from hashlib import sha256
from itertools import combinations
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_full_colored_orbits.py';ALL='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';OLD='audits/phase28-rs0003-all-T-orbits/certificates.jsonl';OLD_PIN='d56369da01a7fddc55d4b98c21b18ee840051b632fe03d23416381085b1b5dd6'
def say(**r):print(json.dumps(r,sort_keys=True))
def mask(V):return sum(1<<v for v in set(V))
def fingerprint(x):return sha256((json.dumps(x,separators=(',',':'))+'\n').encode()).hexdigest()
def normalized(E):
    out=[]
    for e in sorted(set(E),key=lambda e:(e.bit_count(),e)):
        if not any(e&f==f for f in out):out.append(e)
    return tuple(sorted(out))
def adjacency(E,n):
    A=[[] for _ in range(n+len(E))]
    for i,e in enumerate(E):
        for v in e:A[v].append(n+i);A[n+i].append(v)
    return A
def refinement(A,selected,n,rounds=3):
    C={t:[int(v in T) for v in range(n)]+[2]*(len(A)-n) for t,T in selected.items()};out=[];palette=[]
    for rnd in range(rounds+1):
        hist={t:sorted(Counter(c).items()) for t,c in C.items()};out.append(dict(round=rnd,node_colors=len({x for c in C.values() for x in c}),colors={str(t):c for t,c in C.items()},histograms={str(t):h for t,h in hist.items()},model_classes=len({tuple(h) for h in hist.values()}),signature_dictionary=palette))
        if rnd==rounds:break
        signatures={t:[(c[v],tuple(sorted(c[u] for u in A[v]))) for v in range(len(A))] for t,c in C.items()};palette=sorted({s for ss in signatures.values() for s in ss});lookup={s:i for i,s in enumerate(palette)};C={t:[lookup[s] for s in ss] for t,ss in signatures.items()}
    return out
def components(E,n):
    todo=set(range(n));out=0
    while todo:
        seen={min(todo)};front=list(seen)
        while front:
            v=front.pop();new={u for e in E if v in e for u in e}-seen;seen|=new;front.extend(new)
        todo-=seen;out+=1
    return out
def emit():
    src=[json.loads(s) for s in (ROOT/ALL).read_bytes().splitlines()];old=[json.loads(s) for s in (ROOT/OLD).read_bytes().splitlines()];E=src[0]['full_edges'];ts={r['tid']:r for r in src if r['kind']=='maximum_T'};cases={(r['tid'],r['bits']):r for r in src if r['kind']=='case'};summaries={r['tid']:r for r in src if r['kind']=='T_summary'};maps={int(g):p for g,p in old[0]['point_maps'].items()};group=old[0]['group_composition'];orbits=[r for r in old if r['kind']=='orbit'];assert len(E)==61 and len(ts)==45 and len(cases)==23040 and len(orbits)==18 and set(maps)=={5,6,7,8};edges=set(map(frozenset,E));lookup={tuple(r['T']):t for t,r in ts.items()};actions={};A=adjacency(E,101);assert len(A)==162
    for g,p in maps.items():assert sorted(p)==list(range(101)) and {frozenset(p[v] for v in e) for e in E}==edges
    for g,p in maps.items():
        for t,r in ts.items():actions[g,t]=lookup[tuple(sorted(p[v] for v in r['T']))]
    for g in maps:
        for h in maps:
            gh=group[str((g,h))];assert all(maps[gh][v]==maps[g][maps[h][v]] for v in range(101))
            for t in ts:assert actions[gh,t]==actions[g,actions[h,t]]
    for tid,r in ts.items():
        T=r['T'];res=[e for e in E if not set(e)&set(T)];attachments=[dict(center=t,incident=[dict(edge_index=i,edge=e,pair=sorted(set(e)-{t})) for i,e in enumerate(E) if t in e]) for t in T];assert res==r['residual_edges'] and attachments==r['attachment_maps'] and len(T)==9 and all(len(A[t])==3 for t in T) and all(len(set(e)&set(T))<=1 for e in E) and r['vertices']==sorted(set(range(101))-set(T))
        for bits in range(512):
            S={v for j,v in enumerate(T) if bits>>j&1};F=normalized([*(mask(e) for e in res),*(mask(q['pair']) for a in attachments if a['center'] in S for q in a['incident'])]);q=cases[tid,bits];C=mask(q['residual_cover']);FC=mask(q['full_cover']);assert fingerprint(F)==q['constraints_sha256_lf'] and C.bit_count()==q['tau'] and not C&mask(T) and all(e&C for e in F) and FC==C|mask(set(T)-S) and FC.bit_count()==q['tau']+9-len(S) and all(mask(e)&FC for e in E) and q['extra']==q['tau']-r['base_tau']==summaries[tid]['costs'][bits] and q['credit']==len(S)-q['extra'] and summaries[tid]['k']==9-(31-r['base_tau'])
    selected={t:r['T'] for t,r in ts.items()};rounds=refinement(A,selected,101);assert [r['node_colors'] for r in rounds]==[3,6,20,78] and [r['model_classes'] for r in rounds]==[1,1,7,18];assert rounds==refinement(A,dict(reversed(list(selected.items()))),101)
    say(kind='setup',full_edges=E,T_rows=[dict(tid=t,T=r['T'],base_tau=r['base_tau'],k=summaries[t]['k']) for t,r in ts.items()],point_maps={str(g):p for g,p in maps.items()},composition=group,rounds=3,points=101,edges=61,incidence_nodes=162,source_cases=23040)
    for r in rounds:say(kind='refinement',**r)
    orbitof={};reps=[]
    for o in orbits:
        rep=o['representative'];members=sorted({actions[g,rep] for g in maps});assert members==o['members'];reps.append(rep);witnesses={str(t):min(g for g in maps if actions[g,rep]==t) for t in members}
        for t in members:orbitof[t]=o['oid'];assert rounds[3]['histograms'][str(t)]==rounds[3]['histograms'][str(rep)]
        say(kind='full_orbit',oid=o['oid'],representative=rep,members=members,representative_maps=witnesses,histogram=rounds[3]['histograms'][str(rep)])
    equivalent=0
    for a,b in combinations(ts,2):
        same=rounds[3]['histograms'][str(a)]==rounds[3]['histograms'][str(b)];assert same==(orbitof[a]==orbitof[b]);equivalent+=same
    for a,b in combinations(reps,2):
        witness=None
        for r in rounds:
            x=dict(r['histograms'][str(a)]);y=dict(r['histograms'][str(b)])
            diff=[c for c in sorted(set(x)|set(y)) if x.get(c,0)!=y.get(c,0)]
            if diff:witness=dict(round=r['round'],color=diff[0],left_count=x.get(diff[0],0),right_count=y.get(diff[0],0));break
        assert witness;say(kind='separation',left=a,right=b,**witness)
    reverseE=[[100-v for v in e] for e in reversed(E)];reverseT={t:[100-v for v in T] for t,T in selected.items()};rr=refinement(adjacency(reverseE,101),reverseT,101)
    for r,q in zip(rounds,rr):
        assert r['signature_dictionary']==q['signature_dictionary'] and r['histograms']==q['histograms']
        for t in ts:assert q['colors'][str(t)][:101]==list(reversed(r['colors'][str(t)][:101])) and q['colors'][str(t)][101:]==list(reversed(r['colors'][str(t)][101:]))
    c6=[[i,(i+1)%6] for i in range(6)];tri=[[0,1],[1,2],[2,0],[3,4],[4,5],[5,3]];rc=refinement(adjacency(c6,6),{0:[]},6);rt=refinement(adjacency(tri,6),{0:[]},6);assert [r['histograms'] for r in rc]==[r['histograms'] for r in rt] and components(c6,6)==1 and components(tri,6)==2;say(kind='controls',relabel_vertex_map=list(reversed(range(101))),relabel_edge_map=list(reversed(range(61))),reversed_model_order=True,cycle=c6,triangles=tri,control_histograms=[r['histograms']['0'] for r in rc],component_counts=[1,2],scope='auxiliary graph-only failure of converse;explicit maps establish sufficiency in target catalog')
    assert equivalent==54 and len({tuple(r['costs']) for r in summaries.values()})==17 and summaries[34]['costs']==summaries[44]['costs'] and orbitof[34]!=orbitof[44];say(kind='summary',T_choices=45,full_colored_orbits=18,orbit_size_histogram={'1':9,'4':9},refinement_rounds=3,node_colors=[3,6,20,78],model_classes=[1,1,7,18],point_edge_labels=29160,representative_separations=153,catalog_pairs=990,equivalent_pairs=54,distinct_pairs=936,explicit_T_maps=180,action_compositions=720,source_activation_cases=23040,ordered_cost_signatures=17,baseline_histogram=dict(Counter(r['base_tau'] for r in ts.values())),full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='complete full colored T-orbit partition for fixed host;not full automorphism-group enumeration,affine symmetry or universal recovery')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_full_colored_orbits_io.py'))['run'](SELF,emit,{OLD:OLD_PIN},'certificates')
