#!/usr/bin/env python3
"""Separate cardinality/weighted matching DP;no producer mathematics imports."""
from pathlib import Path
from functools import cache
from itertools import combinations
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_positive_cost.py'
CERT='audits/phase28-rs0003-positive-cost/certificates.jsonl';CERT_PIN='5384cfdb10ea48b51160a09d263ed1b9fc0bcb5996fa27a5daf4904c7295a764';SOURCE='audits/phase28-rs0003-zero-cost-families/certificates.jsonl'
def say(**r):print(json.dumps(r,sort_keys=True))
def make_dp(n,es):
    adj=[sum(1<<j for j in range(n) if (min(i,j),max(i,j)) in es) for i in range(n)]
    @cache
    def dp(s,A):
        if not s:return 0,0,()
        b=s&-s;i=b.bit_length()-1;r=s^b;best=dp(r,A);nb=adj[i]&r
        while nb:
            c=nb&-nb;nb-=c;j=c.bit_length()-1;k,q,M=dp(r^c,A);candidate=(k+1,q+int(bool(A&b))+int(bool(A&c)),tuple(sorted(M+((i,j),))))
            if (-candidate[0],candidate[1],candidate[2])<(-best[0],best[1],best[2]):best=candidate
        return best
    return dp
def check_matching(M,es,n):
    used=set()
    for u,v in M:assert 0<=u<v<n and (u,v) in es and u not in used and v not in used;used.update((u,v))
    return used
