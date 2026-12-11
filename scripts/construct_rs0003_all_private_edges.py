#!/usr/bin/env python3
"""Direct covers for every private residual edge and exact global triple census."""
from pathlib import Path
from hashlib import sha256
from functools import cache
from fractions import Fraction as F
from collections import Counter
from itertools import combinations
from math import comb
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_all_private_edges.py'
INPUT='audits/phase28-rs0003-private-leaf-triples/next-all-private-edges-inputs.json';INPUT_PIN='02f5cd366d72742cd33e1106c66411057848c4beb6defa3cdcf084101b898b9a'
SOURCE='audits/phase28-rs0003-private-leaf-triples/certificates.jsonl';HOSTS='audits/phase28-rs0003-leaf-coupling/certificates.jsonl';OLD_LEAVES=tuple(range(53,94,2))
GEOMETRY='audits/phase28-rs0003-core8-exits/certificates.jsonl';GEOMETRY_PIN='020a42ae19aa31c9388399accf1711ee94161600b10c0ce6ca3a697558468e92'
def say(**r):print(json.dumps(r,sort_keys=True))
def mask(vs):return sum(1<<v for v in set(vs))
def pins():
    lf=lambda b:b.replace(b'\r\n',b'\n');data=json.loads((ROOT/INPUT).read_bytes());assert sha256(lf((ROOT/INPUT).read_bytes())).hexdigest()==INPUT_PIN and len(data['sha256_lf'])==6
    for p,h in data['sha256_lf'].items():assert sha256(lf((ROOT/p).read_bytes())).hexdigest()==h,p
def parts(vertices,edges):
    todo=set(vertices);out=[]
    while todo:
        vs={min(todo)};old=set()
        while vs!=old:old=vs.copy();vs|=set().union(*(set(e) for e in edges if set(e)&vs))
        todo-=vs;out.append(sorted(vs))
    return out
@cache
def cover(edges):
    if not edges:return 0
    return min(((1<<v)|cover(tuple(e for e in edges if not e>>v&1)) for v in range(120) if edges[0]>>v&1),key=lambda c:(c.bit_count(),c))
def local(vs,es):
    degree=Counter(v for e in es for v in e);eligible=[]
    for i,e in enumerate(es):
        private=sorted(v for v in e if degree[v]==1)
        if private:eligible.append(dict(edge_index=i,edge=e,private_points=private,representative=min(private)))
    reps=sorted(q['representative'] for q in eligible);mm=tuple(sorted(map(mask,es)));tau=cover(mm).bit_count();profiles=[];lut={};poly=Counter();compatible=[0]*4;bad=[]
    for k in range(min(3,len(reps))+1):
        for A in combinations(reps,k):
            F=mask(A);C=F|cover(tuple(e for e in mm if not e&F));extra=C.bit_count()-tau;assert 0<=extra<=k
            lut[A]=extra;profiles.append(dict(representatives=A,extra=extra,cover=[v for v in vs if C>>v&1]));poly[k,extra]+=1
            ok=all(lut[(v,)]==0 for v in A) and all(lut[B]==0 for B in combinations(A,2))
            if ok:compatible[k]+=1
            if k==3 and ok and extra:bad.append(A)
    free=[v for v in reps if lut[(v,)]==0];pair_costs=[dict(representatives=A,extra=lut[A]) for A in combinations(free,2)]
    return dict(vertices=vs,edges=es,eligible=eligible,representatives=reps,tau=tau,profiles=profiles,polynomial={str(k):v for k,v in poly.items()},compatible_counts=compatible,bad_triples=bad,free_representatives=free,free_pair_costs=pair_costs),lut,poly
def convolve(a,b):
    out=Counter()
    for (k,c),n in a.items():
        for (j,d),m in b.items():
            if k+j<=3:out[k+j,c+d]+=n*m
    return out
