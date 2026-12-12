#!/usr/bin/env python3
"""Fast subset inversion, interaction-graph traversal and exact factor tables."""
from pathlib import Path
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_cost_interactions.py';ALL='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';OLD='audits/phase28-rs0003-cost-isomorphism/certificates.jsonl'
def say(**r):print(json.dumps(r,sort_keys=True))
def indices(s,n):return [v for v in range(n) if s>>v&1]
def move(p,s):return sum(1<<p[v] for v in indices(s,len(p)))
def transform(f,inverse=False):
    out=f.copy();n=(len(f)-1).bit_length();assert len(f)==1<<n
    for j in range(n):
        for s in range(len(f)):
            if s>>j&1:out[s]+=out[s^(1<<j)] if inverse else -out[s^(1<<j)]
    return out
def analyze(f,n):
    mu=transform(f);assert transform(mu,True)==f;edges=[set() for _ in range(n)]
    for s,c in enumerate(mu):
        if c and s.bit_count()>1:
            V=set(indices(s,n))
            for v in V:edges[v]|=V-{v}
    todo=set(range(n));blocks=[]
    while todo:
        seen={min(todo)};front=list(seen)
        while front:
            v=front.pop();new=edges[v]-seen;seen|=new;front.extend(new)
        todo-=seen;blocks.append(sorted(seen))
    factors=[]
    for B in blocks:
        values=[]
        for local in range(1<<len(B)):
            s=sum(1<<B[j] for j in indices(local,len(B)));value=sum(c for a,c in enumerate(mu) if a and a&s==a);assert value==f[s]-f[0];values.append(value)
        factors.append(dict(indices=B,values=values))
    for s in range(1<<n):assert f[s]==mu[0]+sum(a['values'][sum(1<<j for j,v in enumerate(a['indices']) if s>>v&1)] for a in factors)
    witnesses={}
    for degree,name in [(1,'modular_witness'),(2,'quadratic_witness')]:
        witnesses[name]=None
        for s in sorted(range(1<<n),key=lambda s:(s.bit_count(),s)):
            value=sum(c for a,c in enumerate(mu) if a&s==a and a.bit_count()<=degree)
            if value!=f[s]:witnesses[name]=dict(mask=s,indices=indices(s,n),cost=f[s],truncation=value);break
    return dict(coefficients=mu,constant=mu[0],linear=[mu[1<<v] for v in range(n)],nonzero_terms=[dict(mask=s,indices=indices(s,n),coefficient=c) for s,c in enumerate(mu) if c],degree=max((s.bit_count() for s,c in enumerate(mu) if c),default=0),terms_by_order=dict(Counter(s.bit_count() for s,c in enumerate(mu) if c)),signs=dict(Counter('positive' if c>0 else 'negative' for c in mu if c)),blocks=blocks,factors=factors,free_variables=[B[0] for B in blocks if len(B)==1 and mu[1<<B[0]]==0],modular_variables=[dict(index=B[0],cost=mu[1<<B[0]]) for B in blocks if len(B)==1 and mu[1<<B[0]]!=0],coupled_blocks=[B for B in blocks if len(B)>1],reconstructed=f,credits=[s.bit_count()-c for s,c in enumerate(f)],**witnesses)
