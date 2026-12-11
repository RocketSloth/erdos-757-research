#!/usr/bin/env python3
"""Independent matching-deletion tables and full labelled combination enumeration."""
from pathlib import Path
from itertools import combinations,permutations
from collections import Counter
from math import comb
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_private_leaf_triples.py'
CERT='audits/phase28-rs0003-private-leaf-triples/certificates.jsonl';CERT_PIN='72100dcdde9a256d3852c79c25f61527e268a4076d1908b927129826a3d0a145'
SOURCE='audits/phase28-rs0003-joint-boundary/certificates.jsonl';HOSTS='audits/phase28-rs0003-leaf-coupling/certificates.jsonl';LEAVES=tuple(range(53,94,2))
def say(**r):print(json.dumps(r,sort_keys=True))
def parts(vertices,edges):
    adj={v:set() for v in vertices}
    for e in edges:
        for v in e:adj[v].update(set(e)-{v})
    rem=set(vertices);out=[]
    while rem:
        seen={min(rem)};todo=list(seen)
        while todo:
            v=todo.pop();new=adj[v]-seen;seen|=new;todo.extend(new)
        rem-=seen;out.append(sorted(seen))
    return out
def matching_table(es):
    adj=[sum(1<<j for j,f in enumerate(es) if i!=j and set(e)&set(f)) for i,e in enumerate(es)];dp=[0]*(1<<len(es))
    for s in range(1,len(dp)):
        b=s&-s;i=b.bit_length()-1;r=s^b;value=dp[r];neighbors=adj[i]&r
        while neighbors:
            c=neighbors&-neighbors;neighbors-=c;value=max(value,1+dp[r^c])
        dp[s]=value
    return dp
def verify_component(c):
    vs,es,ls=c['vertices'],c['edges'],c['leaves'];assert vs==sorted(set(vs)) and es==sorted([sorted(e) for e in es]) and len(set(map(tuple,es)))==len(es) and all(len(e)==3 and set(e)<=set(vs) for e in es)
    assert parts(vs,es)==[vs] and ls==sorted(set(vs)&set(LEAVES)) and max(Counter(v for e in es for v in e).values(),default=0)<=2 and all(len(set(e)&set(f))<=1 for e,f in combinations(es,2))
    dp=matching_table(es);full=(1<<len(es))-1;tau=len(es)-dp[full];assert c['tau']==tau
    edge_bits={}
    for v in ls:
        hits=[i for i,e in enumerate(es) if v in e];assert len(hits)==1 and v+1 in es[hits[0]];edge_bits[v]=1<<hits[0]
    assert len(set(edge_bits.values()))==len(ls)
    lookup={};poly=Counter();compatible=[0]*4;bad=[]
    expected=[A for k in range(min(3,len(ls))+1) for A in combinations(ls,k)];assert [tuple(r['leaves']) for r in c['profiles']]==expected
    for r,A in zip(c['profiles'],expected,strict=True):
        removed=sum(edge_bits[v] for v in A);extra=dp[full]-dp[full^removed];C=r['cover'];assert extra==r['extra'] and len(C)==len(set(C))==tau+extra and set(A)<=set(C)<=set(vs) and all(set(e)&set(C) for e in es)
        lookup[A]=extra;poly[len(A),extra]+=1;ok=all(lookup[(v,)]==0 for v in A) and all(lookup[B]==0 for B in combinations(A,2))
        if ok:compatible[len(A)]+=1
        if len(A)==3 and ok and extra:bad.append(A)
    free=[v for v in ls if lookup[(v,)]==0];obstructions=[A for A in combinations(free,2) if lookup[A]>0]
    assert c['polynomial']=={str(k):v for k,v in poly.items()} and c['compatible_counts']==compatible and c['bad_triples']==list(map(list,bad)) and c['free_leaves']==free and c['free_pair_obstructions']==list(map(list,obstructions))
    return lookup,len(dp)
