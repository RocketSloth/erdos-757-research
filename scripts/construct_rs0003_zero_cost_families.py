#!/usr/bin/env python3
"""Complete private-edge forcing tables,zero-cost families and source products."""
from pathlib import Path
from hashlib import sha256
from functools import cache
from itertools import combinations
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_zero_cost_families.py'
INPUT='audits/phase28-rs0003-all-private-edges/next-zero-cost-families-inputs.json';INPUT_PIN='ce47ed41787106b6ef99e991842701eb2b0a4621377d643ff1f0ed0351564929'
SOURCE='audits/phase28-rs0003-all-private-edges/certificates.jsonl';HOSTS='audits/phase28-rs0003-leaf-coupling/certificates.jsonl'
def say(**r):print(json.dumps(r,sort_keys=True))
def mask(vs):return sum(1<<v for v in set(vs))
def pins():
    lf=lambda b:b.replace(b'\r\n',b'\n');data=json.loads((ROOT/INPUT).read_bytes());assert sha256(lf((ROOT/INPUT).read_bytes())).hexdigest()==INPUT_PIN and len(data['sha256_lf'])==6
    for p,h in data['sha256_lf'].items():assert sha256(lf((ROOT/p).read_bytes())).hexdigest()==h,p
@cache
def cover(edges):
    if not edges:return 0
    return min(((1<<v)|cover(tuple(e for e in edges if not e>>v&1)) for v in range(120) if edges[0]>>v&1),key=lambda c:(c.bit_count(),c))
def parts(vertices,edges):
    todo=set(vertices);out=[]
    while todo:
        vs={min(todo)};old=set()
        while vs!=old:old=vs.copy();vs|=set().union(*(set(e) for e in edges if vs&set(e)))
        todo-=vs;out.append(sorted(vs))
    return out
def local(vs,es):
    degree=Counter(v for e in es for v in e);eligible=[]
    for i,e in enumerate(es):
        pp=sorted(v for v in e if degree[v]==1)
        if pp:eligible.append(dict(edge_index=i,edge=e,private_points=pp,representative=min(pp)))
    reps=sorted(e['representative'] for e in eligible);mm=tuple(sorted(map(mask,es)));tau=cover(mm).bit_count();profiles=[];cost=[];rank=[];zero=[];poly=[0]*(len(reps)+1)
    for s in range(1<<len(reps)):
        A=[v for j,v in enumerate(reps) if s>>j&1];F=mask(A);C=F|cover(tuple(e for e in mm if not e&F));e=C.bit_count()-tau;assert 0<=e<=len(A)
        cost.append(e);profiles.append(dict(bits=s,representatives=A,extra=e,cover=[v for v in vs if C>>v&1]))
        if e==0:zero.append(s);poly[s.bit_count()]+=1;rank.append(s.bit_count())
        else:rank.append(max(rank[s^(1<<j)] for j in range(len(reps)) if s>>j&1))
    zeros=set(zero);circuits=[];bases=[]
    for s in range(len(cost)):
        if cost[s] and all(s^(1<<j) in zeros for j in range(len(reps)) if s>>j&1):assert cost[s]==1;circuits.append(s)
        if s in zeros and all(s|(1<<j) not in zeros for j in range(len(reps)) if not s>>j&1):bases.append(s)
    r=max(rank);assert all(s.bit_count()==r for s in bases)
    exchange=0;digest=sha256()
    for I in zero:
        assert all(I^(1<<j) in zeros for j in range(len(reps)) if I>>j&1)
        for J in zero:
            if I.bit_count()>=J.bit_count():continue
            choices=[1<<j for j in range(len(reps)) if J>>j&1 and not I>>j&1 and I|(1<<j) in zeros];assert choices
            b=min(choices);digest.update(f'{I},{J},{b}\n'.encode());exchange+=1
    return dict(vertices=vs,edges=es,eligible=eligible,representatives=reps,tau=tau,profiles=profiles,zero_masks=zero,rank_table=rank,rank=r,basis_masks=bases,circuit_masks=circuits,zero_counts=poly,exchange_pairs=exchange,exchange_sha256=digest.hexdigest())
