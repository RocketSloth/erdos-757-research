#!/usr/bin/env python3
"""Maximum-subset transforms, all strict-gap attainers and exact envelope tests."""
from pathlib import Path
from collections import Counter
from itertools import combinations
from hashlib import sha256
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_optional_credit.py';ALL='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';OLD='audits/phase28-rs0003-marginal-squares/certificates.jsonl'
def say(**r):print(json.dumps(r,sort_keys=True))
def indices(s,n):return [i for i in range(n) if s>>i&1]
def move(p,s):return sum(1<<p[i] for i in indices(s,len(p)))
def fingerprint(x):return sha256((json.dumps(x,separators=(',',':'))+'\n').encode()).hexdigest()
def submasks(s):
    a=s
    while True:
        yield a
        if not a:break
        a=(a-1)&s
def envelope(f):
    n=(len(f)-1).bit_length();assert len(f)==1<<n and f[0]==0 and all(c>=0 and isinstance(c,int) for c in f) and all(f[s]<=f[s|(1<<i)] for s in range(1<<n) for i in range(n));q=[s.bit_count()-c for s,c in enumerate(f)];Q=q.copy();qa=list(range(1<<n));Z=[s.bit_count() if f[s]==0 else -1 for s in range(1<<n)];za=[s if f[s]==0 else None for s in range(1<<n)]
    for i in range(n):
        for s in range(1<<n):
            if not s>>i&1:continue
            t=s^(1<<i)
            if Q[t]>Q[s] or (Q[t]==Q[s] and qa[t]<qa[s]):Q[s],qa[s]=Q[t],qa[t]
            if Z[t]>Z[s] or (Z[t]==Z[s] and za[t] is not None and (za[s] is None or za[t]<za[s])):Z[s],za[s]=Z[t],za[t]
    assert Q[0]==Z[0]==0
    for s in range(1<<n):
        assert 0<=Z[s]<=Q[s]<=s.bit_count() and qa[s]&s==qa[s] and za[s]&s==za[s] and q[qa[s]]==Q[s] and f[za[s]]==0 and za[s].bit_count()==Z[s] and (Q[s]==s.bit_count())==(f[s]==0)==(Z[s]==s.bit_count())
        for i in range(n):assert Q[s|(1<<i)]-Q[s] in [0,1] and Z[s|(1<<i)]-Z[s] in [0,1]
    return dict(raw_credit=q,Q=Q,rZ=Z,Q_attainer=qa,rZ_attainer=za)
def squares(F):
    n=(len(F)-1).bit_length();rows={(s,i,j):F[s|(1<<i)|(1<<j)]-F[s|(1<<i)]-F[s|(1<<j)]+F[s] for s in sorted(range(1<<n),key=lambda s:(s.bit_count(),s)) for i,j in combinations(range(n),2) if not s&((1<<i)|(1<<j))};first=next((dict(base=s,indices=[i,j],values=[F[s],F[s|(1<<i)],F[s|(1<<j)],F[s|(1<<i)|(1<<j)]],square=d) for (s,i,j),d in rows.items() if d>0),None);return dict(histogram=dict(Counter(rows.values())),submodular=all(d<=0 for d in rows.values()),first_violation=first)
def all_attainers(f,e,s):
    Q=[a for a in sorted(submasks(s)) if a.bit_count()-f[a]==e['Q'][s]];Z=[a for a in sorted(submasks(s)) if f[a]==0 and a.bit_count()==e['rZ'][s]];assert Q and Z and e['Q_attainer'][s]==Q[0] and e['rZ_attainer'][s]==Z[0];return Q,Z
