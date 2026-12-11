#!/usr/bin/env python3
"""Independent edge-intersection matching DP and complete-family audit."""
from pathlib import Path
from functools import cache
from collections import Counter
from itertools import combinations
from hashlib import sha256
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_zero_cost_families.py'
CERT='audits/phase28-rs0003-zero-cost-families/certificates.jsonl';CERT_PIN='991de1bb118e5781983dd944c193e2e7934e3d3d3085d0d653739b9f92794179'
SOURCE='audits/phase28-rs0003-all-private-edges/certificates.jsonl';HOSTS='audits/phase28-rs0003-leaf-coupling/certificates.jsonl'
def say(**r):print(json.dumps(r,sort_keys=True))
def submasks(s):
    t=s
    while True:
        yield t
        if not t:break
        t=(t-1)&s
@cache
def matching(es):
    adj=[sum(1<<j for j,f in enumerate(es) if i!=j and set(e)&set(f)) for i,e in enumerate(es)];dp=[0]*(1<<len(es))
    for s in range(1,len(dp)):
        b=s&-s;i=b.bit_length()-1;r=s^b;value=dp[r];neighbors=adj[i]&r
        while neighbors:
            c=neighbors&-neighbors;neighbors-=c;value=max(value,1+dp[r^c])
        dp[s]=value
    return dp
def components(vs,es):
    todo=set(vs);out=[]
    while todo:
        v=min(todo);seen={v};queue=[v]
        while queue:
            x=queue.pop()
            for e in es:
                if x in e:
                    for y in e:
                        if y not in seen:seen.add(y);queue.append(y)
        out.append(sorted(seen));todo-=seen
    return out
def check(c):
    vs,es=c['vertices'],c['edges'];assert vs==sorted(set(vs)) and es==sorted([sorted(e) for e in es]) and all(len(set(e))==3 and set(e)<=set(vs) for e in es)
    assert components(vs,es)==[vs] and max(Counter(v for e in es for v in e).values(),default=0)<=2 and all(len(set(e)&set(f))<=1 for e,f in combinations(es,2))
    deg=Counter(v for e in es for v in e);eligible=[]
    for i,e in enumerate(es):
        pp=sorted(v for v in e if deg[v]==1)
        if pp:eligible.append(dict(edge_index=i,edge=e,private_points=pp,representative=min(pp)))
    reps=sorted(e['representative'] for e in eligible);edgebit={e['representative']:1<<e['edge_index'] for e in eligible};assert c['eligible']==eligible and c['representatives']==reps
    dp=matching(tuple(map(tuple,es)));full=len(dp)-1;tau=len(es)-dp[-1];assert c['tau']==tau and len(c['profiles'])==1<<len(reps)
    costs=[]
    for s,row in enumerate(c['profiles']):
        A=[v for j,v in enumerate(reps) if s>>j&1];D=sum(edgebit[v] for v in A);e=dp[-1]-dp[full^D];C=row['cover']
        assert row['bits']==s and row['representatives']==A and row['extra']==e and len(C)==len(set(C))==tau+e and set(A)<=set(C)<=set(vs) and all(set(f)&set(C) for f in es);costs.append(e)
    zero=[s for s,e in enumerate(costs) if e==0];zz=set(zero);rank=[max(t.bit_count() for t in submasks(s) if t in zz) for s in range(len(costs))]
    circuits=[s for s,e in enumerate(costs) if e and all(t==s or t in zz for t in submasks(s))];bases=[s for s in zero if not any(s!=t and s&t==s for t in zero)];poly=[sum(s.bit_count()==k for s in zero) for k in range(len(reps)+1)]
    assert c['zero_masks']==zero and c['rank_table']==rank and c['rank']==max(rank) and c['basis_masks']==bases and c['circuit_masks']==circuits and c['zero_counts']==poly and all(s.bit_count()==max(rank) for s in bases)
    count=0;digest=sha256()
    for I in zero:
        assert all(t in zz for t in submasks(I))
        for J in zero:
            if I.bit_count()<J.bit_count():
                options=[b for b in (1<<j for j in range(len(reps))) if J&b and not I&b and I|b in zz];assert options
                digest.update(f'{I},{J},{min(options)}\n'.encode());count+=1
    assert c['exchange_pairs']==count and c['exchange_sha256']==digest.hexdigest() and all(costs[s]==1 for s in circuits)
    return costs,len(dp)