def whole_cover(vertices,edges,forced=()):
    C=[]
    for vs in parts(vertices,edges):
        es=tuple(sorted(mask(e) for e in edges if set(e)<=set(vs)));take=mask(set(forced)&set(vs));chosen=take|cover(tuple(e for e in es if not e&take));C.extend(v for v in vs if chosen>>v&1)
    return sorted(C)
def maximum_d3(edges):
    d=Counter(v for e in edges for v in e);vertices=sorted(v for v,n in d.items() if n==3);conflict=[sorted(set(e)&set(vertices)) for e in edges];answer=0
    for vs in parts(vertices,conflict):
        adj=tuple(mask(j for j,w in enumerate(vs) if w!=v and any(v in e and w in e for e in edges)) for v in vs)
        @cache
        def alpha(s):
            if not s:return 0
            b=s&-s;i=b.bit_length()-1;r=s^b;return max(alpha(r),1+alpha(r&~adj[i]))
        answer+=alpha((1<<len(vs))-1)
    return vertices,answer
def geometry_witness(w,h):
    raw=(ROOT/GEOMETRY).read_bytes();assert sha256(raw.replace(b'\r\n',b'\n')).hexdigest()==GEOMETRY_PIN;src=[json.loads(s) for s in raw.splitlines()];r=src[w['index']+1]
    assert r['index']==w['index'] and r['injection']==w['injection'] and r['chosen_chart']==h['source_chart'] and w['original_edges']==src[0]['base_edges']+r['core_edges']
    chart=next(c for c in r['arithmetic_cells'] if c['orientation']==r['chosen_chart']);xx=[F(v)*chart['scale'] for v in src[0]['old_values']+chart['new_values']];assert len(xx)==100 and all(v.denominator==1 for v in xx);x=list(map(int,xx))
    z=next(q['new_value'] for q in h['arithmetic'] if q['middle']==100);x.append(int(z));assert len(set(x))==101 and min(x)>0 and x[53]+x[55]==2*x[100]
    edges=w['original_edges']+[[53,55,100]];pairs={x[a]+x[b]:(a,b) for a,b in combinations(range(101),2)};assert len(pairs)==5050
    actual={tuple(sorted((*pairs[2*x[v]],v))) for v in range(101) if 2*x[v] in pairs};assert actual==set(tuple(sorted(e)) for e in edges) and len(actual)==61
    quartets=Counter()
    for a,b,c,d in combinations(sorted(x),4):
        n=len({b-a,c-a,d-a,c-b,d-b,d-c});assert n>=5;quartets[n]+=1
    assert sum(quartets.values())==comb(101,4)
    T=set(w['T']);residual=[e for e in edges if not set(e)&T];vertices=set(range(101))-T;forced=[]
    for k in range(4):
        for A in combinations(w['representatives'],k):
            C=whole_cover(vertices,residual,A);forced.append(dict(representatives=A,tau=len(C),cover=C))
    assert [r['tau'] for r in forced]==[26,26,26,26,26,26,26,27]
    d3,alpha=maximum_d3(edges);assert alpha==9 and len(T)==9 and T<=set(d3) and all(len(set(e)&T)<=1 for e in edges)
    low_vertices=set(range(101))-set(range(21,29));low_edges=[e for e in edges if not set(e)&set(range(21,29))];low_cover=whole_cover(low_vertices,low_edges);C=h['C'];assert len(low_cover)==len(C)==31 and all(set(e)&set(C) for e in edges)
    assert len(parts(range(101),edges))==1 and max(Counter(v for e in edges for v in e).values())==3 and all(len(set(e)&set(f))<=1 for e,f in combinations(edges,2))
    coordinate_strings=list(map(str,x));coordinate_hash=sha256((json.dumps(coordinate_strings,separators=(',',':'))+'\n').encode()).hexdigest()
    return dict(kind='arithmetic_witness',index=w['index'],source_choice=w['source_choice'],injection=w['injection'],source_chart=h['source_chart'],geometry_input=GEOMETRY,geometry_input_sha256_lf=GEOMETRY_PIN,coordinates=coordinate_strings,coordinate_sha256_lf=coordinate_hash,n=101,m=61,edges=edges,T=w['T'],degree3=d3,maximum_degree3=alpha,minimum_cover=C,tauH=31,lower_bound_vertices=sorted(low_vertices),lower_bound_edges=low_edges,lower_bound_cover=low_cover,residual_vertices=sorted(vertices),residual_edges=residual,representatives=w['representatives'],forced=forced,all_fours=sum(quartets.values()),four_difference_histogram={str(k):v for k,v in quartets.items()},AP_edges=len(actual),W=2821,ledger=5642,k=4,scope='one existing positive-integer101-point source freshly rechecked;pairwise private-port recovery shortcut refuted,not weighted-bound/global recovery')
