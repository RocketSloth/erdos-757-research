#!/usr/bin/env python3
"""Complete bitmask first/square tables, factor multiplicities and transports."""
from pathlib import Path
from collections import Counter
from hashlib import sha256
from itertools import combinations
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_marginal_squares.py';ALL='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';OLD='audits/phase28-rs0003-cost-interactions/certificates.jsonl'
def say(**r):print(json.dumps(r,sort_keys=True))
def indices(s,n):return [i for i in range(n) if s>>i&1]
def move(p,s):return sum(1<<p[i] for i in indices(s,len(p)))
def fingerprint(x):return sha256((json.dumps(x,separators=(',',':'))+'\n').encode()).hexdigest()
def tables(f):
    n=(len(f)-1).bit_length();assert len(f)==1<<n;q=[s.bit_count()-c for s,c in enumerate(f)];bases=sorted(range(1<<n),key=lambda s:(s.bit_count(),s));first={(s,i):(f[s|(1<<i)]-f[s],q[s|(1<<i)]-q[s]) for s in bases for i in range(n) if not s>>i&1};square={(s,i,j):(f[s|(1<<i)|(1<<j)]-f[s|(1<<i)]-f[s|(1<<j)]+f[s],q[s|(1<<i)|(1<<j)]-q[s|(1<<i)]-q[s|(1<<j)]+q[s]) for s in bases for i,j in combinations(range(n),2) if not s&((1<<i)|(1<<j))};assert all(b==1-a for a,b in first.values()) and all(b==-a for a,b in square.values());return first,square
def witness(f,key,coords,T):
    s,*I=key;n=len(coords);masks=[s,s|(1<<I[0])] if len(I)==1 else [s,s|(1<<I[0]),s|(1<<I[1]),s|(1<<I[0])|(1<<I[1])];values=[f[a] for a in masks];credits=[a.bit_count()-f[a] for a in masks];df=values[1]-values[0] if len(I)==1 else values[3]-values[1]-values[2]+values[0];dq=credits[1]-credits[0] if len(I)==1 else credits[3]-credits[1]-credits[2]+credits[0]
    return dict(base=move(coords,s),base_indices=[coords[j] for j in indices(s,n)],base_center_labels=[T[coords[j]] for j in indices(s,n)],indices=[coords[j] for j in I],center_labels=[T[coords[j]] for j in I],masks=[move(coords,a) for a in masks],cost_values=values,credit_values=credits,cost_difference=df,credit_difference=dq)
def describe(f,coords,T,retain_arrays=True):
    first,square=tables(f);hist=dict(cost_first=dict(Counter(x[0] for x in first.values())),credit_first=dict(Counter(x[1] for x in first.values())),cost_square=dict(Counter(x[0] for x in square.values())),credit_square=dict(Counter(x[1] for x in square.values())));properties=dict(cost_monotone=all(x[0]>=0 for x in first.values()),credit_monotone=all(x[1]>=0 for x in first.values()),cost_submodular=all(x[0]<=0 for x in square.values()),cost_supermodular=all(x[0]>=0 for x in square.values()),credit_submodular=all(x[1]<=0 for x in square.values()),credit_supermodular=all(x[1]>=0 for x in square.values()));tests={'cost_monotone':(first,lambda v:v[0]<0),'credit_monotone':(first,lambda v:v[1]<0),'cost_submodular':(square,lambda v:v[0]>0),'cost_supermodular':(square,lambda v:v[0]<0),'credit_submodular':(square,lambda v:v[1]>0),'credit_supermodular':(square,lambda v:v[1]<0)};witnesses={name:next((witness(f,k,coords,T) for k,v in rows.items() if bad(v)),None) for name,(rows,bad) in tests.items()};result=dict(indices=coords,first_count=len(first),square_count=len(square),histograms=hist,properties=properties,witnesses=witnesses)
    if retain_arrays:result.update(cost_first=[x[0] for x in first.values()],credit_first=[x[1] for x in first.values()],cost_square=[x[0] for x in square.values()],credit_square=[x[1] for x in square.values()])
    return result
