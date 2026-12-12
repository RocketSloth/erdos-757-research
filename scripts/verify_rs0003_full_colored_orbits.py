#!/usr/bin/env python3
"""Independent incidence-count refinement, named sets and direct map witnesses."""
from pathlib import Path
from hashlib import sha256
from itertools import combinations
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_full_colored_orbits.py';ALL='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';OLD='audits/phase28-rs0003-all-T-orbits/certificates.jsonl';OLD_PIN='d56369da01a7fddc55d4b98c21b18ee840051b632fe03d23416381085b1b5dd6';CERT='audits/phase28-rs0003-full-colored-orbits/certificates.jsonl';CERT_PIN='df66d24bc6eefc69552f4c6d6f58a22248da4b92a107744a82907de6fa391622'
def say(**r):print(json.dumps(r,sort_keys=True))
def fingerprint(edges):
    unique=set(map(frozenset,edges));minimal=[e for e in unique if not any(f<e for f in unique)];numbers=sorted(sum(2**v for v in e) for e in minimal)
    return sha256((json.dumps(numbers,separators=(',',':'))+'\n').encode()).hexdigest()
def series(E,sets,n):
    # No adjacency array: count colored point/edge incidences afresh at each step.
    labels={t:([1 if v in T else 0 for v in range(n)],[2 for _ in E]) for t,T in sets.items()};out=[];dictionary=[]
    for rnd in range(4):
        vectors={str(t):p+e for t,(p,e) in labels.items()};hist={t:[[c,cs.count(c)] for c in sorted(set(cs))] for t,cs in vectors.items()};out.append(dict(round=rnd,node_colors=len({c for cs in vectors.values() for c in cs}),colors=vectors,histograms=hist,model_classes=len({tuple(map(tuple,h)) for h in hist.values()}),signature_dictionary=dictionary))
        if rnd==3:break
        signatures={}
        for t,(pcolors,ecolors) in labels.items():
            point=[]
            for v,c in enumerate(pcolors):
                counts={}
                for i,e in enumerate(E):
                    if v in e:counts[ecolors[i]]=counts.get(ecolors[i],0)+1
                point.append((c,tuple(k for k,count in sorted(counts.items()) for _ in range(count))))
            edge=[]
            for i,e in enumerate(E):
                counts={}
                for v in e:counts[pcolors[v]]=counts.get(pcolors[v],0)+1
                edge.append((ecolors[i],tuple(k for k,count in sorted(counts.items()) for _ in range(count))))
            signatures[t]=(point,edge)
        keys=sorted(set(s for ps,es in signatures.values() for s in ps+es));dictionary=[[c,list(ns)] for c,ns in keys]
        labels={t:([keys.index(s) for s in ps],[keys.index(s) for s in es]) for t,(ps,es) in signatures.items()}
    return out
def ncomponents(E,n):
    reach=[{v} for v in range(n)]
    for e in E:
        joined=set().union(*(reach[v] for v in e))
        for v in joined:reach[v]=joined
    return len(set(map(frozenset,reach)))
