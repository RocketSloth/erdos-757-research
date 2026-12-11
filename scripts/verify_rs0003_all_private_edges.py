#!/usr/bin/env python3
"""Independent matching tables,variable-domain enumeration and arithmetic witness."""
from pathlib import Path
from functools import cache
from fractions import Fraction as F
from itertools import combinations,permutations
from collections import Counter
from hashlib import sha256
from math import comb
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_all_private_edges.py'
CERT='audits/phase28-rs0003-all-private-edges/certificates.jsonl';CERT_PIN='da58f151cdeb1535dbbf512c69b2f5219c9dad0d4873554a1a0ba9941e6b0d33'
SOURCE='audits/phase28-rs0003-private-leaf-triples/certificates.jsonl';HOSTS='audits/phase28-rs0003-leaf-coupling/certificates.jsonl';OLD=tuple(range(53,94,2))
GEOMETRY='audits/phase28-rs0003-core8-exits/certificates.jsonl';GEOMETRY_PIN='020a42ae19aa31c9388399accf1711ee94161600b10c0ce6ca3a697558468e92'
def say(**r):print(json.dumps(r,sort_keys=True))
def components(vertices,edges):
    adj={v:set() for v in vertices}
    for e in edges:
        for v in e:adj[v].update(set(e)-{v})
    todo=set(vertices);out=[]
    while todo:
        vs={min(todo)};front=list(vs)
        while front:
            v=front.pop();new=adj[v]-vs;vs|=new;front.extend(new)
        todo-=vs;out.append(sorted(vs))
    return out
@cache
def matching_table(edges):
    adj=[sum(1<<j for j,f in enumerate(edges) if i!=j and set(e)&set(f)) for i,e in enumerate(edges)];dp=[0]*(1<<len(edges))
    for s in range(1,len(dp)):
        b=s&-s;i=b.bit_length()-1;r=s^b;best=dp[r];neighbors=adj[i]&r
        while neighbors:
            c=neighbors&-neighbors;neighbors-=c;best=max(best,1+dp[r^c])
        dp[s]=best
    return dp
def verify_component(c):
    vs,es=c['vertices'],c['edges'];assert vs==sorted(set(vs)) and es==sorted([sorted(e) for e in es]) and all(len(e)==3 and set(e)<=set(vs) for e in es) and components(vs,es)==[vs]
    degree=Counter(v for e in es for v in e);assert max(degree.values(),default=0)<=2 and all(len(set(e)&set(f))<=1 for e,f in combinations(es,2));eligible=[]
    for i,e in enumerate(es):
        private=sorted(v for v in e if degree[v]==1)
        if private:eligible.append(dict(edge_index=i,edge=e,private_points=private,representative=min(private)))
    reps=sorted(q['representative'] for q in eligible);assert c['eligible']==eligible and c['representatives']==reps
    edge_bit={q['representative']:1<<q['edge_index'] for q in eligible};dp=matching_table(tuple(map(tuple,es)));full=len(dp)-1;tau=len(es)-dp[-1];assert tau==c['tau'];lut={};poly=Counter();compatible=[0]*4;bad=[]
    expected=[A for k in range(min(3,len(reps))+1) for A in combinations(reps,k)];assert [tuple(r['representatives']) for r in c['profiles']]==expected
    for A,r in zip(expected,c['profiles'],strict=True):
        deleted=sum(edge_bit[v] for v in A);extra=dp[-1]-dp[full^deleted];C=r['cover'];assert extra==r['extra'] and len(C)==len(set(C))==tau+extra and set(A)<=set(C)<=set(vs) and all(set(e)&set(C) for e in es)
        lut[A]=extra;poly[len(A),extra]+=1;ok=all(lut[(v,)]==0 for v in A) and all(lut[B]==0 for B in combinations(A,2))
        if ok:compatible[len(A)]+=1
        if len(A)==3 and ok and extra:bad.append(A)
    free=[v for v in reps if lut[(v,)]==0];pairs=[dict(representatives=list(A),extra=lut[A]) for A in combinations(free,2)]
    assert c['polynomial']=={str(k):v for k,v in poly.items()} and c['compatible_counts']==compatible and c['bad_triples']==list(map(list,bad)) and c['free_representatives']==free and c['free_pair_costs']==pairs
    return lut,len(dp)