def emit():
    pins();src=[json.loads(s) for s in (ROOT/SOURCE).read_bytes().splitlines()];oldcat=[r for r in src if r['kind']=='component'];source=[r for r in src if r['kind']=='case'];hosts=[json.loads(s) for s in (ROOT/HOSTS).read_bytes().splitlines()][1:-1]
    catalog=[];luts=[];polys=[];oldpolys=[];embeddings=[]
    for old in oldcat:
        c,lut,p=local(old['vertices'],old['edges']);c.update(kind='component',id=len(catalog));catalog.append(c);luts.append(lut);polys.append(p)
        mapping={v:q['representative'] for q in c['eligible'] for v in q['private_points']};emap={v:mapping[v] for v in old['leaves']};op=Counter()
        for r in old['profiles']:
            A=tuple(sorted(emap[v] for v in r['leaves']));assert lut[A]==r['extra'];op[len(A),lut[A]]+=1
        c['completion_embedding']=[[v,emap[v]] for v in old['leaves']];embeddings.append(emap);oldpolys.append(op)
    keys={(tuple(c['vertices']),tuple(map(tuple,c['edges']))):c['id'] for c in catalog};assert len(keys)==679
    cases=[];total=Counter();categories=Counter();domain_hist=Counter();oldtotal=Counter();bad_real=Counter();witnesses={};oldhist=Counter();root_hist=Counter();base_hist=Counter()
    for q in source:
        i=q['index'];h=hosts[i];T=set(q['T']);original=h['original_edges'];degree=Counter(v for e in original for v in e);assert len(T)==9 and all(degree[v]==3 for v in T) and all(len(T&set(e))<=1 for e in original)
        residual=sorted(tuple(sorted(e)) for e in original if not T&set(e));vertices=set(range(100))-T;ids=[]
        for vs in parts(vertices,residual):
            es=tuple(e for e in residual if set(e)<=set(vs));ids.append(keys[tuple(vs),es])
        assert ids==q['components'] and sum(catalog[c]['tau'] for c in ids)==q['old_tau'] and len(residual)==33
        poly=Counter({(0,0):1});cp=Counter({(0,0):1});op=Counter({(0,0):1});bad=[];owner={};emap={}
        for cid in ids:
            c=catalog[cid];poly=convolve(poly,polys[cid]);cp=convolve(cp,Counter({(j,0):n for j,n in enumerate(c['compatible_counts']) if n}));op=convolve(op,oldpolys[cid]);bad.extend(tuple(A) for A in c['bad_triples']);emap.update(embeddings[cid])
            for v in c['representatives']:owner[v]=cid
        reps=sorted(owner);n=len(reps);assert set(emap)==set(OLD_LEAVES) and len(set(emap.values()))==21 and all(sum(m for (j,e),m in poly.items() if j==k)==comb(n,k) for k in range(4))
        nfree=poly[1,0];pw=cp[3,0];counts={'not_all_singles_free':comb(n,3)-comb(nfree,3),'single_free_pair_obstruction':comb(nfree,3)-pw,'pairwise_free_joint_free':pw-len(bad),'pairwise_free_joint_costly':len(bad)};assert sum(counts.values())==comb(n,3)
        def excess(A):
            grouped={}
            for v in A:grouped.setdefault(owner[v],[]).append(v)
            return sum(luts[c][tuple(sorted(vs))] for c,vs in grouped.items())
        old=[excess(tuple(emap[v] for v in A)) for A in ((),(53,),(55,),(53,55))];assert q['counts']=={str(k):v for k,v in op.items()} and q['inherited_full_ledger']==5642
        c=dict(kind='case',index=i,source_choice=q['source_choice'],injection=q['injection'],realized=q['realized'],T=q['T'],components=ids,old_tau=q['old_tau'],representatives=reps,completion_embedding=[[v,emap[v]] for v in OLD_LEAVES],counts={str(k):v for k,v in poly.items()},triple_categories=counts,bad_triples=bad,completion_counts={str(k):v for k,v in op.items()},old53_55=old,inherited_delta=q['inherited_delta'],inherited_new_roots=q['inherited_new_roots'],inherited_full_ledger=5642)
        cases.append(c);total.update(poly);categories.update(counts);oldtotal.update(op);domain_hist[n]+=1;bad_real[q['realized']]+=len(bad);oldhist[tuple(old)]+=1;root_hist[tuple(q['inherited_new_roots'])]+=1;base_hist[q['inherited_delta']]+=1
        for A in bad:
            key=str(q['realized'])
            if key in witnesses:continue
            forced=[]
            for k in range(4):
                for F in combinations(A,k):
                    C=[]
                    for cid in ids:
                        localF=tuple(sorted(set(F)&set(catalog[cid]['representatives'])));C.extend(next(r['cover'] for r in catalog[cid]['profiles'] if tuple(r['representatives'])==localF))
                    forced.append(dict(representatives=F,tau=len(C),cover=sorted(C)))
            witnesses[key]=dict(kind='source_witness',index=i,source_choice=q['source_choice'],injection=q['injection'],T=q['T'],realized=q['realized'],representatives=A,original_edges=original,residual_edges=residual,vertices=sorted(vertices),forced=forced,source_chart=h['source_chart'],arithmetic=h['arithmetic'],scope='actual incidence witness;source realization inherited until fresh arithmetic check')
    control,_,_=local([0,1,2,53,54,55,56,57,58],[[0,1,2],[0,53,54],[1,55,56],[2,57,58]]);control.update(kind='control',name='dual-claw');assert control['bad_triples']==[(53,55,57)]
    geo=geometry_witness(witnesses['True'],hosts[witnesses['True']['index']])
    say(kind='setup',hosts=336,selections=10170,component_count=len(catalog),domain='one smallest degree1 residual representative per distinct eligible edge;full twin classes retained',old_completion_leaves=OLD_LEAVES)
    for c in catalog+cases+[control]+list(witnesses.values())+[geo]:say(**c)
    say(kind='summary',hosts=336,selections=10170,component_count=len(catalog),local_profile_entries=sum(len(c['profiles']) for c in catalog),maximum_component_representatives=max(len(c['representatives']) for c in catalog),maximum_individually_free_per_component=max(len(c['free_representatives']) for c in catalog),eligible_domain_histogram={str(k):v for k,v in domain_hist.items()},counts={str(k):v for k,v in total.items()},triple_categories=dict(categories),bad_realized_states={str(k):v for k,v in bad_real.items()},completion_counts={str(k):v for k,v in oldtotal.items()},old53_55_states={str(k):v for k,v in oldhist.items()},inherited_new_root_profiles={str(k):v for k,v in root_hist.items()},inherited_baseline_states={str(k):v for k,v in base_hist.items()},inherited_full_ledger=5642,t=9,scope='complete finite all-private-residual-edge triple census;general deletion identity;no universal recovery/density or new geometry')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_all_private_edges_io.py'))['run'](SELF,emit,{GEOMETRY:GEOMETRY_PIN},'certificates')
