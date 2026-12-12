#!/usr/bin/env python3
"""Exact cost-level invariants and prefix-pruned center bijection construction."""
from pathlib import Path
from collections import Counter
from hashlib import sha256
from itertools import combinations
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_cost_isomorphism.py';ALL='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';FULL='audits/phase28-rs0003-full-colored-orbits/certificates.jsonl'
def say(**r):print(json.dumps(r,sort_keys=True))
def mask(V):return sum(1<<v for v in set(V))
def fingerprint(x):return sha256((json.dumps(x,separators=(',',':'))+'\n').encode()).hexdigest()
def normal(E):
    out=[]
    for e in sorted(set(E),key=lambda e:(e.bit_count(),e)):
        if not any(e&f==f for f in out):out.append(e)
    return tuple(sorted(out))
def histogram(f):return [[k,c,n] for (k,c),n in sorted(Counter((s.bit_count(),c) for s,c in enumerate(f)).items())]
def profile(f,v):return tuple(sorted(Counter((s.bit_count(),c) for s,c in enumerate(f) if s>>v&1).items()))
def find(f,g):
    domains=[[v for v in range(9) if profile(f,u)==profile(g,v)] for u in range(9)];nodes=0
    def visit(p,images,used):
        nonlocal nodes
        nodes+=1
        if len(p)==9:return p
        u=len(p)
        for v in domains[u]:
            if v in used:continue
            new=[s|(1<<v) for s in images]
            if all(f[(1<<u)+i]==g[s] for i,s in enumerate(new)):
                answer=visit(p+[v],images+new,used|{v})
                if answer is not None:return answer
        return None
    assert f[0]==g[0];p=visit([],[0],set());assert p is not None;return p,nodes
def mapped(p,s):return sum(1<<p[j] for j in range(len(p)) if s>>j&1)
def components(E,n):
    todo=set(range(n));out=0
    while todo:
        seen={min(todo)};front=list(seen)
        while front:
            v=front.pop();new={u for e in E if v in e for u in e}-seen;seen|=new;front.extend(new)
        todo-=seen;out+=1
    return out