def enumerate_responses(signature):
    luts=[dict(rows) for reps,rows in signature];owner={v:i for i,(reps,rows) in enumerate(signature) for v in reps};reps=sorted(owner)
    def excess(A):
        groups={}
        for v in A:groups.setdefault(owner[v],[]).append(v)
        return sum(luts[i][tuple(sorted(vs))] for i,vs in groups.items())
    hist=Counter();category=Counter();bad=[];single={v:excess((v,)) for v in reps};pairs={A:excess(A) for A in combinations(reps,2)}
    for k in range(4):
        for A in combinations(reps,k):
            e=excess(A);hist[k,e]+=1
            if k!=3:continue
            if any(single[v] for v in A):tag='not_all_singles_free'
            elif any(pairs[B] for B in combinations(A,2)):tag='single_free_pair_obstruction'
            elif e:tag='pairwise_free_joint_costly';bad.append(A)
            else:tag='pairwise_free_joint_free'
            category[tag]+=1
    for k in ('not_all_singles_free','single_free_pair_obstruction','pairwise_free_joint_free','pairwise_free_joint_costly'):category[k]+=0
    return hist,category,sorted(bad),excess
def whole_minimum(vertices,edges,forced=()):
    chosen=set(forced);assert all(sum(v in e for e in edges)==1 for v in chosen);remaining=[e for e in edges if not set(e)&chosen];assert max(Counter(v for e in remaining for v in e).values(),default=0)<=2
    minimum=len(chosen)
    for vs in components(vertices,remaining):
        es=tuple(sorted(tuple(sorted(e)) for e in remaining if set(e)<=set(vs)));minimum+=len(es)-matching_table(es)[-1]
    return minimum
def maximum_d3(edges):
    degree=Counter(v for e in edges for v in e);d3=sorted(v for v,n in degree.items() if n==3);conflict=[sorted(set(e)&set(d3)) for e in edges];best=states=0
    for vs in components(d3,conflict):
        adj=[sum(1<<j for j,w in enumerate(vs) if v!=w and any(v in e and w in e for e in edges)) for v in vs];valid=[False]*(1<<len(vs));valid[0]=True;alpha=0;states+=len(valid)
        for s in range(1,len(valid)):
            b=s&-s;i=b.bit_length()-1;r=s^b;valid[s]=valid[r] and not adj[i]&r
            if valid[s]:alpha=max(alpha,s.bit_count())
        best+=alpha
    return d3,best,states