def enumeration(signature):
    luts=[dict(rows) for ls,rows in signature];owner={v:i for i,(ls,rows) in enumerate(signature) for v in ls};assert set(owner)==set(LEAVES)
    def excess(A):
        grouped={}
        for v in A:grouped.setdefault(owner[v],[]).append(v)
        return sum(luts[c][tuple(sorted(vs))] for c,vs in grouped.items())
    counts=Counter();pair={A:excess(A) for A in combinations(LEAVES,2)};singles={v:excess((v,)) for v in LEAVES};categories=Counter();bad=[]
    for k in range(4):
        for A in combinations(LEAVES,k):
            e=excess(A);counts[k,e]+=1
            if k!=3:continue
            if any(singles[v]>0 for v in A):tag='not_all_singles_free'
            elif any(pair[B]>0 for B in combinations(A,2)):tag='single_free_pair_obstruction'
            elif e:tag='pairwise_free_joint_costly';bad.append(A)
            else:tag='pairwise_free_joint_free'
            categories[tag]+=1
    for tag in ('not_all_singles_free','single_free_pair_obstruction','pairwise_free_joint_free','pairwise_free_joint_costly'):categories[tag]+=0
    return counts,categories,bad,[excess(A) for A in ((),(53,),(55,),(53,55))]
