#!/usr/bin/env python3
"""Independent named-subset inclusion-exclusion, union-find and projected factors."""
from pathlib import Path
from itertools import combinations
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_cost_interactions.py';ALL='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';OLD='audits/phase28-rs0003-cost-isomorphism/certificates.jsonl';CERT='audits/phase28-rs0003-cost-interactions/certificates.jsonl';CERT_PIN='60d70f928fd881ef8aae8771c39dc43ab2e12bb7c4e2bdb125618fdee7e829cf'
def say(**r):print(json.dumps(r,sort_keys=True))
def named(s,n):return frozenset(v for v in range(n) if (s//2**v)%2)
def number(A):return sum(2**v for v in A)
def analyze(f,n):
    sets=[named(s,n) for s in range(1<<n)];values={A:f[number(A)] for A in sets};coeff={}
    for A in sets:
        coeff[A]=sum((-1)**(len(A)-k)*values[frozenset(B)] for k in range(len(A)+1) for B in combinations(sorted(A),k))
    mu=[coeff[A] for A in sets];assert all(sum(c for A,c in coeff.items() if A<=S)==values[S] for S in sets);parent=list(range(n))
    def root(v):
        while parent[v]!=v:v=parent[v]
        return v
    for A,c in coeff.items():
        if c and len(A)>1:
            a=min(A)
            for b in sorted(A):parent[root(b)]=root(a)
    blocks=sorted([sorted(v for v in range(n) if root(v)==r) for r in sorted({root(v) for v in range(n)})]);factors=[]
    for B in blocks:
        table=[values[frozenset(B[j] for j in range(len(B)) if (s//2**j)%2)]-f[0] for s in range(1<<len(B))];factors.append(dict(indices=B,values=table))
    for S in sets:assert values[S]==f[0]+sum(q['values'][sum(2**j for j,v in enumerate(q['indices']) if v in S)] for q in factors)
    witnesses={}
    for degree,key in [(1,'modular_witness'),(2,'quadratic_witness')]:
        witnesses[key]=None
        for S in sorted(sets,key=lambda A:(len(A),number(A))):
            value=sum(c for A,c in coeff.items() if A<=S and len(A)<=degree)
            if value!=values[S]:witnesses[key]=dict(mask=number(S),indices=sorted(S),cost=values[S],truncation=value);break
    terms=[dict(mask=number(A),indices=sorted(A),coefficient=c) for A,c in coeff.items() if c];orders={str(k):sum(len(A)==k and c!=0 for A,c in coeff.items()) for k in sorted({len(A) for A,c in coeff.items() if c})};signs={s:sum((c>0 if s=='positive' else c<0) for c in mu) for s in ['positive','negative'] if any((c>0 if s=='positive' else c<0) for c in mu)}
    return dict(coefficients=mu,constant=f[0],linear=[coeff[frozenset([v])] for v in range(n)],nonzero_terms=terms,degree=max((len(A) for A,c in coeff.items() if c),default=0),terms_by_order=orders,signs=signs,blocks=blocks,factors=factors,free_variables=[B[0] for B in blocks if len(B)==1 and coeff[frozenset(B)]==0],modular_variables=[dict(index=B[0],cost=coeff[frozenset(B)]) for B in blocks if len(B)==1 and coeff[frozenset(B)]!=0],coupled_blocks=[B for B in blocks if len(B)>1],reconstructed=f,credits=[len(S)-values[S] for S in sets],**witnesses)
def emit():
    src=[json.loads(s) for s in (ROOT/ALL).read_bytes().splitlines()];old=[json.loads(s) for s in (ROOT/OLD).read_bytes().splitlines()];cert=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];E=src[0]['full_edges'];ts={r['tid']:r for r in src if r['kind']=='maximum_T'};cases={(r['tid'],r['bits']):r for r in src if r['kind']=='case'};summaries={r['tid']:r for r in src if r['kind']=='T_summary'};classes=[r for r in old if r['kind']=='cost_class'];maps=[r for r in old if r['kind']=='class_map'];reps=[r['representative'] for r in classes];assert len(ts)==45 and len(cases)==23040 and len(classes)==16 and len(maps)==45 and len(E)==61;costs={};rows=[]
    for tid,r in ts.items():
        T=r['T'];assert len(T)==9 and all(sum(v in e for e in E)==3 for v in T) and all(len(set(e)&set(T))<=1 for e in E);res=[e for e in E if all(v not in T for v in e)];attachments=[dict(center=v,incident=[dict(edge_index=i,edge=e,pair=sorted(u for u in e if u!=v)) for i,e in enumerate(E) if v in e]) for v in T];assert res==r['residual_edges'] and attachments==r['attachment_maps'] and r['vertices']==[v for v in range(101) if v not in T];costs[tid]=[]
        for s in range(512):
            q=cases[tid,s];assert q['extra']==q['tau']-r['base_tau']==summaries[tid]['costs'][s] and q['credit']==len(named(s,9))-q['extra'];costs[tid].append(q['extra'])
        assert summaries[tid]['k']==r['base_tau']-22;rows.append(dict(tid=tid,T=T,base_tau=r['base_tau'],k=summaries[tid]['k'],residual_edges=len(res),attachment_pairs=sum(len(a['incident']) for a in attachments)))
    assert cert[0]==dict(kind='setup',full_edges=E,T_rows=rows,representatives=reps,source_cases=23040,scope='source exact minima/covers and host/cost classification inherited;literal models and cost arithmetic rechecked');models={t:analyze(f,9) for t,f in costs.items()};repdata=[r for r in cert if r['kind']=='representative'];assert len(repdata)==16
    for t,r in zip(reps,repdata):assert r==dict(kind='representative',tid=t,**models[t])
    transported=[r for r in cert if r['kind']=='transport'];assert len(transported)==45
    for om,r in zip(maps,transported):
        a,b=om['source'],om['target'];p=om['permutation'];assert len(p)==9 and set(p)==set(range(9));expected=[None]*512
        for s,c in enumerate(models[a]['coefficients']):expected[number(frozenset(p[v] for v in named(s,9)))]=c
        assert expected==models[b]['coefficients'];blocks=sorted([sorted(p[v] for v in B) for B in models[a]['blocks']]);assert blocks==models[b]['blocks'];assert r==dict(kind='transport',source=a,target=b,permutation=p,coefficients=expected,blocks=blocks,reconstructed=costs[b],credits=models[b]['credits'],source_baseline=ts[a]['base_tau'],target_baseline=ts[b]['base_tau'])
        for s in range(512):
            target=number(frozenset(p[v] for v in named(s,9)));assert costs[a][s]==costs[b][target] and cases[a,s]['credit']==cases[b,target]['credit'] and cases[b,target]['tau']-cases[a,s]['tau']==ts[b]['base_tau']-ts[a]['base_tau']
    constant=[7+2*int(0 in named(s,5))+3*int(1 in named(s,5))+5*int({2,3}<=named(s,5)) for s in range(32)];ca=analyze(constant,5);assert ca['constant']==7 and ca['blocks']==[[0],[1],[2,3],[4]] and ca['free_variables']==[4] and ca['modular_variables']==[dict(index=0,cost=2),dict(index=1,cost=3)];triple=[int(named(s,3)==frozenset(range(3))) for s in range(8)];ta=analyze(triple,3);assert ta['coefficients']==[0]*7+[1] and ta['quadratic_witness']['mask']==7
    rank=[int(bool(named(s,3))) for s in range(8)];ra=analyze(rank,3);assert ra['coefficients'][3]==-1 and ra['coefficients'][7]==1 and all(rank[s]<=rank[number(named(s,3)|{v})] for s in range(8) for v in range(3)) and all(rank[s]+rank[t]>=rank[number(named(s,3)|named(t,3))]+rank[number(named(s,3)&named(t,3))] for s in range(8) for t in range(8));one=[len(named(s,2)) for s in range(4)];two=[2*c for c in one];assert [s for s,c in enumerate(one) if not c]==[s for s,c in enumerate(two) if not c] and analyze(one,2)['coefficients']!=analyze(two,2)['coefficients'];control=dict(kind='controls',constant_function=constant,constant_analysis=ca,triple_function=triple,triple_analysis=ta,rank_one_function=rank,rank_one_analysis=ra,rank_monotonicity_checks=24,rank_submodularity_checks=64,zero_family_source=one,zero_family_target=two,scope='abstract set-function controls,not arithmetic recovery examples');assert next(r for r in cert if r['kind']=='controls')==control
    chosen=[models[t] for t in reps];nonzero=sum(len(r['nonzero_terms']) for r in chosen);positive=sum(r['signs'].get('positive',0) for r in chosen);negative=sum(r['signs'].get('negative',0) for r in chosen);linear=sum(r['terms_by_order'].get('1',0) for r in chosen);degrees={str(k):sum(r['degree']==k for r in chosen) for k in sorted({r['degree'] for r in chosen})};bh={str(k):sum(len(B)==k for r in chosen for B in r['blocks']) for k in sorted({len(B) for r in chosen for B in r['blocks']})};free=sum(len(r['free_variables']) for r in chosen);modular=sum(len(r['modular_variables']) for r in chosen);coupled=sum(len(r['coupled_blocks']) for r in chosen);assert (nonzero,positive,negative,linear,free,modular,coupled)==(707,386,321,55,47,1,17) and all(len(r['quadratic_witness']['indices'])==3 for r in chosen)
    expected=dict(kind='summary',representative_functions=16,representative_coefficients=8192,representative_cost_credit_entries=8192,nonzero_coefficients=nonzero,positive_coefficients=positive,negative_coefficients=negative,linear_terms=linear,mixed_terms=nonzero-linear,degree_histogram=degrees,component_size_histogram=bh,free_variable_occurrences=free,nonzero_modular_variable_occurrences=modular,coupled_factor_occurrences=coupled,quadratic_failures=16,smallest_quadratic_failure_cardinality=3,T_choices=45,transported_coefficients=23040,transported_cost_credit_entries=23040,full_host_classes=18,ordered_cost_signatures=17,cost_permutation_classes=16,full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='exact finite signed interactions/additive factors;source minima inherited,not universal recovery');assert cert[-1]==expected and len(cert)==64
    say(kind='independent_interactions',degree_histogram=degrees,nonzero_coefficients=nonzero,positive_coefficients=positive,negative_coefficients=negative,component_size_histogram=bh,free_variable_occurrences=free,nonzero_modular_variable_occurrences=modular,coupled_factor_occurrences=coupled,quadratic_failures=16,all_minimal_witness_cardinalities=3)
    say(kind='summary',representative_functions=16,representative_coefficients=8192,representative_cost_credit_entries=8192,T_choices=45,transported_coefficients=23040,transported_cost_credit_entries=23040,full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='independent named-subset inversion/union-find/projected-factor audit;not human review or formal certification')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_cost_interactions_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