def verify_geometry(g,w,h):
    raw=(ROOT/GEOMETRY).read_bytes();assert sha256(raw.replace(b'\r\n',b'\n')).hexdigest()==GEOMETRY_PIN;src=[json.loads(s) for s in raw.splitlines()];r=src[g['index']+1]
    assert g['geometry_input']==GEOMETRY and g['geometry_input_sha256_lf']==GEOMETRY_PIN and r['index']==g['index']==w['index']==1 and r['injection']==g['injection']==w['injection']==[0,1,3] and r['chosen_chart']==g['source_chart']==242
    chart=next(c for c in r['arithmetic_cells'] if c['orientation']==242);xx=[F(v)*chart['scale'] for v in src[0]['old_values']+chart['new_values']];assert len(xx)==100 and all(v.denominator==1 for v in xx);x=list(map(int,xx));new=F(x[53]+x[55],2);assert new.denominator==1;x.append(int(new))
    assert list(map(str,x))==g['coordinates'] and min(x)>0 and len(set(x))==101 and sha256((json.dumps(g['coordinates'],separators=(',',':'))+'\n').encode()).hexdigest()==g['coordinate_sha256_lf']
    es=src[0]['base_edges']+r['core_edges']+[[53,55,100]];assert g['edges']==es and es[:-1]==h['original_edges'] and g['n']==101 and g['m']==61
    sums=sorted(x[a]+x[b] for a,b in combinations(range(101),2));assert len(sums)==5050 and all(a!=b for a,b in zip(sums,sums[1:]));order=sorted(range(101),key=lambda i:x[i]);actual=set()
    for k,v in enumerate(order):
        a,b=0,100
        while a<b:
            if a==k:a+=1;continue
            if b==k:b-=1;continue
            value=x[order[a]]+x[order[b]]
            if value==2*x[v]:actual.add(frozenset((order[a],v,order[b])));a+=1;b-=1
            elif value<2*x[v]:a+=1
            else:b-=1
    assert actual==set(map(frozenset,es)) and len(actual)==g['AP_edges']==61
    histogram=Counter()
    for a,b,c,d in combinations(sorted(x),4):
        p,q,z=b-a,c-b,d-c;distances=sorted((p,q,z,p+q,q+z,p+q+z));n=1+sum(v!=u for u,v in zip(distances,distances[1:]));assert n>=5;histogram[n]+=1
    assert g['four_difference_histogram']=={str(k):v for k,v in histogram.items()} and g['all_fours']==sum(histogram.values())==comb(101,4)==4082925
    assert components(range(101),es)==[list(range(101))] and max(Counter(v for e in es for v in e).values())==3 and all(len(set(e)&set(f))<=1 for e,f in combinations(es,2))
    d3,alpha,states=maximum_d3(es);T=set(g['T']);assert d3==g['degree3'] and alpha==g['maximum_degree3']==len(T)==9 and T<=set(d3) and all(len(T&set(e))<=1 for e in es)
    lowvs=sorted(set(range(101))-set(range(21,29)));lowes=[e for e in es if not set(e)&set(range(21,29))];assert g['lower_bound_vertices']==lowvs and g['lower_bound_edges']==lowes and whole_minimum(lowvs,lowes)==g['tauH']==31
    for C,edges,allowed in ((g['minimum_cover'],es,set(range(101))),(g['lower_bound_cover'],lowes,set(lowvs))):assert len(C)==len(set(C))==31 and set(C)<=allowed and all(set(e)&set(C) for e in edges)
    vs=sorted(set(range(101))-T);res=[e for e in es if not T&set(e)];assert g['residual_vertices']==vs and g['residual_edges']==res and len(vs)==92 and len(res)==34 and g['representatives']==[3,9,15]
    claw=next(vs0 for vs0 in components(vs,res) if 3 in vs0);assert claw==[0,1,2,3,6,9,12,15,18] and {frozenset(e) for e in res if set(e)<=set(claw)}=={frozenset(e) for e in [(0,1,2),(0,3,6),(1,9,12),(2,15,18)]}
    for r0 in g['forced']:
        A=r0['representatives'];C=r0['cover'];minimum=whole_minimum(vs,res,A);assert minimum==r0['tau']==26+int(len(A)==3) and len(C)==len(set(C))==minimum and set(A)<=set(C)<=set(vs) and all(set(e)&set(C) for e in res)
    assert len(g['forced'])==8 and g['W']==88*101+53*61-300*31==2821 and g['ledger']==2*g['W']==5642 and g['k']==9-(31-26)==4
    return states,dict(histogram)
