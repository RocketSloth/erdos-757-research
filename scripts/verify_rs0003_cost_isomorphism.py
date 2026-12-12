#!/usr/bin/env python3
"""Independent subset-level counts, profile-cell permutations and named covers."""
from pathlib import Path
from hashlib import sha256
from itertools import combinations,permutations,product
from math import factorial
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_cost_isomorphism.py';ALL='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';FULL='audits/phase28-rs0003-full-colored-orbits/certificates.jsonl';CERT='audits/phase28-rs0003-cost-isomorphism/certificates.jsonl';CERT_PIN='e0c15550484f23721b934357ddf4c33d1174a19f68c1cdfa7dfbd702c891bee0'
def say(**r):print(json.dumps(r,sort_keys=True))
def fingerprint(edges):
    unique=set(map(frozenset,edges));minimal=[e for e in unique if not any(f<e for f in unique)];numbers=sorted(sum(2**v for v in e) for e in minimal)
    return sha256((json.dumps(numbers,separators=(',',':'))+'\n').encode()).hexdigest()
def levels(f,m,required=None):
    rows=[]
    for k in range(m+1):
        counts={}
        for S in combinations(range(m),k):
            if required is not None and required not in S:continue
            c=f[sum(2**v for v in S)];counts[c]=counts.get(c,0)+1
        rows.extend([k,c,n] for c,n in sorted(counts.items()))
    return rows