def emit():
    data=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];setup=data[0];summary=data[-1];cs=[r for r in data if r['kind']=='component'];cases=[r for r in data if r['kind']=='case'];control=next(r for r in data if r['kind']=='control')
    assert setup['leaves']==list(LEAVES) and setup['source_triple_occurrences']==13526100 and len(cs)==setup['component_count']==679 and len(cases)==10170 and not any(r['kind']=='source_witness' for r in data)
    lookup=[];states=0;leaf_hist=Counter();free_pairs=[]
    for i,c in enumerate(cs):
        assert c['id']==i;lut,n=verify_component(c);lookup.append(lut);states+=n;free=c['free_leaves'];assert len(free)<=2 and (len(free)<2 or lut[tuple(free)]==1) and not c['bad_triples'];leaf_hist[len(c['leaves']),len(free)]+=1
        if len(free)==2:free_pairs.append([i,free])
    # Every source residual is rebuilt literally; profile reuse requires exact response equality.
    sources=[json.loads(s) for s in (ROOT/SOURCE).read_bytes().splitlines()];sources=[r for r in sources if r['kind']=='case'];hosts=[json.loads(s) for s in (ROOT/HOSTS).read_bytes().splitlines()][1:-1];expected={(r['index'],r['source_choice']):r for r in sources}
    assert len(expected)==10170 and {(c['index'],c['source_choice']) for c in cases}==set(expected) and len(hosts)==336 and {tuple(h['injection']) for h in hosts}==set(permutations(range(8),3))
    keys={(tuple(c['vertices']),tuple(map(tuple,c['edges']))):i for i,c in enumerate(cs)};assert len(keys)==679
    total=Counter();category=Counter();roots=Counter();baseline=Counter();oldhist=Counter();real=Counter();free_counts=[0]*22;maxhist=Counter();cache={};used=set()
    completion_roots=[v for v in range(29,53) if v not in {29,32,35}];completions=[tuple(sorted((root,v,v+1))) for root,v in zip(completion_roots,LEAVES,strict=True)]
    for c in cases:
        q=expected[c['index'],c['source_choice']];h=hosts[c['index']];T=set(c['T']);es=h['original_edges'];assert c['T']==q['T'] and c['injection']==q['injection']==h['injection'] and c['realized']==q['realized']==(h['source_chart'] is not None)
        degree=Counter(v for e in es for v in e);assert len(T)==9 and all(degree[v]==3 for v in T) and all(len(T&set(e))<=1 for e in es)
        residual=sorted(tuple(sorted(e)) for e in es if not set(e)&T);assert len(residual)==33 and set(completions)<=set(residual) and all(sum(v in e for e in residual)==1 for v in LEAVES)
        ids=[]
        for vs in parts(set(range(100))-T,residual):
            ee=tuple(e for e in residual if set(e)<=set(vs));ids.append(keys[tuple(vs),ee])
        assert ids==c['components'] and sum(cs[i]['tau'] for i in ids)==c['old_tau']==q['old_tau'];used.update(ids)
        signature=tuple(sorted((tuple(cs[i]['leaves']),tuple(sorted(lookup[i].items()))) for i in ids if cs[i]['leaves']))
        if signature not in cache:cache[signature]=enumeration(signature)
        hist,categories,bad,old=cache[signature];assert c['counts']=={str(k):v for k,v in hist.items()} and c['triple_categories']==dict(categories) and c['bad_triples']==list(map(list,bad)) and old==q['excess']
        groups=[cs[i]['free_leaves'] for i in ids if cs[i]['free_leaves']];assert c['free_groups']==groups and c['maximum_free_pool']==len(groups);n1=sum(len(g)==1 for g in groups);n2=sum(len(g)==2 for g in groups)
        full=[sum(comb(n2,j)*2**j*comb(n1,k-j) for j in range(max(0,k-n1),min(n2,k)+1)) for k in range(22)]
        assert full==c['free_subset_counts'] and sum(full)==2**n1*3**n2 and full[:4]==[hist[k,0] for k in range(4)]
        assert c['inherited_delta']==q['delta'] and c['inherited_new_roots']==q['new_roots'] and c['inherited_full_ledger']==q['inherited_full_ledger']==5642
        total.update(hist);category.update(categories);oldhist[tuple(old)]+=1;roots[tuple(q['new_roots'])]+=1;baseline[q['delta']]+=1;real[c['realized']]+=1;maxhist[len(groups)]+=1
        for k,n in enumerate(full):free_counts[k]+=n
    assert used==set(range(679)) and real=={True:9570,False:600} and category['pairwise_free_joint_costly']==0 and baseline=={0:9690,1:480}
    clut,cstates=verify_component(control);assert control['name']=='dual-claw' and control['edges']==[[0,1,2],[0,53,54],[1,55,56],[2,57,58]] and control['tau']==3 and clut[(53,55,57)]==1 and all(clut[A]==0 for k in (1,2) for A in combinations((53,55,57),k))
    assert category=={'not_all_singles_free':7318290,'single_free_pair_obstruction':9792,'pairwise_free_joint_free':6198018,'pairwise_free_joint_costly':0}
    for field,counter in (('counts',total),('old53_55_states',oldhist),('inherited_new_root_profiles',roots),('inherited_baseline_states',baseline),('maximum_free_pool_histogram',maxhist)):assert summary[field]=={str(k):v for k,v in counter.items()},field
    assert summary['triple_categories']==dict(category) and summary['zero_cost_subset_counts']==free_counts and summary['total_zero_cost_pools']==sum(free_counts)
    assert summary['local_profile_entries']==sum(len(c['profiles']) for c in cs)==834 and summary['maximum_component_leaves']==4 and summary['pairwise_free_joint_costly']==0
    for key,value in {'hosts':336,'selections':10170,'component_count':679,'inherited_full_ledger':5642,'t':9}.items():assert summary[key]==value,key
    say(kind='summary',selections=10170,component_catalogs=679,local_forced_constraints=834,matching_subset_states=states,auxiliary_matching_states=cstates,response_signatures=len(cache),enumerated_labelled_combinations=len(cache)*(1+21+210+1330),source_triples=13526100,triple_categories=dict(category),maximum_individually_free_leaves_per_component=2,free_pair_catalogs=free_pairs,component_leaf_free_histogram={str(k):v for k,v in leaf_hist.items()},total_zero_cost_pools=sum(free_counts),zero_cost_subset_counts=free_counts,maximum_free_pool_histogram={str(k):v for k,v in maxhist.items()},inherited_full_ledger=5642,t=9,scope='general matching deletion/conditional partition rule plus complete finite census;not universal recovery or new arithmetic')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_private_leaf_triples_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