def emit():
    src=[json.loads(s) for s in (ROOT/ALL).read_bytes().splitlines()];full=[json.loads(s) for s in (ROOT/FULL).read_bytes().splitlines()];E=src[0]['full_edges'];ts={r['tid']:r for r in src if r['kind']=='maximum_T'};cases={(r['tid'],r['bits']):r for r in src if r['kind']=='case'};summaries={r['tid']:r for r in src if r['kind']=='T_summary'};hostclasses=[r for r in full if r['kind']=='full_orbit'];reps=[r['representative'] for r in hostclasses];assert len(ts)==45 and len(cases)==23040 and len(hostclasses)==18 and len(E)==61
    costs={};hist={}
    for tid,r in ts.items():
        T=r['T'];res=[e for e in E if not set(e)&set(T)];attachments=[dict(center=t,incident=[dict(edge_index=i,edge=e,pair=sorted(set(e)-{t})) for i,e in enumerate(E) if t in e]) for t in T];assert res==r['residual_edges'] and attachments==r['attachment_maps'] and len(T)==9 and all(sum(t in e for e in E)==3 for t in T) and all(len(set(e)&set(T))<=1 for e in E) and r['vertices']==sorted(set(range(101))-set(T));costs[tid]=[]
        for s in range(512):
            S={v for j,v in enumerate(T) if s>>j&1};F=normal([*(mask(e) for e in res),*(mask(q['pair']) for a in attachments if a['center'] in S for q in a['incident'])]);q=cases[tid,s];C=mask(q['residual_cover']);FC=mask(q['full_cover']);assert fingerprint(F)==q['constraints_sha256_lf'] and C.bit_count()==q['tau'] and not C&mask(T) and all(e&C for e in F) and FC==C|mask(set(T)-S) and FC.bit_count()==q['tau']+9-len(S) and all(mask(e)&FC for e in E) and q['extra']==q['tau']-r['base_tau']==summaries[tid]['costs'][s] and q['credit']==len(S)-q['extra'];costs[tid].append(q['extra'])
        hist[tid]=histogram(costs[tid]);assert summaries[tid]['k']==r['base_tau']-22
    keys=sorted({tuple(map(tuple,h)) for h in hist.values()});classes=sorted(([t for t in ts if tuple(map(tuple,hist[t]))==key] for key in keys),key=lambda members:members[0]);classof={t:i for i,members in enumerate(classes) for t in members};assert len(classes)==16 and len({tuple(f) for f in costs.values()})==17
    say(kind='setup',representatives=reps,host_classes=hostclasses,models=[dict(tid=t,T=r['T'],base_tau=r['base_tau'],k=summaries[t]['k'],costs=costs[t],histogram=hist[t]) for t,r in ts.items()],points=101,edges=61,source_cases=23040,maximum_permutations_per_pair=362880)
    for i,members in enumerate(classes):say(kind='cost_class',cid=i,representative=members[0],members=members,histogram=hist[members[0]])
    nodes=0;different_order=[]
    for members in classes:
        a=members[0]
        for b in members:
            p,n=find(costs[a],costs[b]);nodes+=n;mm=[mapped(p,s) for s in range(512)];assert sorted(p)==list(range(9)) and sorted(mm)==list(range(512));rows=[]
            for s,t in enumerate(mm):
                x=cases[a,s];y=cases[b,t];assert x['extra']==y['extra'] and x['credit']==y['credit'] and s.bit_count()==t.bit_count() and y['tau']-x['tau']==ts[b]['base_tau']-ts[a]['base_tau'];rows.append([s,t,x['extra'],x['credit']])
            assert ts[a]['base_tau']==ts[b]['base_tau'] and summaries[a]['k']==summaries[b]['k'];raw=sum(x!=y for x,y in zip(costs[a],costs[b]));different_order.append(dict(source=a,target=b,mismatch_count=raw)) if raw else None;say(kind='class_map',source=a,target=b,permutation=p,mask_map=mm,paired_cost_credit=rows,source_baseline=ts[a]['base_tau'],target_baseline=ts[b]['base_tau'],search_nodes=n,raw_order_mismatches=raw)
    positive=[];negative=0
    for a,b in combinations(reps,2):
        if hist[a]==hist[b]:
            p,n=find(costs[a],costs[b]);mm=[mapped(p,s) for s in range(512)];assert all(costs[a][s]==costs[b][t] and cases[a,s]['credit']==cases[b,t]['credit'] for s,t in enumerate(mm));positive.append([a,b]);say(kind='representative_pair',left=a,right=b,equivalent=True,permutation=p,mask_map=mm)
        else:
            x={(k,c):n for k,c,n in hist[a]};y={(k,c):n for k,c,n in hist[b]};cell=next(q for q in sorted(set(x)|set(y)) if x.get(q,0)!=y.get(q,0));negative+=1;say(kind='representative_pair',left=a,right=b,equivalent=False,size=cell[0],cost=cell[1],left_count=x.get(cell,0),right_count=y.get(cell,0))
    assert positive==[[4,28],[34,44]] and negative==151;equivalent=sum(classof[a]==classof[b] for a,b in combinations(ts,2));assert equivalent==56
    weights=[0,1,2,3];swapped=[0,2,1,3];swapmap=[mapped([1,0],s) for s in range(4)];assert weights!=swapped and all(weights[s]==swapped[t] for s,t in enumerate(swapmap));one=[s.bit_count() for s in range(4)];two=[2*x for x in one];assert [s for s,c in enumerate(one) if not c]==[s for s,c in enumerate(two) if not c] and histogram(one)!=histogram(two)
    cycle=[[i,(i+1)%6] for i in range(6)];tri=[[0,1],[1,2],[2,0],[3,4],[4,5],[5,3]];f=[int(any(mask(e)==s for e in cycle)) for s in range(64)];g=[int(any(mask(e)==s for e in tri)) for s in range(64)];assert histogram(f)==histogram(g) and components(cycle,6)==1 and components(tri,6)==2;say(kind='controls',weighted_source=weights,weighted_target=swapped,swap=[1,0],mask_map=swapmap,zero_family_source=one,zero_family_target=two,cycle=cycle,triangles=tri,pair_support_costs=[f,g],component_counts=[1,2],scope='abstract set-function controls,not actual arithmetic recovery models')
    say(kind='summary',T_choices=45,full_host_classes=18,ordered_cost_signatures=17,permutation_cost_classes=16,class_size_histogram={'1':5,'2':2,'4':9},representative_pairs=153,positive_representative_pairs=positive,histogram_obstructions=negative,catalog_pairs=990,equivalent_pairs=56,inequivalent_pairs=934,class_maps=45,paired_mask_images=23040,producer_search_nodes=nodes,raw_mismatch_maps=different_order,baseline_histogram=dict(Counter(r['base_tau'] for r in ts.values())),full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='exact finite abstract recovery-function quotient;source minima inherited,not hypergraph maps or universal recovery')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_cost_isomorphism_io.py'))['run'](SELF,emit,{},'certificates')