def convolution(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return out
def truncated(a,b):
    out=Counter()
    for (i,e),x in a.items():
        for (j,f),y in b.items():
            if i+j<=3:out[i+j,e+f]+=x*y
    return out
def emit():
    pins();src=[json.loads(s) for s in (ROOT/SOURCE).read_bytes().splitlines()];prior=[r for r in src if r['kind']=='component'];source=[r for r in src if r['kind']=='case'];hosts=[json.loads(s) for s in (ROOT/HOSTS).read_bytes().splitlines()][1:-1]
    catalog=[];low=[];restricted=[];restricted_low=[];circuit_hist=Counter();profile_total=0;exchange_total=0
    for old in prior:
        c=local(old['vertices'],old['edges']);c.update(kind='component',id=old['id']);assert c['eligible']==old['eligible'] and c['representatives']==old['representatives'];pos={v:j for j,v in enumerate(c['representatives'])};lp=Counter()
        for r0 in old['profiles']:
            bits=sum(1<<pos[v] for v in r0['representatives']);assert c['profiles'][bits]['extra']==r0['extra']
        for row in c['profiles']:
            if row['bits'].bit_count()<=3:lp[row['bits'].bit_count(),row['extra']]+=1
        c['completion_embedding']=old['completion_embedding'];oldreps=[v for v,_ in c['completion_embedding']];mapping=dict(c['completion_embedding']);rp=[0]*(len(oldreps)+1);rl=Counter()
        for s in range(1<<len(oldreps)):
            A=[mapping[v] for j,v in enumerate(oldreps) if s>>j&1];bits=sum(1<<pos[v] for v in A);e=c['profiles'][bits]['extra']
            if e==0:rp[len(A)]+=1
            if len(A)<=3:rl[len(A),e]+=1
        catalog.append(c);low.append(lp);restricted.append(rp);restricted_low.append(rl);profile_total+=len(c['profiles']);exchange_total+=c['exchange_pairs'];circuit_hist.update(s.bit_count() for s in c['circuit_masks'])
    keys={(tuple(c['vertices']),tuple(map(tuple,c['edges']))):c['id'] for c in catalog};cases=[];total_zero=[0]*34;old_zero=[0]*22;rank_hist=Counter();source_circuits=Counter();bases_total=0;low_total=Counter();higher_witness={};nullity_mismatch=0
    for q in source:
        h=hosts[q['index']];T=set(q['T']);es=sorted(tuple(sorted(e)) for e in h['original_edges'] if not T&set(e));ids=[keys[tuple(vs),tuple(e for e in es if set(e)<=set(vs))] for vs in parts(set(range(100))-T,es)];assert ids==q['components']
        poly=[1];op=[1];lp=Counter({(0,0):1});ol=Counter({(0,0):1});ch=Counter();basis_count=1;r=0;higher=[]
        for cid in ids:
            c=catalog[cid];poly=convolution(poly,c['zero_counts']);op=convolution(op,restricted[cid]);lp=truncated(lp,low[cid]);ol=truncated(ol,restricted_low[cid]);basis_count*=len(c['basis_masks']);r+=c['rank'];ch.update(s.bit_count() for s in c['circuit_masks'])
            higher.extend([cid,s] for s in c['circuit_masks'] if s.bit_count()>3)
        assert q['counts']=={str(k):v for k,v in lp.items()} and q['completion_counts']=={str(k):v for k,v in ol.items()} and ch[3]==len(q['bad_triples']) and sum(catalog[i]['tau'] for i in ids)==q['old_tau']
        assert r==max(k for k,n in enumerate(poly) if n) and basis_count==poly[r]
        cases.append(dict(kind='case',index=q['index'],source_choice=q['source_choice'],injection=q['injection'],realized=q['realized'],T=q['T'],components=ids,old_tau=q['old_tau'],zero_counts=poly,zero_pool_count=sum(poly),rank=r,basis_count=basis_count,circuit_histogram={str(k):v for k,v in ch.items()},higher_circuits=higher,completion_zero_counts=op,inherited_delta=q['inherited_delta'],inherited_new_roots=q['inherited_new_roots'],inherited_full_ledger=5642))
        for k,n in enumerate(poly):total_zero[k]+=n
        for k,n in enumerate(op):old_zero[k]+=n
        rank_hist[r]+=1;source_circuits.update(ch);bases_total+=basis_count;low_total.update(lp)
        for cid,s in higher:
            key=(s.bit_count(),q['realized'])
            if key in higher_witness:continue
            c=catalog[cid];A=c['profiles'][s]['representatives'];forced=[]
            for bits in range(1<<len(A)):
                F={v for j,v in enumerate(A) if bits>>j&1};C=[]
                for i in ids:
                    component=catalog[i];take=sum(1<<j for j,v in enumerate(component['representatives']) if v in F);C.extend(component['profiles'][take]['cover'])
                forced.append(dict(representatives=sorted(F),tau=len(C),cover=sorted(C)))
            higher_witness[key]=dict(kind='higher_circuit_witness',index=q['index'],source_choice=q['source_choice'],injection=q['injection'],T=q['T'],realized=q['realized'],component=cid,bits=s,representatives=A,original_edges=h['original_edges'],residual_edges=es,forced=forced,source_chart=h['source_chart'],scope='actual source incidence witness;geometry inherited,no fresh geometry run')
    control=local([0,1,2,3,4],[[0,1,2],[0,3,4]]);control.update(kind='control',name='excess-is-not-nullity');assert [r['extra'] for r in control['profiles']]==[0,1,1,1] and control['rank_table']==[0,0,0,0]
    for c in catalog:
        nullity_mismatch+=sum(row['extra']!=s.bit_count()-c['rank_table'][s] for s,row in enumerate(c['profiles']))
    assert len(catalog)==679 and len(cases)==10170 and sum(old_zero)==1612185600 and source_circuits[3]==8472
    say(kind='setup',hosts=336,selections=10170,component_count=679,maximum_component_representatives=9,domain='all subsets of one private representative per eligible edge;full exact source maps')
    for c in catalog+cases+[control]+list(higher_witness.values()):say(**c)
    say(kind='summary',component_count=679,selections=10170,full_local_forced_entries=profile_total,exchange_pairs=exchange_total,local_circuit_histogram={str(k):v for k,v in circuit_hist.items()},source_circuit_histogram={str(k):v for k,v in source_circuits.items()},zero_subset_counts=total_zero,total_zero_pools=sum(total_zero),source_rank_histogram={str(k):v for k,v in rank_hist.items()},total_bases=bases_total,completion_zero_counts=old_zero,completion_zero_pools=sum(old_zero),low_order_counts={str(k):v for k,v in low_total.items()},higher_circuit_witnesses=len(higher_witness),local_excess_nullity_mismatches=nullity_mismatch,inherited_full_ledger=5642,t=9,scope='standard matching-matroid dual/restriction proof plus complete finite zero-cost families;positive cover cost is not matroid nullity;no universal recovery/density')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_zero_cost_families_io.py'))['run'](SELF,emit,{},'certificates')