def image(p,s):
    selected={j for j in range(len(p)) if (s//2**j)%2};return sum(2**p[v] for v in selected)
def construct(f,g):
    left=[tuple(map(tuple,levels(f,9,v))) for v in range(9)];right=[tuple(map(tuple,levels(g,9,v))) for v in range(9)];keys=sorted(set(left));cells=[([i for i in range(9) if left[i]==k],[j for j in range(9) if right[j]==k]) for k in keys];assert set(keys)==set(right) and all(len(a)==len(b) for a,b in cells);tested=0
    for choices in product(*(permutations(b) for a,b in cells)):
        p=[None]*9
        for (a,b),chosen in zip(cells,choices):
            for u,v in zip(a,chosen):p[u]=v
        tested+=1
        if all(f[s]==g[image(p,s)] for s in range(512)):return p,tested
    raise AssertionError('No function equivalence in certified positive class')
def ncomponents(E,n):
    reach=[{v} for v in range(n)]
    for e in E:
        joined=set().union(*(reach[v] for v in e))
        for v in joined:reach[v]=joined
    return len(set(map(frozenset,reach)))
def emit():
    src=[json.loads(s) for s in (ROOT/ALL).read_bytes().splitlines()];prior=[json.loads(s) for s in (ROOT/FULL).read_bytes().splitlines()];cert=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];E=src[0]['full_edges'];ts={r['tid']:r for r in src if r['kind']=='maximum_T'};cases={(r['tid'],r['bits']):r for r in src if r['kind']=='case'};summaries={r['tid']:r for r in src if r['kind']=='T_summary'};hostclasses=[r for r in prior if r['kind']=='full_orbit'];reps=[r['representative'] for r in hostclasses];assert len(E)==61 and len(ts)==45 and len(cases)==23040 and len(hostclasses)==18
    costs={};hist={}
    for tid,r in ts.items():
        T=r['T'];assert len(T)==9 and all(sum(v in e for e in E)==3 for v in T) and all(len(set(e)&set(T))<=1 for e in E);residual=[e for e in E if all(v not in T for v in e)];attachments=[dict(center=v,incident=[dict(edge_index=i,edge=e,pair=sorted(u for u in e if u!=v)) for i,e in enumerate(E) if v in e]) for v in T];assert residual==r['residual_edges'] and attachments==r['attachment_maps'] and r['vertices']==[v for v in range(101) if v not in T];costs[tid]=[]
        for s in range(512):
            S={v for j,v in enumerate(T) if (s//2**j)%2};F=[frozenset(e) for e in residual]+[frozenset(u for u in e if u!=v) for v in S for e in E if v in e];q=cases[tid,s];C=set(q['residual_cover']);FC=set(q['full_cover']);assert fingerprint(F)==q['constraints_sha256_lf'] and len(C)==len(q['residual_cover'])==q['tau'] and not C&set(T) and all(C&e for e in F) and FC==C|(set(T)-S) and len(FC)==len(q['full_cover'])==q['tau']+9-len(S) and all(FC&set(e) for e in E) and q['extra']==q['tau']-r['base_tau']==summaries[tid]['costs'][s] and q['credit']==len(S)-q['extra'];costs[tid].append(q['extra'])
        hist[tid]=levels(costs[tid],9);assert summaries[tid]['k']==r['base_tau']-22
    # Build equivalence classes by direct histogram equality, then prove every positive by a map.
    todo=set(ts);classes=[]
    while todo:
        a=min(todo);members=sorted(t for t in todo if hist[t]==hist[a]);classes.append(members);todo-=set(members)
    assert len(classes)==16 and len(set(tuple(f) for f in costs.values()))==17;classof={t:i for i,members in enumerate(classes) for t in members};header=dict(kind='setup',representatives=reps,host_classes=hostclasses,models=[dict(tid=t,T=r['T'],base_tau=r['base_tau'],k=summaries[t]['k'],costs=costs[t],histogram=hist[t]) for t,r in ts.items()],points=101,edges=61,source_cases=23040,maximum_permutations_per_pair=362880);assert cert[0]==header
    classrows=[r for r in cert if r['kind']=='cost_class'];assert classrows==[dict(kind='cost_class',cid=i,representative=members[0],members=members,histogram=hist[members[0]]) for i,members in enumerate(classes)]
    maprows=[r for r in cert if r['kind']=='class_map'];assert len(maprows)==45 and {(r['source'],r['target']) for r in maprows}=={(members[0],t) for members in classes for t in members};raw=[];nodes=0;independent_tests=0
    for r in maprows:
        a,b=r['source'],r['target'];p=r['permutation'];assert len(p)==9 and set(p)==set(range(9));mm=[image(p,s) for s in range(512)];assert mm==r['mask_map'] and len(set(mm))==512;rows=[]
        for s,t in enumerate(mm):
            x=cases[a,s];y=cases[b,t];assert costs[a][s]==costs[b][t] and x['credit']==y['credit'] and bin(s).count('1')==bin(t).count('1') and y['tau']-x['tau']==ts[b]['base_tau']-ts[a]['base_tau'];rows.append([s,t,x['extra'],x['credit']])
        assert rows==r['paired_cost_credit'] and r['source_baseline']==ts[a]['base_tau']==ts[b]['base_tau']==r['target_baseline'] and summaries[a]['k']==summaries[b]['k'];mismatches=sum(costs[a][s]!=costs[b][s] for s in range(512));assert mismatches==r['raw_order_mismatches']
        if mismatches:raw.append(dict(source=a,target=b,mismatch_count=mismatches))
        assert isinstance(r['search_nodes'],int) and 10<=r['search_nodes']<=sum(factorial(9)//factorial(9-k) for k in range(10));nodes+=r['search_nodes']
        q,tested=construct(costs[a],costs[b]);independent_tests+=tested;assert all(costs[a][s]==costs[b][image(q,s)] and cases[a,s]['credit']==cases[b,image(q,s)]['credit'] for s in range(512));say(kind='independent_map',source=a,target=b,permutation=q,candidate_bijections=tested)
    pairs=[r for r in cert if r['kind']=='representative_pair'];assert len(pairs)==153;positive=[];negative=0
    for (a,b),r in zip(combinations(reps,2),pairs):
        assert r['left']==a and r['right']==b
        if hist[a]==hist[b]:
            assert r['equivalent'] is True;positive.append([a,b]);p=r['permutation'];mm=[image(p,s) for s in range(512)];assert len(p)==9 and set(p)==set(range(9)) and r['mask_map']==mm and all(costs[a][s]==costs[b][t] and cases[a,s]['credit']==cases[b,t]['credit'] for s,t in enumerate(mm));q,_=construct(costs[a],costs[b]);assert all(costs[a][s]==costs[b][image(q,s)] for s in range(512))
            if a==4:assert p==[7,0,1,2,3,4,5,6,8] and costs[a]!=costs[b]
            else:assert (a,b)==(34,44) and p==list(range(9)) and costs[a]==costs[b]
        else:
            x={(k,c):n for k,c,n in hist[a]};y={(k,c):n for k,c,n in hist[b]};cell=sorted(q for q in set(x)|set(y) if x.get(q,0)!=y.get(q,0))[0];assert r==dict(kind='representative_pair',left=a,right=b,equivalent=False,size=cell[0],cost=cell[1],left_count=x.get(cell,0),right_count=y.get(cell,0));negative+=1
    assert positive==[[4,28],[34,44]] and negative==151;equivalent=0
    for a,b in combinations(ts,2):assert (classof[a]==classof[b])==(hist[a]==hist[b]);equivalent+=classof[a]==classof[b]
    assert equivalent==56
    control=next(r for r in cert if r['kind']=='controls');swap=[1,0];mm=[image(swap,s) for s in range(4)];weights=[0,1,2,3];swapped=[0,2,1,3];assert weights!=swapped and all(weights[s]==swapped[t] for s,t in enumerate(mm));one=[bin(s).count('1') for s in range(4)];two=[2*x for x in one];assert [s for s,c in enumerate(one) if not c]==[s for s,c in enumerate(two) if not c] and levels(one,2)!=levels(two,2)
    cycle=[[i,(i+1)%6] for i in range(6)];tri=[[0,1],[1,2],[2,0],[3,4],[4,5],[5,3]];f=[int({j for j in range(6) if (s//2**j)%2} in [set(e) for e in cycle]) for s in range(64)];g=[int({j for j in range(6) if (s//2**j)%2} in [set(e) for e in tri]) for s in range(64)];assert levels(f,6)==levels(g,6) and ncomponents(cycle,6)==1 and ncomponents(tri,6)==2;assert control==dict(kind='controls',weighted_source=weights,weighted_target=swapped,swap=swap,mask_map=mm,zero_family_source=one,zero_family_target=two,cycle=cycle,triangles=tri,pair_support_costs=[f,g],component_counts=[1,2],scope='abstract set-function controls,not actual arithmetic recovery models')
    bh={str(b):sum(r['base_tau']==b for r in ts.values()) for b in sorted({r['base_tau'] for r in ts.values()})};assert {str(k):sum(len(m)==k for m in classes) for k in [1,2,4]}=={'1':5,'2':2,'4':9};expected=dict(kind='summary',T_choices=45,full_host_classes=18,ordered_cost_signatures=17,permutation_cost_classes=16,class_size_histogram={'1':5,'2':2,'4':9},representative_pairs=153,positive_representative_pairs=positive,histogram_obstructions=negative,catalog_pairs=990,equivalent_pairs=56,inequivalent_pairs=934,class_maps=45,paired_mask_images=23040,producer_search_nodes=nodes,raw_mismatch_maps=raw,baseline_histogram=bh,full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='exact finite abstract recovery-function quotient;source minima inherited,not hypergraph maps or universal recovery');assert cert[-1]==expected and len(cert)==217
    say(kind='summary',T_choices=45,full_host_classes=18,ordered_cost_signatures=17,permutation_cost_classes=16,representative_pairs=153,positive_representative_pairs=positive,histogram_obstructions=151,catalog_pairs=990,equivalent_pairs=56,inequivalent_pairs=934,class_maps=45,paired_mask_images=23040,independent_candidate_bijections=independent_tests,producer_traversal_count='bounded replay metadata,not independently recounted;classification doesnot depend on it',full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='independent subset-combination/profile-cell-permutation/named-cover audit;not human review or formal certification')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_cost_isomorphism_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