def emit():
    src=[json.loads(s) for s in (ROOT/ALL).read_bytes().splitlines()];old=[json.loads(s) for s in (ROOT/OLD).read_bytes().splitlines()];E=src[0]['full_edges'];ts={r['tid']:r for r in src if r['kind']=='maximum_T'};cases={(r['tid'],r['bits']):r for r in src if r['kind']=='case'};summaries={r['tid']:r for r in src if r['kind']=='T_summary'};reps={r['tid']:r for r in old if r['kind']=='representative'};maps=[r for r in old if r['kind']=='transport'];assert len(ts)==45 and len(cases)==23040 and len(reps)==16 and len(maps)==45;costs={};rows=[]
    for tid,r in ts.items():
        T=r['T'];res=[e for e in E if not set(e)&set(T)];attachments=[dict(center=t,incident=[dict(edge_index=i,edge=e,pair=sorted(set(e)-{t})) for i,e in enumerate(E) if t in e]) for t in T];assert res==r['residual_edges'] and attachments==r['attachment_maps'] and len(T)==9 and all(sum(t in e for e in E)==3 for t in T) and all(len(set(e)&set(T))<=1 for e in E) and r['vertices']==sorted(set(range(101))-set(T));costs[tid]=[cases[tid,s]['extra'] for s in range(512)];assert costs[tid]==summaries[tid]['costs'] and summaries[tid]['k']==r['base_tau']-22
        for s,c in enumerate(costs[tid]):assert c==cases[tid,s]['tau']-r['base_tau'] and cases[tid,s]['credit']==s.bit_count()-c
        rows.append(dict(tid=tid,T=T,base_tau=r['base_tau'],k=summaries[tid]['k'],residual_edges=len(res),attachment_pairs=sum(len(a['incident']) for a in attachments)))
    say(kind='setup',full_edges=E,T_rows=rows,representatives=list(reps),canonical_attainer='minimum integer mask among maximizing subsets',source_cases=23040);models={t:envelope(f) for t,f in costs.items()};records={};gaprows=coverchecks=0
    def detailed(t,s):
        f=costs[t];e=models[t];T=ts[t]['T'];Q,Z=all_attainers(f,e,s);out={}
        for name,attainers in [('Q',Q),('rZ',Z)]:
            out[name]=[]
            for a in attainers:
                q=cases[t,a];S={T[j] for j in indices(a,9)};C=set(q['residual_cover']);FC=set(q['full_cover']);constraints=[set(edge) for edge in ts[t]['residual_edges']]+[set(term['pair']) for m in ts[t]['attachment_maps'] if m['center'] in S for term in m['incident']];assert C<=set(ts[t]['vertices']) and not C&set(T) and len(C)==len(q['residual_cover'])==q['tau'] and all(C&edge for edge in constraints) and FC==C|(set(T)-S) and FC<=set(range(101)) and len(FC)==len(q['full_cover'])==9+ts[t]['base_tau']-q['credit'] and all(FC&set(edge) for edge in E);out[name].append(dict(mask=a,indices=indices(a,9),center_labels=[T[j] for j in indices(a,9)],cost=f[a],credit=a.bit_count()-f[a],tau=q['tau'],residual_cover=q['residual_cover'],full_cover=q['full_cover']))
        return dict(mask=s,indices=indices(s,9),center_labels=[T[j] for j in indices(s,9)],Q=e['Q'][s],rZ=e['rZ'][s],attainers=out)
    for t in reps:
        f=costs[t];e=models[t];gaps=[s for s in sorted(range(512),key=lambda s:(s.bit_count(),s)) if e['Q'][s]>e['rZ'][s]];Qsq=squares(e['Q']);Zsq=squares(e['rZ']);first=None if not gaps else detailed(t,gaps[0]);full=None if e['Q'][511]==e['rZ'][511] else detailed(t,511);coverchecks+=sum(len(w['attainers'][k]) for w in [first,full] if w is not None for k in ['Q','rZ']);assert e['Q'][511]==summaries[t]['k'];record=dict(kind='representative',tid=t,**e,zero_masks=[s for s,c in enumerate(f) if c==0],gap_masks=gaps,gap_count=len(gaps),max_gap=max(a-b for a,b in zip(e['Q'],e['rZ'])),first_gap=first,full_gap=full,Q_square=Qsq,rZ_square=Zsq,Q_matroid_rank=Qsq['submodular'],rZ_matroid_rank=Zsq['submodular'],Q_full=e['Q'][511],rZ_full=e['rZ'][511],k=summaries[t]['k']);records[t]=record;say(**record)
        for s in gaps:
            A,B=all_attainers(f,e,s);assert all(f[a]>0 for a in A);say(kind='strict_gap',tid=t,mask=s,indices=indices(s,9),center_labels=[ts[t]['T'][j] for j in indices(s,9)],Q=e['Q'][s],rZ=e['rZ'][s],Q_attainers=[[a,f[a],a.bit_count()-f[a]] for a in A],rZ_attainers=[[a,f[a],a.bit_count()-f[a]] for a in B]);gaprows+=1
    transported=gap_models=all_gaps=full_gaps=Qrank=Zrank=0
    for om in maps:
        a,b=om['source'],om['target'];p=om['permutation'];assert sorted(p)==list(range(9));left=models[a];right=models[b]
        for s in range(512):
            target=move(p,s);assert costs[a][s]==costs[b][target] and left['Q'][s]==right['Q'][target] and left['rZ'][s]==right['rZ'][target];qa=move(p,left['Q_attainer'][s]);za=move(p,left['rZ_attainer'][s]);assert qa&target==qa and za&target==za and qa.bit_count()-costs[b][qa]==right['Q'][target] and costs[b][za]==0 and za.bit_count()==right['rZ'][target];transported+=1
        gapcount=sum(q>z for q,z in zip(right['Q'],right['rZ']));gap_models+=gapcount>0;all_gaps+=gapcount;full_gaps+=right['Q'][511]>right['rZ'][511];Qrank+=records[a]['Q_matroid_rank'];Zrank+=records[a]['rZ_matroid_rank'];assert right['Q'][511]==summaries[b]['k'];say(kind='transport',source=a,target=b,permutation=p,Q=right['Q'],rZ=right['rZ'],canonical_Q_attainer=right['Q_attainer'],canonical_rZ_attainer=right['rZ_attainer'],Q_submodular=records[a]['Q_matroid_rank'],rZ_submodular=records[a]['rZ_matroid_rank'],gap_count=gapcount,Q_full=right['Q'][511],rZ_full=right['rZ'][511],k=summaries[b]['k'])
    controls={'zero_cost':[0]*8,'modular_cost':[s.bit_count() for s in range(8)],'rank_one_cost':[int(s!=0) for s in range(8)],'nonmatroid_zero':[int(s not in [0,1,2,4,6]) for s in range(8)]};controlrows={name:dict(**envelope(f),Q_square=squares(envelope(f)['Q']),rZ_square=squares(envelope(f)['rZ'])) for name,f in controls.items()};assert controlrows['rank_one_cost']['Q'][7]>controlrows['rank_one_cost']['rZ'][7] and controlrows['nonmatroid_zero']['Q']==controlrows['nonmatroid_zero']['rZ'] and not controlrows['nonmatroid_zero']['Q_square']['submodular'];rejected=False
    try:envelope([1,1])
    except AssertionError:rejected=True
    assert rejected;say(kind='controls',functions=controls,analyses=controlrows,nonzero_constant_rejected=True,scope='abstract set-function controls,not arithmetic recovery examples')
    strict=[t for t,r in records.items() if r['gap_count']];full=[t for t,r in records.items() if r['full_gap']];assert strict==[0,10,14,35,39] and full==[10,14,35,39] and gaprows==724 and max(r['max_gap'] for r in records.values())==1 and (sum(r['Q_matroid_rank'] for r in records.values()),sum(r['rZ_matroid_rank'] for r in records.values()))==(10,15) and (transported,gap_models,all_gaps,full_gaps,Qrank,Zrank)==(23040,14,1744,10,27,41);say(kind='summary',representative_functions=16,representative_entries=8192,equal_envelope_types=11,strict_gap_types=strict,strict_representative_entries=gaprows,max_gap=1,full_gap_types=full,Q_matroid_types=sum(r['Q_matroid_rank'] for r in records.values()),rZ_matroid_types=sum(r['rZ_matroid_rank'] for r in records.values()),detailed_cover_checks=coverchecks,T_choices=45,transported_entries=transported,strict_gap_models=gap_models,strict_labeled_entries=all_gaps,full_gap_models=full_gaps,Q_matroid_models=Qrank,rZ_matroid_models=Zrank,all_full_credit_equals_k=True,full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='finite optional-credit/zero-family comparison;source minima inherited,not universal recovery')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_optional_credit_io.py'))['run'](SELF,emit,{},'certificates')