def emit():
    src=[json.loads(s) for s in (ROOT/ALL).read_bytes().splitlines()];old=[json.loads(s) for s in (ROOT/OLD).read_bytes().splitlines()];E=src[0]['full_edges'];ts={r['tid']:r for r in src if r['kind']=='maximum_T'};cases={(r['tid'],r['bits']):r for r in src if r['kind']=='case'};summaries={r['tid']:r for r in src if r['kind']=='T_summary'};reps={r['tid']:r for r in old if r['kind']=='representative'};maps=[r for r in old if r['kind']=='transport'];assert len(ts)==45 and len(cases)==23040 and len(reps)==16 and len(maps)==45 and len(E)==61;costs={};rows=[]
    for tid,r in ts.items():
        T=r['T'];res=[e for e in E if not set(e)&set(T)];attachments=[dict(center=t,incident=[dict(edge_index=i,edge=e,pair=sorted(set(e)-{t})) for i,e in enumerate(E) if t in e]) for t in T];assert res==r['residual_edges'] and attachments==r['attachment_maps'] and len(T)==9 and all(sum(t in e for e in E)==3 for t in T) and all(len(set(e)&set(T))<=1 for e in E) and r['vertices']==sorted(set(range(101))-set(T));costs[tid]=[cases[tid,s]['extra'] for s in range(512)];assert costs[tid]==summaries[tid]['costs'] and summaries[tid]['k']==r['base_tau']-22
        for s,c in enumerate(costs[tid]):assert c==cases[tid,s]['tau']-r['base_tau'] and cases[tid,s]['credit']==s.bit_count()-c
        rows.append(dict(tid=tid,T=T,base_tau=r['base_tau'],k=summaries[tid]['k'],residual_edges=len(res),attachment_pairs=sum(len(a['incident']) for a in attachments)))
    say(kind='setup',full_edges=E,T_rows=rows,representatives=list(reps),ordering='increasing(base cardinality,base mask,index or index pair);array keys reconstructed from n',source_cases=23040)
    descriptions={};cross_total=within_total=0
    for t,r in reps.items():
        f=costs[t];assert f==r['reconstructed'];T=ts[t]['T'];d=describe(f,list(range(9)),T);factors=[];firsthist=Counter();squarehist=Counter();pairinside=0
        for a in r['factors']:
            B=a['indices'];g=a['values'];assert all(g[u]==f[move(B,u)]-f[0] for u in range(1<<len(B)));fd=describe(g,B,T,False);factors.append(fd);mult=1<<(9-len(B));firsthist.update({int(k):v*mult for k,v in fd['histograms']['cost_first'].items()});squarehist.update({int(k):v*mult for k,v in fd['histograms']['cost_square'].items()});pairinside+=len(B)*(len(B)-1)//2
        cross=(36-pairinside)*128;squarehist[0]+=cross;assert dict(firsthist)==d['histograms']['cost_first'] and dict(squarehist)==d['histograms']['cost_square'] and all(d['properties'][k]==all(a['properties'][k] for a in factors) for k in d['properties']);cross_total+=cross;within_total+=4608-cross
        for s in range(512):assert f[s]==r['constant']+sum(a['values'][sum(1<<j for j,v in enumerate(a['indices']) if s>>v&1)] for a in r['factors'])
        d.update(factors=factors,cross_block_squares=cross,within_block_squares=4608-cross);descriptions[t]=d;say(kind='representative',tid=t,**d)
    first_images=square_images=0
    for om in maps:
        a,b=om['source'],om['target'];p=om['permutation'];assert sorted(p)==list(range(9));sf,ss=tables(costs[a]);tf,tq=tables(costs[b]);assert all(costs[a][s]==costs[b][move(p,s)] for s in range(512))
        for (s,i),v in sf.items():assert tf[move(p,s),p[i]]==v;first_images+=1
        for (s,i,j),v in ss.items():u,w=sorted([p[i],p[j]]);assert tq[move(p,s),u,w]==v;square_images+=1
        mapped={}
        for name,w in descriptions[a]['witnesses'].items():
            if w is None:mapped[name]=None;continue
            key=[move(p,w['base']),*sorted(p[i] for i in w['indices'])];mapped[name]=witness(costs[b],key,list(range(9)),ts[b]['T'])
        say(kind='transport',source=a,target=b,permutation=p,first_pairs_sha256_lf=fingerprint(list(tf.values())),square_pairs_sha256_lf=fingerprint(list(tq.values())),first_images=len(sf),square_images=len(ss),mapped_source_witnesses=mapped,properties=describe(costs[b],list(range(9)),ts[b]['T'],False)['properties'])
    controlfunctions={'rank_one':[int(s!=0) for s in range(8)],'triple_only':[int(s==7) for s in range(8)],'modular':[s.bit_count() for s in range(8)],'cost_two':[0,2]};controls={name:describe(f,list(range((len(f)-1).bit_length())),list(range((len(f)-1).bit_length()))) for name,f in controlfunctions.items()};assert controls['rank_one']['properties']['cost_submodular'] and not controls['rank_one']['properties']['cost_supermodular'] and controls['triple_only']['properties']['cost_supermodular'] and not controls['triple_only']['properties']['cost_submodular'] and all(controls['modular']['properties'].values()) and not controls['cost_two']['properties']['credit_monotone'];say(kind='controls',functions=controlfunctions,analyses=controls,scope='abstract set-function controls,not arithmetic recovery examples')
    hist={name:dict(sum((Counter(d['histograms'][name]) for d in descriptions.values()),Counter())) for name in ['cost_first','credit_first','cost_square','credit_square']};flags={k:sum(d['properties'][k] for d in descriptions.values()) for k in next(iter(descriptions.values()))['properties']};assert flags==dict(cost_monotone=16,credit_monotone=0,cost_submodular=0,cost_supermodular=0,credit_submodular=0,credit_supermodular=0) and (first_images,square_images)==(103680,207360)
    say(kind='summary',representative_functions=16,representative_first_differences=36864,representative_square_differences=73728,aggregate_histograms=hist,property_counts=flags,cross_block_squares=cross_total,within_block_squares=within_total,T_choices=45,transported_first_differences=first_images,transported_square_differences=square_images,full_host_classes=18,ordered_cost_signatures=17,cost_permutation_classes=16,full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='complete finite cost-credit marginal/square classification;source minima inherited,not optional-credit envelopes or universal recovery')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_marginal_squares_io.py'))['run'](SELF,emit,{},'certificates')
