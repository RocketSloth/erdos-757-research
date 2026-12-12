#!/usr/bin/env python3
"""Disjoint maximum transforms, Cartesian attainers and complete gap edges."""
from pathlib import Path
from collections import Counter
from itertools import product
from hashlib import sha256
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_paid_factors.py';ALL='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';OLD='audits/phase28-rs0003-optional-credit/certificates.jsonl';FACTOR='audits/phase28-rs0003-cost-interactions/certificates.jsonl';FACTOR_PIN='60d70f928fd881ef8aae8771c39dc43ab2e12bb7c4e2bdb125618fdee7e829cf'
def say(**r):print(json.dumps(r,sort_keys=True))
def I(s,n):return [i for i in range(n) if s>>i&1]
def move(p,s):return sum(1<<p[i] for i in I(s,len(p)))
def project(B,s):return sum(1<<j for j,v in enumerate(B) if s>>v&1)
def subs(s):
    a=s
    while True:
        yield a
        if not a:break
        a=(a-1)&s
def env(f):
    n=(len(f)-1).bit_length();Q=[s.bit_count()-c for s,c in enumerate(f)];Z=[s.bit_count() if c==0 else -10000 for s,c in enumerate(f)];qa=list(range(1<<n));za=[s if f[s]==0 else None for s in range(1<<n)]
    for i in range(n):
        for s in range(1<<n):
            if not s>>i&1:continue
            a=s^(1<<i)
            if Q[a]>Q[s] or (Q[a]==Q[s] and qa[a]<qa[s]):Q[s],qa[s]=Q[a],qa[a]
            if Z[a]>Z[s] or (Z[a]==Z[s] and za[a] is not None and (za[s] is None or za[a]<za[s])):Z[s],za[s]=Z[a],za[a]
    return dict(Q=Q,rZ=Z,Q_attainer=qa,rZ_attainer=za)
def gap_analysis(Q,Z,n):
    gap=[a-b for a,b in zip(Q,Z)];G=[s for s,g in enumerate(gap) if g>0];minimal=sorted([s for s in G if not any(a!=s and a&s==a for a in G)],key=lambda s:(s.bit_count(),s));edges=[[s,i,gap[s],gap[s|(1<<i)]] for s in sorted(range(1<<n),key=lambda s:(s.bit_count(),s)) for i in range(n) if not s>>i&1];hist={str(k):v for k,v in Counter((a,b) for s,i,a,b in edges).items()};first={name:next(([s,i,a,b] for s,i,a,b in edges if predicate(a,b)),None) for name,predicate in [('creation',lambda a,b:a<b),('disappearance',lambda a,b:a>b),('persistence',lambda a,b:a==b and a>0)]};up=first['disappearance'] is None
    if up:assert all((gap[s]>0)==any(s&a==a for a in minimal) for s in range(1<<n))
    return dict(gap=gap,gap_masks=G,minimal_gap_masks=minimal,transitions=edges,transition_histogram=hist,upward_closed=up,first=first)