def emit():
    src=[json.loads(s) for s in (ROOT/ALL).read_bytes().splitlines()];old=[json.loads(s) for s in (ROOT/OLD).read_bytes().splitlines()];E=src[0]['full_edges'];ts={r['tid']:r for r in src if r['kind']=='maximum_T'};cases={(r['tid'],r['bits']):r for r in src if r['kind']=='case'};summaries={r['tid']:r for r in src if r['kind']=='T_summary'};classes=[r for r in old if r['kind']=='cost_class'];maps=[r for r in old if r['kind']=='class_map'];reps=[r['representative'] for r in classes];assert len(ts)==45 and len(cases)==23040 and len(classes)==16 and len(maps)==45 and len(E)==61
    costs={};Trows=[]
    for tid,r in ts.items():
        T=r['T'];res=[e for e in E if not set(e)&set(T)];attachments=[dict(center=t,incident=[dict(edge_index=i,edge=e,pair=sorted(set(e)-{t})) for i,e in enumerate(E) if t in e]) for t in T];assert res==r['residual_edges'] and attachments==r['attachment_maps'] and len(T)==9 and all(sum(t in e for e in E)==3 for t in T) and all(len(set(e)&set(T))<=1 for e in E) and r['vertices']==sorted(set(range(101))-set(T));costs[tid]=[cases[tid,s]['extra'] for s in range(512)];assert costs[tid]==summaries[tid]['costs'] and summaries[tid]['k']==r['base_tau']-22
        for s,c in enumerate(costs[tid]):assert c==cases[tid,s]['tau']-r['base_tau'] and cases[tid,s]['credit']==s.bit_count()-c
        Trows.append(dict(tid=tid,T=T,base_tau=r['base_tau'],k=summaries[tid]['k'],residual_edges=len(res),attachment_pairs=sum(len(a['incident']) for a in attachments)))
    say(kind='setup',full_edges=E,T_rows=Trows,representatives=reps,source_cases=23040,scope='source exact minima/covers and host/cost classification inherited;literal models and cost arithmetic rechecked')
    models={t:analyze(costs[t],9) for t in reps}
    for t,r in models.items():say(kind='representative',tid=t,**r)
    for oldmap in maps:
        a,b=oldmap['source'],oldmap['target'];p=oldmap['permutation'];assert sorted(p)==list(range(9));mu=[None]*512
        for s,c in enumerate(models[a]['coefficients']):mu[move(p,s)]=c
        assert mu==transform(costs[b]);values=transform(mu,True);blocks=sorted([sorted(p[v] for v in B) for B in models[a]['blocks']]);target=analyze(costs[b],9);assert blocks==target['blocks'] and values==costs[b] and all(costs[a][s]==costs[b][move(p,s)] and cases[a,s]['credit']==cases[b,move(p,s)]['credit'] for s in range(512));say(kind='transport',source=a,target=b,permutation=p,coefficients=mu,blocks=blocks,reconstructed=values,credits=[s.bit_count()-c for s,c in enumerate(values)],source_baseline=ts[a]['base_tau'],target_baseline=ts[b]['base_tau'])
    constant=[7+2*bool(s&1)+3*bool(s&2)+5*bool(s&4)*bool(s&8) for s in range(32)];ca=analyze(constant,5);assert ca['constant']==7 and ca['blocks']==[[0],[1],[2,3],[4]] and ca['free_variables']==[4] and ca['modular_variables']==[dict(index=0,cost=2),dict(index=1,cost=3)]
    triple=[int(s==7) for s in range(8)];ta=analyze(triple,3);assert ta['coefficients']==[0,0,0,0,0,0,0,1] and ta['quadratic_witness']['mask']==7
    rank=[int(s!=0) for s in range(8)];ra=analyze(rank,3);assert ra['coefficients'][3]==-1 and ra['coefficients'][7]==1 and all(rank[s]<=rank[s|(1<<v)] for s in range(8) for v in range(3)) and all(rank[s]+rank[t]>=rank[s|t]+rank[s&t] for s in range(8) for t in range(8))
    one=[s.bit_count() for s in range(4)];two=[2*c for c in one];assert [s for s,c in enumerate(one) if not c]==[s for s,c in enumerate(two) if not c] and transform(one)!=transform(two);say(kind='controls',constant_function=constant,constant_analysis=ca,triple_function=triple,triple_analysis=ta,rank_one_function=rank,rank_one_analysis=ra,rank_monotonicity_checks=24,rank_submodularity_checks=64,zero_family_source=one,zero_family_target=two,scope='abstract set-function controls,not arithmetic recovery examples')
    nonzero=sum(len(r['nonzero_terms']) for r in models.values());positive=sum(r['signs'].get('positive',0) for r in models.values());negative=sum(r['signs'].get('negative',0) for r in models.values());linear=sum(r['terms_by_order'].get(1,0) for r in models.values());bh=dict(Counter(len(B) for r in models.values() for B in r['blocks']));free=sum(len(r['free_variables']) for r in models.values());modular=sum(len(r['modular_variables']) for r in models.values());coupled=sum(len(r['coupled_blocks']) for r in models.values());degrees=dict(Counter(r['degree'] for r in models.values()));assert (nonzero,positive,negative,linear,free,modular,coupled)==(707,386,321,55,47,1,17) and all(r['quadratic_witness']['mask'].bit_count()==3 for r in models.values())
    say(kind='summary',representative_functions=16,representative_coefficients=8192,representative_cost_credit_entries=8192,nonzero_coefficients=nonzero,positive_coefficients=positive,negative_coefficients=negative,linear_terms=linear,mixed_terms=nonzero-linear,degree_histogram=degrees,component_size_histogram=bh,free_variable_occurrences=free,nonzero_modular_variable_occurrences=modular,coupled_factor_occurrences=coupled,quadratic_failures=16,smallest_quadratic_failure_cardinality=3,T_choices=45,transported_coefficients=23040,transported_cost_credit_entries=23040,full_host_classes=18,ordered_cost_signatures=17,cost_permutation_classes=16,full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='exact finite signed interactions/additive factors;source minima inherited,not universal recovery')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_cost_interactions_io.py'))['run'](SELF,emit,{},'certificates')
