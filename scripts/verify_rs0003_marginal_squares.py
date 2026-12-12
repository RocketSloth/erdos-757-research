#!/usr/bin/env python3
"""Independent named-set local differences and all ordered subset-pair tests."""
from pathlib import Path
from itertools import combinations
from hashlib import sha256
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_marginal_squares.py';ALL='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';OLD='audits/phase28-rs0003-cost-interactions/certificates.jsonl';CERT='audits/phase28-rs0003-marginal-squares/certificates.jsonl';CERT_PIN='c23ab761de2eaab646dc5210602b406d45b2a7f5b66f2012c4423ed1400dae7a'
def say(**r):print(json.dumps(r,sort_keys=True))
def number(A):return sum(2**v for v in A)
def subsets(n):return sorted((frozenset(A) for k in range(n+1) for A in combinations(range(n),k)),key=lambda A:(len(A),number(A)))
def named(s,n):return frozenset(i for i in range(n) if (s//2**i)%2)
def histogram(xs):
    h={}
    for x in xs:h[str(x)]=h.get(str(x),0)+1
    return h
def fingerprint(x):return sha256((json.dumps(x,separators=(',',':'))+'\n').encode()).hexdigest()
def witness(f,S,I,coords,T):
    I=sorted(I);sets=[S,S|{I[0]}] if len(I)==1 else [S,S|{I[0]},S|{I[1]},S|set(I)];cost=[f[number(A)] for A in sets];credit=[len(A)-f[number(A)] for A in sets];df=cost[1]-cost[0] if len(I)==1 else (cost[3]-cost[2])-(cost[1]-cost[0]);dq=credit[1]-credit[0] if len(I)==1 else (credit[3]-credit[2])-(credit[1]-credit[0]);return dict(base=number(coords[v] for v in S),base_indices=sorted(coords[v] for v in S),base_center_labels=[T[coords[v]] for v in sorted(S)],indices=[coords[v] for v in I],center_labels=[T[coords[v]] for v in I],masks=[number(coords[v] for v in A) for A in sets],cost_values=cost,credit_values=credit,cost_difference=df,credit_difference=dq)
def analyze(f,coords,T,arrays=True):
    n=len(coords);sets=subsets(n);first={};square={}
    for S in sets:
        for i in sorted(set(range(n))-S):
            before=f[number(S)];after=f[number(S|{i})];qb=len(S)-before;qa=len(S)+1-after;first[S,i]=(after-before,qa-qb)
        for i,j in combinations(sorted(set(range(n))-S),2):
            b=f[number(S)];x=f[number(S|{i})];y=f[number(S|{j})];z=f[number(S|{i,j})];qb=len(S)-b;qx=len(S)+1-x;qy=len(S)+1-y;qz=len(S)+2-z;square[S,i,j]=((z-y)-(x-b),(qz-qy)-(qx-qb))
    assert all(dq==1-df for df,dq in first.values()) and all(dq==-df for df,dq in square.values());hist=dict(cost_first=histogram(v[0] for v in first.values()),credit_first=histogram(v[1] for v in first.values()),cost_square=histogram(v[0] for v in square.values()),credit_square=histogram(v[1] for v in square.values()));properties=dict(cost_monotone=not any(df<0 for df,dq in first.values()),credit_monotone=not any(dq<0 for df,dq in first.values()),cost_submodular=not any(df>0 for df,dq in square.values()),cost_supermodular=not any(df<0 for df,dq in square.values()),credit_submodular=not any(dq>0 for df,dq in square.values()),credit_supermodular=not any(dq<0 for df,dq in square.values()));predicates={'cost_monotone':(first,0,-1),'credit_monotone':(first,1,-1),'cost_submodular':(square,0,1),'cost_supermodular':(square,0,-1),'credit_submodular':(square,1,1),'credit_supermodular':(square,1,-1)};w={}
    for name,(table,col,sign) in predicates.items():
        key=next((k for k,v in table.items() if sign*v[col]>0),None);w[name]=None if key is None else witness(f,key[0],key[1:],coords,T)
    out=dict(indices=coords,first_count=len(first),square_count=len(square),histograms=hist,properties=properties,witnesses=w)
    if arrays:out.update(cost_first=[v[0] for v in first.values()],credit_first=[v[1] for v in first.values()],cost_square=[v[0] for v in square.values()],credit_square=[v[1] for v in square.values()])
    return out,first,square
def global_pairs(f):
    n=(len(f)-1).bit_length();V={A:f[number(A)] for A in subsets(n)};Q={A:len(A)-v for A,v in V.items()};h={};mono=creditmono=True;count=comparable=0
    for A,x in V.items():
        for B,y in V.items():
            U=A|B;I=A&B;slack=x+y-V[U]-V[I];assert Q[A]+Q[B]-Q[U]-Q[I]==-slack;h[str(slack)]=h.get(str(slack),0)+1;count+=1
            if A<=B:mono&=x<=y;creditmono&=Q[A]<=Q[B];comparable+=1
    flags=dict(cost_monotone=bool(mono),credit_monotone=bool(creditmono),cost_submodular=not any(int(v)<0 and c for v,c in h.items()),cost_supermodular=not any(int(v)>0 and c for v,c in h.items()),credit_submodular=not any(int(v)>0 and c for v,c in h.items()),credit_supermodular=not any(int(v)<0 and c for v,c in h.items()));return dict(ordered_pairs=count,comparable_pairs=comparable,cost_slack_histogram=h,credit_slack_histogram={str(-int(k)):v for k,v in h.items()},properties=flags)
def emit():
    src=[json.loads(s) for s in (ROOT/ALL).read_bytes().splitlines()];old=[json.loads(s) for s in (ROOT/OLD).read_bytes().splitlines()];cert=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];E=src[0]['full_edges'];ts={r['tid']:r for r in src if r['kind']=='maximum_T'};cases={(r['tid'],r['bits']):r for r in src if r['kind']=='case'};summaries={r['tid']:r for r in src if r['kind']=='T_summary'};reps={r['tid']:r for r in old if r['kind']=='representative'};maps=[r for r in old if r['kind']=='transport'];assert len(ts)==45 and len(cases)==23040 and len(reps)==16 and len(maps)==45 and len(E)==61;costs={};rows=[]
    for tid,r in ts.items():
        T=r['T'];assert len(T)==9 and all(sum(v in e for e in E)==3 for v in T) and all(len(set(e)&set(T))<=1 for e in E);res=[e for e in E if all(v not in T for v in e)];attachments=[dict(center=v,incident=[dict(edge_index=i,edge=e,pair=sorted(u for u in e if u!=v)) for i,e in enumerate(E) if v in e]) for v in T];assert res==r['residual_edges'] and attachments==r['attachment_maps'] and r['vertices']==[v for v in range(101) if v not in T];costs[tid]=[]
        for s in range(512):q=cases[tid,s];assert q['extra']==q['tau']-r['base_tau']==summaries[tid]['costs'][s] and q['credit']==len(named(s,9))-q['extra'];costs[tid].append(q['extra'])
        assert summaries[tid]['k']==r['base_tau']-22;rows.append(dict(tid=tid,T=T,base_tau=r['base_tau'],k=summaries[tid]['k'],residual_edges=len(res),attachment_pairs=sum(len(a['incident']) for a in attachments)))
    assert cert[0]==dict(kind='setup',full_edges=E,T_rows=rows,representatives=list(reps),ordering='increasing(base cardinality,base mask,index or index pair);array keys reconstructed from n',source_cases=23040);descriptions={};all_tables={};cross_total=within_total=pair_total=comparable_total=0;repdata=[r for r in cert if r['kind']=='representative'];assert len(repdata)==16
    for (t,r),received in zip(reps.items(),repdata):
        f=costs[t];assert f==r['reconstructed'];T=ts[t]['T'];d,first,square=analyze(f,list(range(9)),T);factors=[];blockof={v:i for i,a in enumerate(r['factors']) for v in a['indices']};factor_tables=[]
        for a in r['factors']:
            B=a['indices'];g=a['values'];assert all(g[u]==f[number(B[j] for j in named(u,len(B)))]-f[0] for u in range(1<<len(B)));fd,ff,fs=analyze(g,B,T,False);factors.append(fd);factor_tables.append((B,ff,fs))
        cross=0
        for (S,i),value in first.items():
            B,ff,fs=factor_tables[blockof[i]];local=frozenset(j for j,v in enumerate(B) if v in S);assert value==ff[local,B.index(i)]
        for (S,i,j),value in square.items():
            if blockof[i]!=blockof[j]:assert value==(0,0);cross+=1
            else:
                B,ff,fs=factor_tables[blockof[i]];local=frozenset(k for k,v in enumerate(B) if v in S);assert value==fs[local,B.index(i),B.index(j)]
        assert all(d['properties'][k]==all(a['properties'][k] for a in factors) for k in d['properties'])
        for S in subsets(9):assert f[number(S)]==r['constant']+sum(a['values'][number(j for j,v in enumerate(a['indices']) if v in S)] for a in r['factors'])
        d.update(factors=factors,cross_block_squares=cross,within_block_squares=len(square)-cross);assert received==dict(kind='representative',tid=t,**d);descriptions[t]=d;all_tables[t]=(first,square);cross_total+=cross;within_total+=len(square)-cross;pair=global_pairs(f);assert pair['ordered_pairs']==262144 and pair['comparable_pairs']==19683 and pair['properties']==d['properties'];pair_total+=pair['ordered_pairs'];comparable_total+=pair['comparable_pairs'];say(kind='all_subset_pair_audit',tid=t,**pair)
    first_images=square_images=0;trans=[r for r in cert if r['kind']=='transport'];assert len(trans)==45
    for om,received in zip(maps,trans):
        a,b=om['source'],om['target'];p=om['permutation'];assert len(p)==9 and set(p)==set(range(9));sf,ss=all_tables[a];target,tf,tq=analyze(costs[b],list(range(9)),ts[b]['T'],False)
        for (S,i),value in sf.items():assert tf[frozenset(p[v] for v in S),p[i]]==value;first_images+=1
        for (S,i,j),value in ss.items():u,v=sorted([p[i],p[j]]);assert tq[frozenset(p[w] for w in S),u,v]==value;square_images+=1
        assert all(costs[a][s]==costs[b][number(p[v] for v in named(s,9))] for s in range(512));mapped={}
        for name,w in descriptions[a]['witnesses'].items():mapped[name]=None if w is None else witness(costs[b],frozenset(p[v] for v in w['base_indices']),[p[v] for v in w['indices']],list(range(9)),ts[b]['T'])
        expected=dict(kind='transport',source=a,target=b,permutation=p,first_pairs_sha256_lf=fingerprint(list(tf.values())),square_pairs_sha256_lf=fingerprint(list(tq.values())),first_images=len(sf),square_images=len(ss),mapped_source_witnesses=mapped,properties=target['properties']);assert received==expected
    controlfunctions={'rank_one':[int(s>0) for s in range(8)],'triple_only':[int(len(named(s,3))==3) for s in range(8)],'modular':[len(named(s,3)) for s in range(8)],'cost_two':[0,2]};controls={}
    for name,f in controlfunctions.items():
        n=(len(f)-1).bit_length();controls[name]=analyze(f,list(range(n)),list(range(n)))[0];assert global_pairs(f)['properties']==controls[name]['properties']
    assert controls['rank_one']['properties']['cost_submodular'] and not controls['rank_one']['properties']['cost_supermodular'] and controls['triple_only']['properties']['cost_supermodular'] and not controls['triple_only']['properties']['cost_submodular'] and all(controls['modular']['properties'].values()) and not controls['cost_two']['properties']['credit_monotone'];assert next(r for r in cert if r['kind']=='controls')==dict(kind='controls',functions=controlfunctions,analyses=controls,scope='abstract set-function controls,not arithmetic recovery examples')
    hist={}
    for name in ['cost_first','credit_first','cost_square','credit_square']:
        h={}
        for d in descriptions.values():
            for k,v in d['histograms'][name].items():h[k]=h.get(k,0)+v
        hist[name]=h
    flags={k:sum(d['properties'][k] for d in descriptions.values()) for k in next(iter(descriptions.values()))['properties']};assert flags==dict(cost_monotone=16,credit_monotone=0,cost_submodular=0,cost_supermodular=0,credit_submodular=0,credit_supermodular=0) and (first_images,square_images,pair_total,comparable_total)==(103680,207360,4194304,314928);expected=dict(kind='summary',representative_functions=16,representative_first_differences=36864,representative_square_differences=73728,aggregate_histograms=hist,property_counts=flags,cross_block_squares=cross_total,within_block_squares=within_total,T_choices=45,transported_first_differences=first_images,transported_square_differences=square_images,full_host_classes=18,ordered_cost_signatures=17,cost_permutation_classes=16,full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='complete finite cost-credit marginal/square classification;source minima inherited,not optional-credit envelopes or universal recovery');assert cert[-1]==expected and len(cert)==64
    say(kind='summary',representative_functions=16,representative_first_differences=36864,representative_square_differences=73728,all_subset_pair_comparisons=pair_total,comparable_subset_pairs=comparable_total,property_counts=flags,cross_block_squares=cross_total,within_block_squares=within_total,T_choices=45,transported_first_differences=first_images,transported_square_differences=square_images,full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='independent named-set/all-subset-pair audit;not human review or formal certification')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_marginal_squares_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