def fingerprint(v):return sha256((json.dumps(v,separators=(',',':'))+'\n').encode()).hexdigest()
def emit():
    src=[json.loads(s) for s in (ROOT/ALL).read_bytes().splitlines()];old=[json.loads(s) for s in (ROOT/OLD).read_bytes().splitlines()];fac=[json.loads(s) for s in (ROOT/FACTOR).read_bytes().splitlines()];E=src[0]['full_edges'];ts={r['tid']:r for r in src if r['kind']=='maximum_T'};cases={(r['tid'],r['bits']):r for r in src if r['kind']=='case'};summaries={r['tid']:r for r in src if r['kind']=='T_summary'};oldreps={r['tid']:r for r in old if r['kind']=='representative'};oldgap={(r['tid'],r['mask']):r for r in old if r['kind']=='strict_gap'};maps=[r for r in old if r['kind']=='transport'];factors={r['tid']:r['factors'] for r in fac if r['kind']=='representative'};assert len(ts)==45 and len(oldreps)==16 and len(factors)==16 and len(maps)==45;costs={};Trows=[]
    for t,r in ts.items():
        T=r['T'];res=[e for e in E if not set(e)&set(T)];a=[dict(center=v,incident=[dict(edge_index=i,edge=e,pair=sorted(set(e)-{v})) for i,e in enumerate(E) if v in e]) for v in T];assert res==r['residual_edges'] and a==r['attachment_maps'] and len(T)==9 and r['vertices']==sorted(set(range(101))-set(T)) and all(sum(v in e for e in E)==3 for v in T) and all(len(set(e)&set(T))<=1 for e in E);costs[t]=summaries[t]['costs'];assert len(costs[t])==512
        for s,c in enumerate(costs[t]):assert c==cases[t,s]['extra']==cases[t,s]['tau']-r['base_tau'] and cases[t,s]['credit']==s.bit_count()-c
        Trows.append(dict(tid=t,T=T,base_tau=r['base_tau'],k=summaries[t]['k']))
    say(kind='setup',full_edges=E,T_rows=Trows,representatives=list(oldreps),auxiliary_factor_sha256_lf=FACTOR_PIN,source_cases=23040);records={};local_entries=local_gap_entries=gapfactors=attainerchecks=0;aggregate=Counter()
    def state(t,s):
        f=costs[t];r=oldreps[t];T=ts[t]['T'];Q=[a for a in sorted(subs(s)) if a.bit_count()-f[a]==r['Q'][s]];Z=[a for a in sorted(subs(s)) if f[a]==0 and a.bit_count()==r['rZ'][s]];return dict(mask=s,indices=I(s,9),center_labels=[T[j] for j in I(s,9)],Q=r['Q'][s],rZ=r['rZ'][s],Q_attainers=[dict(mask=a,center_labels=[T[j] for j in I(a,9)],cost=f[a],credit=a.bit_count()-f[a]) for a in Q],rZ_attainers=[dict(mask=a,center_labels=[T[j] for j in I(a,9)],cost=f[a],credit=a.bit_count()-f[a]) for a in Z])
    for t,oldr in oldreps.items():
        local=[]
        for a in factors[t]:
            B=a['indices'];g=a['values'];assert g[0]==0 and all(c>=0 for c in g) and all(g[u]==costs[t][move(B,u)]-costs[t][0] for u in range(1<<len(B)));e=env(g);analysis=gap_analysis(e['Q'],e['rZ'],len(B));local.append(dict(indices=B,costs=g,**e,**analysis));local_entries+=len(g);local_gap_entries+=len(analysis['gap_masks']);gapfactors+=bool(analysis['gap_masks'])
        reconstructed={k:[] for k in ['Q','rZ','Q_attainer','rZ_attainer']}
        for s in range(512):
            assert costs[t][s]==sum(a['costs'][project(a['indices'],s)] for a in local)
            for k in ['Q','rZ']:reconstructed[k].append(sum(a[k][project(a['indices'],s)] for a in local))
            for k in ['Q_attainer','rZ_attainer']:reconstructed[k].append(sum(move(a['indices'],a[k][project(a['indices'],s)]) for a in local))
        assert all(reconstructed[k]==oldr[k] for k in reconstructed)
        for s in oldr['gap_masks']:
            for name,k in [('Q','Q_attainers'),('rZ','rZ_attainers')]:
                choices=[]
                for a in local:
                    u=project(a['indices'],s);choices.append([move(a['indices'],v) for v in subs(u) if (v.bit_count()-a['costs'][v]==a[name][u] if name=='Q' else a['costs'][v]==0 and v.bit_count()==a[name][u])])
                actual=sorted(sum(v) for v in product(*choices));expected=[row[0] for row in oldgap[t,s][k]];assert actual==expected;attainerchecks+=len(actual)
        analysis=gap_analysis(reconstructed['Q'],reconstructed['rZ'],9);witnesses={name:None if row is None else dict(base=state(t,row[0]),added_index=row[1],added_center=ts[t]['T'][row[1]],after=state(t,row[0]|(1<<row[1])),before_gap=row[2],after_gap=row[3]) for name,row in analysis['first'].items()};minimal=[state(t,s) for s in analysis['minimal_gap_masks']];record=dict(kind='representative',tid=t,factors=local,**reconstructed,**analysis,minimal_coalitions=minimal,witnesses=witnesses);records[t]=record;aggregate.update(analysis['transition_histogram']);say(**record)
    r0=records[0];assert all((g>0)==(s&14==14 and s&49==0) for s,g in enumerate(r0['gap']));assert r0['first']['disappearance']==[14,0,1,0]
    transported=edgescount=labelmin=labeldisappear=0
    for om in maps:
        a,b=om['source'],om['target'];p=om['permutation'];assert sorted(p)==list(range(9));right=env(costs[b]);ga=gap_analysis(right['Q'],right['rZ'],9);source=records[a]
        for s in range(512):u=move(p,s);assert source['Q'][s]==right['Q'][u] and source['rZ'][s]==right['rZ'][u];transported+=1
        lookup={(s,i):(x,y) for s,i,x,y in ga['transitions']}
        for s,i,x,y in source['transitions']:assert lookup[move(p,s),p[i]]==(x,y);edgescount+=1
        assert sorted(move(p,s) for s in source['minimal_gap_masks'])==sorted(ga['minimal_gap_masks']);labelmin+=len(ga['minimal_gap_masks']);labeldisappear+=sum(x>y for s,i,x,y in ga['transitions']);say(kind='transport',source=a,target=b,permutation=p,minimal_gap_masks=ga['minimal_gap_masks'],gap_sha256_lf=fingerprint(ga['gap']),transition_sha256_lf=fingerprint(ga['transitions']),transition_histogram=ga['transition_histogram'],upward_closed=ga['upward_closed'])
    bad=[0,-1,1,0];left=[0,-1];right=[0,1];be=env(bad);le=env(left);re=env(right);assert be['rZ'][3]==2 and le['rZ'][1]+re['rZ'][1]==0 and be['Q'][3]==le['Q'][1]+re['Q'][1];good1=[0,0];good2=[0,1];good=[good1[s&1]+good2[(s>>1)&1] for s in range(4)];ge=env(good);assert ge['Q']==ge['rZ']==[0,1,0,1];say(kind='controls',negative_factors=[left,right],signed_sum=bad,global_envelope=be,local_envelopes=[le,re],zero_rank_factorization_fails=True,credit_factorization_holds=True,nonnegative_factors=[good1,good2],nonnegative_sum=good,nonnegative_envelope=ge,scope='abstract factor controls,outside nonnegative hypotheses for signed example;not arithmetic hosts')
    mins=[s for r in records.values() for s in r['minimal_gap_masks']];assert (local_entries,local_gap_entries,gapfactors,transported,edgescount,labelmin,labeldisappear)==(1764,183,5,23040,103680,56,96) and dict(aggregate)=={'(0, 0)':32912,'(0, 1)':1364,'(1, 0)':24,'(1, 1)':2564};say(kind='summary',representative_functions=16,factor_occurrences=65,coupled_factor_occurrences=17,local_factor_entries=local_entries,gap_factor_occurrences=gapfactors,local_strict_gap_entries=local_gap_entries,representative_entries=8192,strict_representative_entries=724,minimal_representative_coalitions=len(mins),minimal_size_histogram=dict(Counter(s.bit_count() for s in mins)),representative_transitions=36864,transition_histogram=dict(aggregate),disappearance_types=[t for t,r in records.items() if not r['upward_closed']],strict_attainer_checks=attainerchecks,type0_gap_predicate=dict(required_on=[1,2,3],required_off=[0,4,5],unrestricted=[6,7,8]),T_choices=45,transported_entries=transported,transported_transitions=edgescount,minimal_labeled_coalitions=labelmin,labeled_disappearance_edges=labeldisappear,full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='conditional factor proof/finite paid-gap transitions;not arbitrary-host recovery')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_paid_factors_io.py'))['run'](SELF,emit,{FACTOR:FACTOR_PIN},'certificates')