def emit():
    data=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];setup=data[0];summary=data[-1];cs=[r for r in data if r['kind']=='component'];cases=[r for r in data if r['kind']=='case'];ws=[r for r in data if r['kind']=='source_witness'];g=next(r for r in data if r['kind']=='arithmetic_witness')
    src=[json.loads(s) for s in (ROOT/SOURCE).read_bytes().splitlines()];oldcat=[r for r in src if r['kind']=='component'];oldcases=[r for r in src if r['kind']=='case'];oldsource={(r['index'],r['source_choice']):r for r in oldcases};hosts=[json.loads(s) for s in (ROOT/HOSTS).read_bytes().splitlines()][1:-1]
    assert setup['component_count']==len(cs)==len(oldcat)==679 and len(cases)==len(oldsource)==10170 and setup['old_completion_leaves']==list(OLD) and {tuple(h['injection']) for h in hosts}==set(permutations(range(8),3))
    luts=[];oldluts=[];states=0;maxfree=0;free_hist=Counter();bad_catalogs=[]
    for i,(c,old) in enumerate(zip(cs,oldcat,strict=True)):
        assert c['id']==old['id']==i and c['vertices']==old['vertices'] and c['edges']==old['edges'];lut,n=verify_component(c);luts.append(lut);states+=n;maxfree=max(maxfree,len(c['free_representatives']));free_hist[len(c['representatives']),len(c['free_representatives'])]+=1
        if c['bad_triples']:bad_catalogs.append(i)
        point_to_rep={v:e['representative'] for e in c['eligible'] for v in e['private_points']};mapping={v:point_to_rep[v] for v in old['leaves']};assert c['completion_embedding']==[[v,mapping[v]] for v in old['leaves']];oldlut={}
        for r0 in old['profiles']:
            A=tuple(r0['leaves']);value=lut[tuple(sorted(mapping[v] for v in A))];assert value==r0['extra'];oldlut[A]=value
        oldluts.append(oldlut)
    keys={(tuple(c['vertices']),tuple(map(tuple,c['edges']))):i for i,c in enumerate(cs)};assert len(keys)==679 and {(c['index'],c['source_choice']) for c in cases}==set(oldsource)
    cache={};oldcache={};explicit=0;total=Counter();cat=Counter();domains=Counter();oldtotal=Counter();badreal=Counter();oldhist=Counter();roots=Counter();baseline=Counter();used=set();case_map={};badcase=Counter()
    for c in cases:
        q=oldsource[c['index'],c['source_choice']];h=hosts[c['index']];T=set(c['T']);es=h['original_edges'];assert c['T']==q['T'] and c['injection']==q['injection']==h['injection'] and c['realized']==q['realized']==(h['source_chart'] is not None)
        degree=Counter(v for e in es for v in e);assert len(T)==9 and all(degree[v]==3 for v in T) and all(len(T&set(e))<=1 for e in es);res=sorted(tuple(sorted(e)) for e in es if not T&set(e));assert len(res)==33;ids=[]
        for vs in components(set(range(100))-T,res):
            ee=tuple(e for e in res if set(e)<=set(vs));ids.append(keys[tuple(vs),ee])
        assert ids==q['components']==c['components'] and sum(cs[i]['tau'] for i in ids)==c['old_tau']==q['old_tau'];used.update(ids)
        signature=tuple(sorted((tuple(cs[i]['representatives']),tuple(sorted(luts[i].items()))) for i in ids if cs[i]['representatives']));reps=sorted(v for part,rows in signature for v in part);assert c['representatives']==reps
        if signature not in cache:cache[signature]=enumerate_responses(signature);explicit+=sum(comb(len(reps),k) for k in range(4))
        hist,categories,bad,cost=cache[signature];assert c['counts']=={str(k):v for k,v in hist.items()} and c['triple_categories']==dict(categories) and sorted(map(tuple,c['bad_triples']))==bad
        oldsig=tuple(sorted((tuple(oldcat[i]['leaves']),tuple(sorted(oldluts[i].items()))) for i in ids if oldcat[i]['leaves']))
        if oldsig not in oldcache:oldcache[oldsig]=enumerate_responses(oldsig)
        ohist,_,_,ocost=oldcache[oldsig];assert q['counts']==c['completion_counts']=={str(k):v for k,v in ohist.items()};old=[ocost(A) for A in ((),(53,),(55,),(53,55))];assert c['old53_55']==old
        emap={v:new for i in ids for v,new in cs[i]['completion_embedding']};assert set(emap)==set(OLD) and c['completion_embedding']==[[v,emap[v]] for v in OLD] and all(cost((emap[v],))==ocost((v,)) for v in OLD)
        assert c['inherited_delta']==q['inherited_delta'] and c['inherited_new_roots']==q['inherited_new_roots'] and c['inherited_full_ledger']==q['inherited_full_ledger']==5642
        total.update(hist);cat.update(categories);domains[len(reps)]+=1;oldtotal.update(ohist);badreal[c['realized']]+=len(bad);oldhist[tuple(old)]+=1;roots[tuple(c['inherited_new_roots'])]+=1;baseline[c['inherited_delta']]+=1;case_map[c['index'],c['source_choice']]=(c,cost)
        if bad:badcase[c['realized']]+=1
    assert used==set(range(679)) and maxfree==6 and domains=={29:576,30:2208,31:2706,32:4680} and cat=={'not_all_singles_free':33520044,'single_free_pair_obstruction':280044,'pairwise_free_joint_free':12636894,'pairwise_free_joint_costly':8472} and badreal=={True:7992,False:480}
    assert len(ws)==2 and {w['realized'] for w in ws}=={True,False}
    for w in ws:
        c,cost=case_map[w['index'],w['source_choice']];h=hosts[w['index']];es=h['original_edges'];T=set(w['T']);res=sorted(tuple(sorted(e)) for e in es if not T&set(e));vs=sorted(set(range(100))-T)
        assert w['T']==c['T'] and w['injection']==c['injection'] and w['original_edges']==es and w['residual_edges']==list(map(list,res)) and w['vertices']==vs and w['source_chart']==h['source_chart'] and w['arithmetic']==h['arithmetic'] and tuple(w['representatives']) in map(tuple,c['bad_triples'])
        assert len(w['forced'])==8
        for r0 in w['forced']:
            A=tuple(r0['representatives']);C=r0['cover'];minimum=c['old_tau']+cost(A);assert r0['tau']==minimum and len(C)==len(set(C))==minimum and set(A)<=set(C)<=set(vs) and all(set(e)&set(C) for e in res)
    geometry_states,fours=verify_geometry(g,next(w for w in ws if w['realized']),hosts[g['index']]);control=next(r for r in data if r['kind']=='control');_,controlstates=verify_component(control);assert control['name']=='dual-claw' and control['bad_triples']==[[53,55,57]]
    for field,counter in (('counts',total),('triple_categories',cat),('eligible_domain_histogram',domains),('bad_realized_states',badreal),('completion_counts',oldtotal),('old53_55_states',oldhist),('inherited_new_root_profiles',roots),('inherited_baseline_states',baseline)):assert summary[field]=={str(k):v for k,v in counter.items()},field
    assert summary['local_profile_entries']==9721==sum(len(c['profiles']) for c in cs) and summary['maximum_component_representatives']==9 and summary['maximum_individually_free_per_component']==6 and summary['inherited_full_ledger']==5642
    say(kind='summary',selections=10170,component_catalogs=679,local_forced_constraints=9721,matching_subset_states=states,response_signatures=len(cache),enumerated_labelled_combinations=explicit,completion_response_signatures=len(oldcache),source_triples=sum(n for (k,e),n in total.items() if k==3),triple_categories=dict(cat),bad_realized_states={str(k):v for k,v in badreal.items()},bad_selection_states={str(k):v for k,v in badcase.items()},bad_component_catalogs=bad_catalogs,maximum_individually_free_per_component=maxfree,eligible_free_component_histogram={str(k):v for k,v in free_hist.items()},fresh_geometry_hosts=1,fresh_geometry_fours=4082925,fresh_geometry_difference_histogram={str(k):v for k,v in fours.items()},fresh_witness_selection_subsets=geometry_states,auxiliary_matching_states=controlstates,inherited_full_ledger=5642,t=9,scope='finite all-private-edge obstruction census plus one freshly checked arithmetic source witness;not universal recovery/density')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_all_private_edges_io.py'))['run'](SELF,emit,{CERT:CERT_PIN,GEOMETRY:GEOMETRY_PIN},'independent')
