#!/usr/bin/env python3
"""Independent direct subset maxima, all-pair rank tests and named covers."""
from pathlib import Path
from itertools import combinations
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_optional_credit.py';ALL='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';OLD='audits/phase28-rs0003-marginal-squares/certificates.jsonl';CERT='audits/phase28-rs0003-optional-credit/certificates.jsonl';CERT_PIN='778eed6d94ade50e42f09180162810c64480c400ff29d225e566b8df21cba404'
def say(**r):print(json.dumps(r,sort_keys=True))
def number(A):return sum(2**i for i in A)
def named(s,n):return frozenset(i for i in range(n) if (s//2**i)%2)
def candidates(S):return [frozenset(A) for k in range(len(S)+1) for A in combinations(sorted(S),k)]
def direct(f):
    n=(len(f)-1).bit_length();assert len(f)==1<<n and f[0]==0 and all(isinstance(c,int) and c>=0 for c in f);sets=[named(s,n) for s in range(1<<n)];assert all(f[number(S)]<=f[number(S|{i})] for S in sets for i in range(n));Q=[];Z=[];qa=[];za=[];scans=0
    for S in sets:
        data=[(number(A),len(A)-f[number(A)],f[number(A)],len(A)) for A in candidates(S)];scans+=len(data);best=max(q for a,q,c,k in data);zero=max(k for a,q,c,k in data if c==0);Q.append(best);Z.append(zero);qa.append(min(a for a,q,c,k in data if q==best));za.append(min(a for a,q,c,k in data if c==0 and k==zero))
    assert Q[0]==Z[0]==0
    for S in sets:
        s=number(S);assert 0<=Z[s]<=Q[s]<=len(S) and (Q[s]==len(S))==(f[s]==0)==(Z[s]==len(S))
        for i in range(n):assert Q[number(S|{i})]-Q[s] in [0,1] and Z[number(S|{i})]-Z[s] in [0,1]
    return dict(raw_credit=[len(S)-f[number(S)] for S in sets],Q=Q,rZ=Z,Q_attainer=qa,rZ_attainer=za),scans
def square_test(F):
    n=(len(F)-1).bit_length();sets=sorted([named(s,n) for s in range(1<<n)],key=lambda A:(len(A),number(A)));hist={};first=None
    for S in sets:
        for i,j in combinations(sorted(set(range(n))-S),2):
            values=[F[number(A)] for A in [S,S|{i},S|{j},S|{i,j}]];d=(values[3]-values[2])-(values[1]-values[0]);hist[str(d)]=hist.get(str(d),0)+1
            if d>0 and first is None:first=dict(base=number(S),indices=[i,j],values=values,square=d)
    return dict(histogram=hist,submodular=first is None,first_violation=first)
def pair_test(Q,Z):
    n=(len(Q)-1).bit_length();sets=[named(s,n) for s in range(1<<n)];q={A:Q[number(A)] for A in sets};z={A:Z[number(A)] for A in sets};qh={};zh={};count=0
    for A in sets:
        for B in sets:
            U=A|B;I=A&B;dq=q[A]+q[B]-q[U]-q[I];dz=z[A]+z[B]-z[U]-z[I];qh[str(dq)]=qh.get(str(dq),0)+1;zh[str(dz)]=zh.get(str(dz),0)+1;count+=1
    return dict(ordered_pairs=count,Q_slack_histogram=qh,rZ_slack_histogram=zh,Q_submodular=not any(int(k)<0 for k in qh),rZ_submodular=not any(int(k)<0 for k in zh))
def attainers(f,e,s):
    data=[(number(A),len(A)-f[number(A)],f[number(A)],len(A)) for A in candidates(named(s,(len(f)-1).bit_length()))];Q=sorted(a for a,q,c,k in data if q==e['Q'][s]);Z=sorted(a for a,q,c,k in data if c==0 and k==e['rZ'][s]);assert Q and Z and Q[0]==e['Q_attainer'][s] and Z[0]==e['rZ_attainer'][s];return Q,Z
def emit():
    src=[json.loads(s) for s in (ROOT/ALL).read_bytes().splitlines()];old=[json.loads(s) for s in (ROOT/OLD).read_bytes().splitlines()];cert=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];E=src[0]['full_edges'];ts={r['tid']:r for r in src if r['kind']=='maximum_T'};cases={(r['tid'],r['bits']):r for r in src if r['kind']=='case'};summaries={r['tid']:r for r in src if r['kind']=='T_summary'};reps={r['tid']:r for r in old if r['kind']=='representative'};maps=[r for r in old if r['kind']=='transport'];assert len(ts)==45 and len(cases)==23040 and len(reps)==16 and len(maps)==45;costs={};rows=[]
    for tid,r in ts.items():
        T=r['T'];assert len(T)==9 and all(sum(v in e for e in E)==3 for v in T) and all(len(set(e)&set(T))<=1 for e in E);res=[e for e in E if all(v not in T for v in e)];attachments=[dict(center=v,incident=[dict(edge_index=i,edge=e,pair=sorted(u for u in e if u!=v)) for i,e in enumerate(E) if v in e]) for v in T];assert res==r['residual_edges'] and attachments==r['attachment_maps'] and r['vertices']==[v for v in range(101) if v not in T];costs[tid]=[]
        for s in range(512):q=cases[tid,s];assert q['extra']==q['tau']-r['base_tau']==summaries[tid]['costs'][s] and q['credit']==len(named(s,9))-q['extra'];costs[tid].append(q['extra'])
        assert summaries[tid]['k']==r['base_tau']-22;rows.append(dict(tid=tid,T=T,base_tau=r['base_tau'],k=summaries[tid]['k'],residual_edges=len(res),attachment_pairs=sum(len(a['incident']) for a in attachments)))
    assert cert[0]==dict(kind='setup',full_edges=E,T_rows=rows,representatives=list(reps),canonical_attainer='minimum integer mask among maximizing subsets',source_cases=23040);models={};scan_counts={}
    for t,f in costs.items():models[t],scan_counts[t]=direct(f)
    def detail(t,s):
        f=costs[t];e=models[t];T=ts[t]['T'];Q,Z=attainers(f,e,s);out={}
        for name,choices in [('Q',Q),('rZ',Z)]:
            out[name]=[]
            for a in choices:
                q=cases[t,a];omitted={T[j] for j in named(a,9)};C=set(q['residual_cover']);FC=set(q['full_cover']);constraints=[set(edge) for edge in E if not set(edge)&set(T)]+[set(edge)-{v} for v in omitted for edge in E if v in edge];assert C<=set(ts[t]['vertices']) and not C&set(T) and len(C)==len(q['residual_cover'])==q['tau'] and all(C&edge for edge in constraints) and FC==C|(set(T)-omitted) and FC<=set(range(101)) and len(FC)==len(q['full_cover'])==9+ts[t]['base_tau']-q['credit'] and all(FC&set(edge) for edge in E);I=sorted(named(a,9));out[name].append(dict(mask=a,indices=I,center_labels=[T[j] for j in I],cost=f[a],credit=len(I)-f[a],tau=q['tau'],residual_cover=q['residual_cover'],full_cover=q['full_cover']))
        I=sorted(named(s,9));return dict(mask=s,indices=I,center_labels=[T[j] for j in I],Q=e['Q'][s],rZ=e['rZ'][s],attainers=out)
    records={};gapdata=[];coverchecks=paircount=0;received={r['tid']:r for r in cert if r['kind']=='representative'};assert set(received)==set(reps)
    for t in reps:
        f=costs[t];e=models[t];gaps=sorted([s for s in range(512) if e['Q'][s]>e['rZ'][s]],key=lambda s:(len(named(s,9)),s));Qsq=square_test(e['Q']);Zsq=square_test(e['rZ']);first=None if not gaps else detail(t,gaps[0]);full=None if e['Q'][511]==e['rZ'][511] else detail(t,511);coverchecks+=sum(len(w['attainers'][k]) for w in [first,full] if w is not None for k in ['Q','rZ']);assert e['Q'][511]==summaries[t]['k'];row=dict(kind='representative',tid=t,**e,zero_masks=[s for s,c in enumerate(f) if c==0],gap_masks=gaps,gap_count=len(gaps),max_gap=max(a-b for a,b in zip(e['Q'],e['rZ'])),first_gap=first,full_gap=full,Q_square=Qsq,rZ_square=Zsq,Q_matroid_rank=Qsq['submodular'],rZ_matroid_rank=Zsq['submodular'],Q_full=e['Q'][511],rZ_full=e['rZ'][511],k=summaries[t]['k']);assert row==received[t];records[t]=row;assert Qsq['submodular']==(e['Q']==e['rZ'] and Zsq['submodular']) and Zsq['submodular']==(summaries[t]['exchange_counterexample'] is None)
        pair=pair_test(e['Q'],e['rZ']);assert pair['ordered_pairs']==262144 and pair['Q_submodular']==Qsq['submodular'] and pair['rZ_submodular']==Zsq['submodular'];paircount+=pair['ordered_pairs'];say(kind='independent_envelope_pair_audit',tid=t,direct_subset_candidates=scan_counts[t],**pair)
        for s in gaps:
            A,B=attainers(f,e,s);assert all(f[a]>0 for a in A);gapdata.append(dict(kind='strict_gap',tid=t,mask=s,indices=sorted(named(s,9)),center_labels=[ts[t]['T'][j] for j in sorted(named(s,9))],Q=e['Q'][s],rZ=e['rZ'][s],Q_attainers=[[a,f[a],len(named(a,9))-f[a]] for a in A],rZ_attainers=[[a,f[a],len(named(a,9))-f[a]] for a in B]))
    assert [r for r in cert if r['kind']=='strict_gap']==gapdata and len(gapdata)==724
    trans=[r for r in cert if r['kind']=='transport'];assert len(trans)==45;transported=gapmodels=allgaps=fullgaps=Qrank=Zrank=0
    for om,r in zip(maps,trans):
        a,b=om['source'],om['target'];p=om['permutation'];assert len(p)==9 and set(p)==set(range(9));left=models[a];right=models[b]
        for s in range(512):
            target=number(p[v] for v in named(s,9));qa=number(p[v] for v in named(left['Q_attainer'][s],9));za=number(p[v] for v in named(left['rZ_attainer'][s],9));assert costs[a][s]==costs[b][target] and left['Q'][s]==right['Q'][target] and left['rZ'][s]==right['rZ'][target] and named(qa,9)<=named(target,9) and named(za,9)<=named(target,9) and len(named(qa,9))-costs[b][qa]==right['Q'][target] and costs[b][za]==0 and len(named(za,9))==right['rZ'][target];transported+=1
        Qsub=square_test(right['Q'])['submodular'];Zsub=square_test(right['rZ'])['submodular'];gapcount=sum(q>z for q,z in zip(right['Q'],right['rZ']));gapmodels+=gapcount>0;allgaps+=gapcount;fullgaps+=right['Q'][511]>right['rZ'][511];Qrank+=Qsub;Zrank+=Zsub;assert right['Q'][511]==summaries[b]['k'] and Zsub==(summaries[b]['exchange_counterexample'] is None);assert r==dict(kind='transport',source=a,target=b,permutation=p,Q=right['Q'],rZ=right['rZ'],canonical_Q_attainer=right['Q_attainer'],canonical_rZ_attainer=right['rZ_attainer'],Q_submodular=Qsub,rZ_submodular=Zsub,gap_count=gapcount,Q_full=right['Q'][511],rZ_full=right['rZ'][511],k=summaries[b]['k'])
    functions={'zero_cost':[0]*8,'modular_cost':[len(named(s,3)) for s in range(8)],'rank_one_cost':[int(bool(named(s,3))) for s in range(8)],'nonmatroid_zero':[int(named(s,3) not in [frozenset(),frozenset([0]),frozenset([1]),frozenset([2]),frozenset([1,2])]) for s in range(8)]};controls={}
    for name,f in functions.items():
        e,_=direct(f);qs=square_test(e['Q']);zs=square_test(e['rZ']);pair=pair_test(e['Q'],e['rZ']);assert pair['Q_submodular']==qs['submodular'] and pair['rZ_submodular']==zs['submodular'];controls[name]=dict(**e,Q_square=qs,rZ_square=zs)
    assert controls['rank_one_cost']['Q'][7]>controls['rank_one_cost']['rZ'][7] and controls['nonmatroid_zero']['Q']==controls['nonmatroid_zero']['rZ'] and not controls['nonmatroid_zero']['Q_square']['submodular'];rejected=False
    try:direct([1,1])
    except AssertionError:rejected=True
    assert rejected;assert next(r for r in cert if r['kind']=='controls')==dict(kind='controls',functions=functions,analyses=controls,nonzero_constant_rejected=True,scope='abstract set-function controls,not arithmetic recovery examples')
    strict=[t for t,r in records.items() if r['gap_count']];full=[t for t,r in records.items() if r['full_gap']];assert strict==[0,10,14,35,39] and full==[10,14,35,39] and max(r['max_gap'] for r in records.values())==1 and (sum(r['Q_matroid_rank'] for r in records.values()),sum(r['rZ_matroid_rank'] for r in records.values()))==(10,15) and (transported,gapmodels,allgaps,fullgaps,Qrank,Zrank,paircount)==(23040,14,1744,10,27,41,4194304);assert sum(scan_counts[t] for t in reps)==314928;expected=dict(kind='summary',representative_functions=16,representative_entries=8192,equal_envelope_types=11,strict_gap_types=strict,strict_representative_entries=724,max_gap=1,full_gap_types=full,Q_matroid_types=sum(r['Q_matroid_rank'] for r in records.values()),rZ_matroid_types=sum(r['rZ_matroid_rank'] for r in records.values()),detailed_cover_checks=coverchecks,T_choices=45,transported_entries=transported,strict_gap_models=gapmodels,strict_labeled_entries=allgaps,full_gap_models=fullgaps,Q_matroid_models=Qrank,rZ_matroid_models=Zrank,all_full_credit_equals_k=True,full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='finite optional-credit/zero-family comparison;source minima inherited,not universal recovery');assert cert[-1]==expected and len(cert)==788
    say(kind='summary',representative_functions=16,representative_entries=8192,representative_subset_candidates=314928,all_model_subset_candidates=sum(scan_counts.values()),ordered_subset_pairs_per_family=paircount,total_Q_rZ_pair_inequalities=2*paircount,strict_gap_types=strict,strict_representative_entries=724,T_choices=45,transported_entries=transported,strict_gap_models=gapmodels,strict_labeled_entries=allgaps,full_gap_models=fullgaps,Q_matroid_types=10,rZ_matroid_types=15,Q_matroid_models=Qrank,rZ_matroid_models=Zrank,detailed_cover_checks=coverchecks,full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='independent direct-subset/all-pair/named-cover audit;not human review or formal certification')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_optional_credit_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