def mul(a,b):
    d=Counter()
    for i,x in enumerate(a):
        for j,y in enumerate(b):d[i+j]+=x*y
    return [d[i] for i in range(len(a)+len(b)-1)]
def emit():
    data=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];source=[json.loads(s) for s in (ROOT/SOURCE).read_bytes().splitlines()];hosts=[json.loads(s) for s in (ROOT/HOSTS).read_bytes().splitlines()][1:-1]
    cs=[c for c in data if c['kind']=='component'];qs=[c for c in data if c['kind']=='case'];olds=[c for c in source if c['kind']=='component'];oq=[c for c in source if c['kind']=='case'];summary=data[-1]
    assert len(cs)==len(olds)==679 and len(qs)==len(oq)==10170
    luts=[];states=0;low_entries=0;mismatch=0;exchange=0;hist=Counter();restricted=[]
    for i,(c,old) in enumerate(zip(cs,olds,strict=True)):
        assert c['id']==old['id']==i and c['vertices']==old['vertices'] and c['edges']==old['edges'];lut,n=check(c);luts.append(lut);states+=n;exchange+=c['exchange_pairs'];hist.update(s.bit_count() for s in c['circuit_masks']);mismatch+=sum(e!=s.bit_count()-c['rank_table'][s] for s,e in enumerate(lut))
        pos={v:j for j,v in enumerate(c['representatives'])}
        for row in old['profiles']:
            s=sum(1<<pos[v] for v in row['representatives']);assert row['extra']==lut[s];low_entries+=1
        emap=dict(old['completion_embedding']);assert c['completion_embedding']==old['completion_embedding']
        rp=[0]*(len(emap)+1);oldreps=sorted(emap)
        for s in range(1<<len(oldreps)):
            A=[emap[v] for j,v in enumerate(oldreps) if s>>j&1];bits=sum(1<<pos[v] for v in A)
            if lut[bits]==0:rp[len(A)]+=1
        restricted.append(rp)
    keys={(tuple(c['vertices']),tuple(map(tuple,c['edges']))):i for i,c in enumerate(cs)};total=[0]*34;oldtotal=[0]*22;rankhist=Counter();chist=Counter();bases=0;higherkeys=set();lowtot=Counter();case_map={}
    for q,old in zip(qs,oq,strict=True):
        assert (q['index'],q['source_choice'],q['injection'],q['T'],q['realized'])==(old['index'],old['source_choice'],old['injection'],old['T'],old['realized']);h=hosts[q['index']];T=set(q['T']);original=h['original_edges'];degree=Counter(v for e in original for v in e)
        assert len(T)==9 and all(degree[v]==3 for v in T) and all(len(T&set(e))<=1 for e in original) and q['realized']==(h['source_chart'] is not None)
        es=sorted(tuple(sorted(e)) for e in original if not T&set(e));ids=[keys[tuple(vs),tuple(e for e in es if set(e)<=set(vs))] for vs in components(set(range(100))-T,es)];assert ids==q['components']==old['components']
        poly=[1];op=[1];rank=0;nb=1;ch=Counter();higher=[];low=Counter({(0,0):1})
        for cid in ids:
            c=cs[cid];poly=mul(poly,c['zero_counts']);op=mul(op,restricted[cid]);rank+=c['rank'];nb*=len(c['basis_masks']);ch.update(s.bit_count() for s in c['circuit_masks']);higher.extend([cid,s] for s in c['circuit_masks'] if s.bit_count()>3)
            local=Counter((s.bit_count(),e) for s,e in enumerate(luts[cid]) if s.bit_count()<=3);prod=Counter()
            for (a,b),x in low.items():
                for (d,e),y in local.items():
                    if a+d<=3:prod[a+d,b+e]+=x*y
            low=prod
        assert q['zero_counts']==poly and q['zero_pool_count']==sum(poly) and q['rank']==rank and q['basis_count']==nb==poly[rank] and q['completion_zero_counts']==op
        assert q['circuit_histogram']=={str(k):v for k,v in ch.items()} and q['higher_circuits']==higher and sum(cs[i]['tau'] for i in ids)==q['old_tau']==old['old_tau'] and old['counts']=={str(k):v for k,v in low.items()} and ch[3]==len(old['bad_triples'])
        assert q['inherited_delta']==old['inherited_delta'] and q['inherited_new_roots']==old['inherited_new_roots'] and q['inherited_full_ledger']==old['inherited_full_ledger']==5642
        for k,n in enumerate(poly):total[k]+=n
        for k,n in enumerate(op):oldtotal[k]+=n
        rankhist[rank]+=1;chist.update(ch);bases+=nb;lowtot.update(low);higherkeys.update((s.bit_count(),q['realized']) for _,s in higher);case_map[q['index'],q['source_choice']]=q
    witnesses=[w for w in data if w['kind']=='higher_circuit_witness'];assert {(len(w['representatives']),w['realized']) for w in witnesses}==higherkeys
    for w in witnesses:
        q=case_map[w['index'],w['source_choice']];h=hosts[w['index']];T=set(q['T']);es=sorted(tuple(sorted(e)) for e in h['original_edges'] if not T&set(e));vs=set(range(100))-T;c=cs[w['component']];A=w['representatives']
        assert w['T']==q['T'] and w['injection']==q['injection'] and w['source_chart']==h['source_chart'] and w['original_edges']==h['original_edges'] and list(map(list,es))==w['residual_edges'] and w['bits'] in c['circuit_masks'] and A==c['profiles'][w['bits']]['representatives'] and len(w['forced'])==1<<len(A)
        seen=set()
        for row in w['forced']:
            F=set(row['representatives']);assert F<=set(A);seen.add(tuple(sorted(F)));minimum=0
            for cid in q['components']:
                cc=cs[cid];s=sum(1<<j for j,v in enumerate(cc['representatives']) if v in F);minimum+=cc['tau']+luts[cid][s]
            C=row['cover'];assert row['tau']==minimum==q['old_tau']+int(F==set(A)) and len(C)==len(set(C))==minimum and F<=set(C)<=vs and all(set(e)&set(C) for e in es)
        assert len(seen)==1<<len(A)
        say(kind='higher_circuit_checked',index=w['index'],source_choice=w['source_choice'],representatives=A,baseline=q['old_tau'],full_tau=q['old_tau']+1,realized=w['realized'],geometry='inherited source chart;incidence and every forced minimum freshly verified')
    control=next(c for c in data if c['kind']=='control');cost,_=check(control);assert cost==[0,1,1,1] and control['rank_table']==[0,0,0,0]
    g=next(r for r in source if r['kind']=='arithmetic_witness');assert g['index']==1 and g['source_chart']==242 and g['injection']==[0,1,3] and g['coordinate_sha256_lf']=='30e8568b7ad18bf623977f0c0bb63531ddbbae3bd088a3dd5c1414445b7736fb' and all(w['original_edges']==g['edges'][:-1] for w in witnesses)
    assert sum(total)==22672834560 and sum(oldtotal)==1612185600 and low_entries==9721 and sum(map(len,luts))==20384 and exchange==3398 and hist=={1:667,2:986,3:87,4:4} and chist=={1:108540,2:14436,3:8472,4:384} and bases==49200 and mismatch==9346
    assert summary['zero_subset_counts']==total and summary['total_zero_pools']==sum(total) and summary['completion_zero_counts']==oldtotal and summary['completion_zero_pools']==sum(oldtotal) and summary['source_rank_histogram']=={str(k):v for k,v in rankhist.items()} and summary['local_circuit_histogram']=={str(k):v for k,v in hist.items()} and summary['source_circuit_histogram']=={str(k):v for k,v in chist.items()} and summary['total_bases']==bases and summary['exchange_pairs']==exchange and summary['local_excess_nullity_mismatches']==mismatch and summary['low_order_counts']=={str(k):v for k,v in lowtot.items()} and summary['full_local_forced_entries']==20384
    say(kind='summary',selections=10170,components=679,local_forced_subsets=20384,recovered_low_order_entries=low_entries,matching_states=states,exchange_pairs=exchange,local_circuit_histogram=dict(hist),source_circuit_histogram=dict(chist),total_zero_pools=sum(total),completion_zero_pools=sum(oldtotal),total_bases=bases,source_rank_histogram=dict(rankhist),local_excess_nullity_mismatches=mismatch,arithmetic_chart_pin_preserved=g['coordinate_sha256_lf'],scope='separate exact matching computation;geometry inherited from pinned PR53 and replayed separately;not human/formal validation or universal recovery')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_zero_cost_families_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