def emit():
    src=[json.loads(s) for s in (ROOT/ALL).read_bytes().splitlines()];prior=[json.loads(s) for s in (ROOT/OLD).read_bytes().splitlines()];cert=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];E=src[0]['full_edges'];ts={r['tid']:r for r in src if r['kind']=='maximum_T'};cases={(r['tid'],r['bits']):r for r in src if r['kind']=='case'};summaries={r['tid']:r for r in src if r['kind']=='T_summary'};maps={int(g):p for g,p in prior[0]['point_maps'].items()};group=prior[0]['group_composition'];known=[r for r in prior if r['kind']=='orbit'];assert len(ts)==45 and len(E)==61 and len(cases)==23040 and len(known)==18 and set(maps)=={5,6,7,8};edgeindex={frozenset(e):i for i,e in enumerate(E)};assert len(edgeindex)==61
    # Reconstruct all named source models and all feasible saved cube witnesses.
    for tid,r in ts.items():
        T=r['T'];assert len(T)==9 and all(sum(v in e for e in E)==3 for v in T) and all(len(set(e)&set(T))<=1 for e in E)
        residual=[e for e in E if all(v not in T for v in e)];attachments=[]
        for v in T:attachments.append(dict(center=v,incident=[dict(edge_index=i,edge=e,pair=sorted(u for u in e if u!=v)) for i,e in enumerate(E) if v in e]))
        assert residual==r['residual_edges'] and attachments==r['attachment_maps'] and r['vertices']==[v for v in range(101) if v not in T]
        for bits in range(512):
            S={v for j,v in enumerate(T) if (bits//2**j)%2};F=[frozenset(e) for e in residual]+[frozenset(u for u in e if u!=v) for v in S for e in E if v in e];q=cases[tid,bits];C=set(q['residual_cover']);FC=set(q['full_cover']);assert fingerprint(F)==q['constraints_sha256_lf'] and len(C)==len(q['residual_cover'])==q['tau'] and not C&set(T) and all(C&e for e in F) and FC==C|(set(T)-S) and len(FC)==len(q['full_cover'])==q['tau']+9-len(S) and all(FC&set(e) for e in E) and q['extra']==q['tau']-r['base_tau']==summaries[tid]['costs'][bits] and q['credit']==len(S)-q['extra'] and summaries[tid]['k']==r['base_tau']-22
    lookup={frozenset(r['T']):t for t,r in ts.items()};actions={};edge_maps={}
    for g,p in maps.items():
        assert len(p)==len(set(p))==101 and set(p)==set(range(101));em=[edgeindex[frozenset(p[v] for v in e)] for e in E];assert set(em)==set(range(61));edge_maps[g]=em
        for tid,r in ts.items():actions[g,tid]=lookup[frozenset(p[v] for v in r['T'])]
    for g,p in maps.items():
        for h,q in maps.items():
            k=group[str((g,h))];assert maps[k]==[p[q[v]] for v in range(101)]
            for tid in ts:assert actions[k,tid]==actions[g,actions[h,tid]]
    Tsets={t:set(r['T']) for t,r in ts.items()};rounds=series(E,Tsets,101);assert [r['node_colors'] for r in rounds]==[3,6,20,78] and [r['model_classes'] for r in rounds]==[1,1,7,18]
    got=[r for r in cert if r['kind']=='refinement'];assert len(got)==4
    for r,q in zip(rounds,got):assert q==dict(kind='refinement',**r)
    setup=dict(kind='setup',full_edges=E,T_rows=[dict(tid=t,T=r['T'],base_tau=r['base_tau'],k=summaries[t]['k']) for t,r in ts.items()],point_maps={str(g):p for g,p in maps.items()},composition=group,rounds=3,points=101,edges=61,incidence_nodes=162,source_cases=23040);assert cert[0]==setup
    for g,p in maps.items():
        for tid in ts:
            target=actions[g,tid]
            for r in rounds:
                a=r['colors'][str(tid)];b=r['colors'][str(target)];assert all(a[v]==b[p[v]] for v in range(101)) and all(a[101+i]==b[101+edge_maps[g][i]] for i in range(61))
    # Direct-image orbit sets; no producer orbit traversal or partition algorithm.
    full=[r for r in cert if r['kind']=='full_orbit'];assert len(full)==18;orbitof={};representatives=[]
    for o,r in zip(known,full):
        rep=o['representative'];members=sorted({actions[g,rep] for g in maps});assert members==o['members'];representatives.append(rep);w={str(t):min(g for g in maps if actions[g,rep]==t) for t in members};expected=dict(kind='full_orbit',oid=o['oid'],representative=rep,members=members,representative_maps=w,histogram=rounds[3]['histograms'][str(rep)]);assert r==expected
        for t in members:assert t not in orbitof;orbitof[t]=o['oid']
    assert set(orbitof)==set(ts);equivalent=0
    for a,b in combinations(ts,2):
        same=rounds[3]['histograms'][str(a)]==rounds[3]['histograms'][str(b)];assert same==(orbitof[a]==orbitof[b]);equivalent+=same
    sep=[]
    for a,b in combinations(representatives,2):
        for r in rounds:
            x=dict(r['histograms'][str(a)]);y=dict(r['histograms'][str(b)]);difference=sorted(c for c in set(x)|set(y) if x.get(c,0)!=y.get(c,0))
            if difference:
                c=difference[0];sep.append(dict(kind='separation',left=a,right=b,round=r['round'],color=c,left_count=x.get(c,0),right_count=y.get(c,0)));break
        else:raise AssertionError((a,b))
    assert [r for r in cert if r['kind']=='separation']==sep and len(sep)==153 and equivalent==54
    control=next(r for r in cert if r['kind']=='controls');revE=[[100-v for v in e] for e in E[::-1]];revT={t:{100-v for v in T} for t,T in Tsets.items()};reverse=series(revE,revT,101);assert series(E,dict(reversed(list(Tsets.items()))),101)==rounds
    for a,b in zip(rounds,reverse):
        assert a['signature_dictionary']==b['signature_dictionary'] and a['histograms']==b['histograms']
        for t in ts:assert b['colors'][str(t)]==a['colors'][str(t)][:101][::-1]+a['colors'][str(t)][101:][::-1]
    c6=[[i,(i+1)%6] for i in range(6)];tri=[[0,1],[1,2],[2,0],[3,4],[4,5],[5,3]];rc=series(c6,{0:set()},6);rt=series(tri,{0:set()},6);assert [r['histograms'] for r in rc]==[r['histograms'] for r in rt] and ncomponents(c6,6)==1 and ncomponents(tri,6)==2;assert control==dict(kind='controls',relabel_vertex_map=list(range(100,-1,-1)),relabel_edge_map=list(range(60,-1,-1)),reversed_model_order=True,cycle=c6,triangles=tri,control_histograms=[r['histograms']['0'] for r in rc],component_counts=[1,2],scope='auxiliary graph-only failure of converse;explicit maps establish sufficiency in target catalog')
    hist={str(b):sum(r['base_tau']==b for r in ts.values()) for b in sorted({r['base_tau'] for r in ts.values()})};assert len({tuple(r['costs']) for r in summaries.values()})==17 and summaries[34]['costs']==summaries[44]['costs'] and orbitof[34]!=orbitof[44]
    expected=dict(kind='summary',T_choices=45,full_colored_orbits=18,orbit_size_histogram={'1':9,'4':9},refinement_rounds=3,node_colors=[3,6,20,78],model_classes=[1,1,7,18],point_edge_labels=29160,representative_separations=153,catalog_pairs=990,equivalent_pairs=54,distinct_pairs=936,explicit_T_maps=180,action_compositions=720,source_activation_cases=23040,ordered_cost_signatures=17,baseline_histogram=hist,full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='complete full colored T-orbit partition for fixed host;not full automorphism-group enumeration,affine symmetry or universal recovery');assert cert[-1]==expected and len(cert)==178
    say(kind='independent_refinement',node_colors=[r['node_colors'] for r in rounds],model_classes=[r['model_classes'] for r in rounds],all_labels_checked=29160,explicit_map_label_images=116640,representative_separations=len(sep),catalog_pairs=990,equivalent_pairs=equivalent)
    say(kind='summary',T_choices=45,full_colored_orbits=18,refinement_rounds=3,source_activation_cases=23040,explicit_T_maps=180,action_compositions=720,full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='independent direct-incidence-count/named-set audit;not human review or formal certification')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_full_colored_orbits_io.py'))['run'](SELF,emit,{OLD:OLD_PIN,CERT:CERT_PIN},'independent')