def emit():
    data=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];src=[json.loads(s) for s in (ROOT/SOURCE).read_bytes().splitlines()];oldcs=[r for r in src if r['kind']=='component'];cs=[r for r in data if r['kind']=='component'];hist=Counter();circuits=Counter();total=low=mismatch=weighted_states=0;maxq=maxe=0
    assert len(cs)==len(oldcs)==679
    for i,(c,old) in enumerate(zip(cs,oldcs,strict=True)):
        assert c['id']==old['id']==i and c['vertices']==old['vertices'] and c['edges']==old['edges'] and c['representatives']==old['representatives'] and c['tau']==old['tau'];es=c['edges'];degree=Counter(v for e in es for v in e);assert max(degree.values(),default=0)<=2 and all(len(e)==len(set(e))==3 for e in es)
        eligible=[(min(v for v in e if degree[v]==1),j) for j,e in enumerate(es) if any(degree[v]==1 for v in e)];assert sorted(v for v,j in eligible)==c['representatives'];edgebit={v:1<<j for v,j in eligible};pairs={(a,b) for a,b in combinations(range(len(es)),2) if set(es[a])&set(es[b])};dp=make_dp(len(es),pairs);full=(1<<len(es))-1;nu=dp(full,0)[0];assert len(es)-nu==c['tau'];cost=[];witnesses=[]
        for s,row in enumerate(c['profiles']):
            A=[v for j,v in enumerate(c['representatives']) if s>>j&1];D=sum(edgebit[v] for v in A);deleted=dp(full^D,0)[0];e=nu-deleted;k,q,M=dp(full,D);assert k==nu and row['bits']==s and row['representatives']==A and row['extra']==e==old['profiles'][s]['extra'] and row['nullity']==q and row['lower_slack']==2*e-q>=0 and row['upper_slack']==q-e>=0
            used=check_matching(M,pairs,len(es));assert len(M)==nu and (sum(1<<v for v in used)&D).bit_count()==q;C=row['cover'];assert len(C)==len(set(C))==c['tau']+e and set(A)<=set(C)<=set(c['vertices']) and all(set(f)&set(C) for f in es);cost.append(e);witnesses.append(dict(bits=s,selected_edge_vertices=D,maximum_matching=M,saturated_selected=q,extra=e))
            r=s.bit_count()-q;free=row['maximum_free_subset'];assert row['rank']==r==old['rank_table'][s] and free&s==free and free.bit_count()==r and old['profiles'][free]['extra']==0
            hist[s.bit_count(),e,q]+=1;total+=1;low+=s.bit_count()<=3;mismatch+=e!=q;maxq=max(maxq,q);maxe=max(maxe,e)
        # Full zero-family rank is recomputed with an independent subset recurrence.
        rank=[]
        for s,e in enumerate(cost):rank.append(s.bit_count() if e==0 else max(rank[s^(1<<j)] for j in range(len(c['representatives'])) if s>>j&1))
        assert rank==old['rank_table'] and len(cost)==1<<len(c['representatives'])
        circuits0=[s for s,e in enumerate(cost) if e and all(cost[s^(1<<j)]==0 for j in range(len(c['representatives'])) if s>>j&1)];assert circuits0==c['circuit_masks']==old['circuit_masks'];circuits.update(s.bit_count() for s in circuits0);weighted_states+=dp.cache_info().currsize
        say(kind='component_checked',id=i,subsets=len(cost),weighted_matching_states=dp.cache_info().currsize,witnesses=witnesses)
    controls=[r for r in data if r['kind']=='control_graph'];seen=set();ch=Counter();sets=0
    for c in controls:
        n=c['n'];complete=list(combinations(range(n),2));es={e for j,e in enumerate(complete) if c['graph']>>j&1};assert c['edges']==list(map(list,sorted(es))) and (n,c['graph']) not in seen;seen.add((n,c['graph']));dp=make_dp(n,es);full=(1<<n)-1;nu=dp(full,0)[0];assert nu==c['nu'] and len(c['profiles'])==1<<n;values=[]
        for A,r in enumerate(c['profiles']):
            e=nu-dp(full^A,0)[0];k,q,M=dp(full,A);assert k==nu and r['bits']==A and r['extra']==e and r['nullity']==q and (q+1)//2<=e<=q
            used=check_matching(r['maximum_matching'],es,n);assert len(r['maximum_matching'])==nu and len(used&{v for v in range(n) if A>>v&1})==q;values.append(e);ch[A.bit_count(),e,q]+=1;sets+=1
        ranks=[]
        for A,e in enumerate(values):ranks.append(A.bit_count() if e==0 else max(ranks[A^(1<<v)] for v in range(n) if A>>v&1))
        assert ranks==[r['rank'] for r in c['profiles']] and all(A.bit_count()-ranks[A]==r['nullity'] for A,r in enumerate(c['profiles']))
    assert seen=={(n,g) for n in range(6) for g in range(1<<(n*(n-1)//2))} and sets==33867 and total==20384 and low==9721 and mismatch==9346 and circuits=={1:667,2:986,3:87,4:4}
    summary=data[-1];assert summary['source_histogram']=={str(k):v for k,v in hist.items()} and summary['control_histogram']=={str(k):v for k,v in ch.items()} and summary['max_source_nullity']==maxq and summary['max_source_extra']==maxe and summary['violations']==0
    for name,c in summary['sharp_controls'].items():
        dp=make_dp(c['n'],set(map(tuple,c['edges'])));f=(1<<c['n'])-1;e=dp(f,0)[0]-dp(f^c['bits'],0)[0];q=dp(f,c['bits'])[1];assert e==c['extra']>0 and q==c['nullity'] and (e==q if name=='upper' else q==2*e)
    say(kind='summary',components=679,source_local_subsets=total,recovered_low_order_entries=low,source_excess_nullity_mismatches=mismatch,weighted_matching_states=weighted_states,source_histogram={str(k):v for k,v in hist.items()},circuit_histogram=dict(circuits),max_source_extra=maxe,max_source_nullity=maxq,control_graphs=len(seen),control_subsets=sets,violations=0,scope='independent weighted/cardinality matching DP verifies costs,nullities and explicit maximum matching witnesses;finite evidence is not the general proof or human/formal validation')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_positive_cost_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
