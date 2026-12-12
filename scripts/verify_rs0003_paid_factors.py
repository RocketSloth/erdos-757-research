#!/usr/bin/env python3
"""Independent named-subset enumeration; no producer mathematical imports."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
from itertools import product
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_paid_factors.py';ALL='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';OLD='audits/phase28-rs0003-optional-credit/certificates.jsonl';FACTOR='audits/phase28-rs0003-cost-interactions/certificates.jsonl';CERT='audits/phase28-rs0003-paid-factors/certificates.jsonl';FP='60d70f928fd881ef8aae8771c39dc43ab2e12bb7c4e2bdb125618fdee7e829cf';CP='f3544833b0850e34e55cbf878aa2536603d025f811540754ca44be79dddd9085'

def say(**r):print(json.dumps(r,sort_keys=True))
def names(s,n):return frozenset(i for i in range(n) if s&(1<<i))
def mask(v):return sum(1<<i for i in v)
def read(p):return [json.loads(s) for s in (ROOT/p).read_bytes().splitlines()]
def fingerprint(v):return sha256((json.dumps(v,separators=(',',':'))+'\n').encode()).hexdigest()
def direct(f):
    n=(len(f)-1).bit_length();sets=[names(s,n) for s in range(len(f))];Q=[];Z=[];qa=[];za=[];families=[]
    for S in sets:
        allowed=[a for a,A in enumerate(sets) if A<=S];q=max(len(sets[a])-f[a] for a in allowed);z=max(len(sets[a]) for a in allowed if f[a]==0);qs=[a for a in allowed if len(sets[a])-f[a]==q];zs=[a for a in allowed if f[a]==0 and len(sets[a])==z];Q.append(q);Z.append(z);qa.append(qs[0]);za.append(zs[0]);families.append((qs,zs))
    return dict(Q=Q,rZ=Z,Q_attainer=qa,rZ_attainer=za),families
def analyze(e):
    n=(len(e['Q'])-1).bit_length();sets=[names(s,n) for s in range(1<<n)];g=[q-z for q,z in zip(e['Q'],e['rZ'])];G=[s for s,v in enumerate(g) if v>0];mi=sorted((s for s in G if not any(sets[a]<sets[s] for a in G)),key=lambda s:(len(sets[s]),s));edges=[]
    for s in sorted(range(1<<n),key=lambda a:(len(sets[a]),a)):
        for i in range(n):
            if i not in sets[s]:edges.append([s,i,g[s],g[mask(sets[s]|{i})]])
    hist=dict(Counter(str((a,b)) for s,i,a,b in edges));first={key:next((r for r in edges if test(r[2],r[3])),None) for key,test in [('creation',lambda a,b:a<b),('disappearance',lambda a,b:a>b),('persistence',lambda a,b:a==b and a>0)]};up=not any(a>b for s,i,a,b in edges)
    if up:assert all((s in G)==any(sets[a]<=sets[s] for a in mi) for s in range(1<<n))
    return dict(gap=g,gap_masks=G,minimal_gap_masks=mi,transitions=edges,transition_histogram=hist,upward_closed=up,first=first)
def emit():
    src=read(ALL);old=read(OLD);fac=read(FACTOR);cert=read(CERT);assert len(cert)==64;E=src[0]['full_edges'];ts={r['tid']:r for r in src if r['kind']=='maximum_T'};ss={r['tid']:r for r in src if r['kind']=='T_summary'};cases={(r['tid'],r['bits']):r for r in src if r['kind']=='case'};orep={r['tid']:r for r in old if r['kind']=='representative'};ogap={(r['tid'],r['mask']):r for r in old if r['kind']=='strict_gap'};frep={r['tid']:r for r in fac if r['kind']=='representative'};crep={r['tid']:r for r in cert if r['kind']=='representative'};maps=[r for r in old if r['kind']=='transport'];ct={r['target']:r for r in cert if r['kind']=='transport'};expectedsetup=dict(kind='setup',full_edges=E,T_rows=[dict(tid=t,T=r['T'],base_tau=r['base_tau'],k=ss[t]['k']) for t,r in ts.items()],representatives=list(orep),auxiliary_factor_sha256_lf=FP,source_cases=23040);assert cert[0]==expectedsetup
    for t,r in ts.items():
        T=set(r['T']);assert len(T)==9 and r['vertices']==sorted(set(range(101))-T) and r['residual_edges']==[e for e in E if not T&set(e)] and all(len(T&set(e))<=1 for e in E)
        expected=[dict(center=v,incident=[dict(edge_index=i,edge=e,pair=sorted(set(e)-{v})) for i,e in enumerate(E) if v in e]) for v in r['T']];assert expected==r['attachment_maps'] and all(len(a['incident'])==3 for a in expected)
        assert len(ss[t]['costs'])==512
        for s,f in enumerate(ss[t]['costs']):assert f==cases[t,s]['extra']==cases[t,s]['tau']-r['base_tau'] and cases[t,s]['credit']==len(names(s,9))-f
    directs={};families={};analyses={};localscount=gapcount=gapfactors=attainerchecks=0;aggregate=Counter()
    def state(t,s):
        e=directs[t];T=ts[t]['T'];f=ss[t]['costs'];qs,zs=families[t][s]
        def records(aa):return [dict(mask=a,center_labels=[T[j] for j in sorted(names(a,9))],cost=f[a],credit=len(names(a,9))-f[a]) for a in aa]
        return dict(mask=s,indices=sorted(names(s,9)),center_labels=[T[j] for j in sorted(names(s,9))],Q=e['Q'][s],rZ=e['rZ'][s],Q_attainers=records(qs),rZ_attainers=records(zs))
    for t,oldr in orep.items():
        f=ss[t]['costs'];e,ff=direct(f);directs[t]=e;families[t]=ff;assert all(e[k]==oldr[k] for k in e);local=[];blocksets=[]
        for factor in frep[t]['factors']:
            B=factor['indices'];g=factor['values'];assert B==sorted(B) and g[0]==0 and min(g)>=0;blocksets.append(set(B));assert all(g[u]==f[mask(B[j] for j in names(u,len(B)))]-f[0] for u in range(len(g)));le,lf=direct(g);la=analyze(le);local.append((B,g,le,lf));expected=dict(indices=B,costs=g,**le,**la);assert expected==crep[t]['factors'][len(local)-1];localscount+=len(g);gapcount+=len(la['gap_masks']);gapfactors+=bool(la['gap_masks'])
        assert set.union(*blocksets)==set(range(9)) and sum(map(len,blocksets))==9 and len(local)==len(crep[t]['factors'])
        for s in range(512):
            S=names(s,9);us=[mask(j for j,v in enumerate(B) if v in S) for B,g,le,lf in local];assert f[s]==sum(g[u] for (B,g,le,lf),u in zip(local,us))
            for k in ['Q','rZ']:assert e[k][s]==sum(le[k][u] for (B,g,le,lf),u in zip(local,us))
            for k in ['Q_attainer','rZ_attainer']:assert e[k][s]==sum(mask(B[j] for j in names(le[k][u],len(B))) for (B,g,le,lf),u in zip(local,us))
            if (t,s) in ogap:
                for idx,k in enumerate(['Q_attainers','rZ_attainers']):
                    choices=[[mask(B[j] for j in names(v,len(B))) for v in lf[u][idx]] for (B,g,le,lf),u in zip(local,us)];combined=sorted(sum(v) for v in product(*choices));assert combined==ff[s][idx]==[v[0] for v in ogap[t,s][k]]
                    assert [[v,f[v],len(names(v,9))-f[v]] for v in combined]==ogap[t,s][k];attainerchecks+=len(combined)
        a=analyze(e);analyses[t]=a;witnesses={}
        for key,row in a['first'].items():
            witnesses[key]=None if row is None else dict(base=state(t,row[0]),added_index=row[1],added_center=ts[t]['T'][row[1]],after=state(t,row[0]|(1<<row[1])),before_gap=row[2],after_gap=row[3])
        expected=dict(kind='representative',tid=t,factors=crep[t]['factors'],**e,**a,minimal_coalitions=[state(t,s) for s in a['minimal_gap_masks']],witnesses=witnesses);assert expected==crep[t];aggregate.update(a['transition_histogram']);say(kind='independent_representative',tid=t,factor_entries=sum(len(g) for B,g,le,lf in local),gap_entries=len(a['gap_masks']),minimal_gap_masks=a['minimal_gap_masks'],transition_histogram=a['transition_histogram'],upward_closed=a['upward_closed'])
    assert all((g>0)==({1,2,3}<=names(s,9) and not {0,4,5}&names(s,9)) for s,g in enumerate(analyses[0]['gap']));assert analyses[0]['first']['disappearance']==[14,0,1,0];assert (directs[0]['Q'][14],directs[0]['rZ'][14],directs[0]['Q'][15],directs[0]['rZ'][15])==(2,1,2,2)
    entries=edgescount=minima=disappear=0
    for m in maps:
        a,b,p=m['source'],m['target'],m['permutation'];assert sorted(p)==list(range(9));e,ff=direct(ss[b]['costs']);ga=analyze(e);image=lambda s:mask(p[i] for i in names(s,9))
        for s in range(512):assert ss[a]['costs'][s]==ss[b]['costs'][image(s)] and directs[a]['Q'][s]==e['Q'][image(s)] and directs[a]['rZ'][s]==e['rZ'][image(s)];entries+=1
        lookup={(s,i):(x,y) for s,i,x,y in ga['transitions']}
        for s,i,x,y in analyses[a]['transitions']:assert lookup[image(s),p[i]]==(x,y);edgescount+=1
        assert sorted(image(s) for s in analyses[a]['minimal_gap_masks'])==sorted(ga['minimal_gap_masks']);minima+=len(ga['minimal_gap_masks']);disappear+=sum(x>y for s,i,x,y in ga['transitions']);assert ct[b]==dict(kind='transport',source=a,target=b,permutation=p,minimal_gap_masks=ga['minimal_gap_masks'],gap_sha256_lf=fingerprint(ga['gap']),transition_sha256_lf=fingerprint(ga['transitions']),transition_histogram=ga['transition_histogram'],upward_closed=ga['upward_closed'])
    controls=next(r for r in cert if r['kind']=='controls');left,right=[0,-1],[0,1];bad=[left[s&1]+right[s>>1] for s in range(4)];be=direct(bad)[0];le=direct(left)[0];re=direct(right)[0];assert be['rZ'][3]==2 and le['rZ'][1]+re['rZ'][1]==0 and be['Q'][3]==le['Q'][1]+re['Q'][1];good1,good2=[0,0],[0,1];good=[good1[s&1]+good2[s>>1] for s in range(4)];ge=direct(good)[0];assert ge['Q']==ge['rZ']==[0,1,0,1];assert controls==dict(kind='controls',negative_factors=[left,right],signed_sum=bad,global_envelope=be,local_envelopes=[le,re],zero_rank_factorization_fails=True,credit_factorization_holds=True,nonnegative_factors=[good1,good2],nonnegative_sum=good,nonnegative_envelope=ge,scope='abstract factor controls,outside nonnegative hypotheses for signed example;not arithmetic hosts')
    mins=[s for a in analyses.values() for s in a['minimal_gap_masks']];summary=dict(kind='summary',representative_functions=16,factor_occurrences=65,coupled_factor_occurrences=17,local_factor_entries=localscount,gap_factor_occurrences=gapfactors,local_strict_gap_entries=gapcount,representative_entries=8192,strict_representative_entries=724,minimal_representative_coalitions=len(mins),minimal_size_histogram={str(k):v for k,v in Counter(len(names(s,9)) for s in mins).items()},representative_transitions=36864,transition_histogram=dict(aggregate),disappearance_types=[t for t,a in analyses.items() if not a['upward_closed']],strict_attainer_checks=attainerchecks,type0_gap_predicate=dict(required_on=[1,2,3],required_off=[0,4,5],unrestricted=[6,7,8]),T_choices=45,transported_entries=entries,transported_transitions=edgescount,minimal_labeled_coalitions=minima,labeled_disappearance_edges=disappear,full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='conditional factor proof/finite paid-gap transitions;not arbitrary-host recovery');assert summary==cert[-1] and (localscount,gapcount,gapfactors,entries,edgescount,minima,disappear,len(mins))==(1764,183,5,23040,103680,56,96,17);say(**summary)
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_paid_factors_io.py'))['run'](SELF,emit,{FACTOR:FP,CERT:CP},'independent')
