#!/usr/bin/env python3
"""Recursive cut decomposition,exhaustive local profiles and tree messages."""
from pathlib import Path
from functools import cache
from collections import Counter
from hashlib import sha256
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_articulation_profiles.py';SOURCE='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';GATE='audits/phase28-rs0003-articulation-profiles/geometry-replay-manifest.json';GATE_PIN='a2a8ef5aacae2dea55536a357b0cd80aec9a97470623556e59ee7c589c29d91b';INF=10**6
def say(**r):print(json.dumps(r,sort_keys=True))
def mask(vs):return sum(1<<v for v in set(vs))
def graph(vs,edges):
    adj={v:set() for v in vs}
    for e in edges:
        for v in e:adj[v].update(set(e)-{v})
    return adj
def parts(V,adj):
    todo=set(V);out=[]
    while todo:
        seen={min(todo)};front=list(seen)
        while front:
            v=front.pop();new=(adj[v]&V)-seen;seen|=new;front.extend(new)
        todo-=seen;out.append(seen)
    return out
def split(V,adj):
    for v in sorted(V):
        pp=parts(V-{v},adj)
        if len(pp)>1:return [B for p in pp for B in split(p|{v},adj)]
    return [tuple(sorted(V))]
def local_profile(B,boundary,res,demands):
    supports=sorted(demands);rows=[None]*(1<<(len(supports)+len(boundary)));n=len(B);values=[0]*(1<<n);bp=[0]*(1<<n);positions={v:i for i,v in enumerate(boundary)};re=list(map(mask,res));de={t:list(map(mask,demands[t])) for t in supports};candidates=updates=0
    for s in range(1<<n):
        if s:
            b=s&-s;i=b.bit_length()-1;r=s^b;values[s]=values[r]|(1<<B[i]);bp[s]=bp[r]|((1<<positions[B[i]]) if B[i] in positions else 0)
        C=values[s];candidates+=1
        if not all(e&C for e in re):continue
        can=sum(1<<j for j,t in enumerate(supports) if all(e&C for e in de[t]));a=can
        while True:
            key=(a<<len(boundary))|bp[s];candidate=(s.bit_count(),C)
            if rows[key] is None or candidate<rows[key]:rows[key]=candidate
            updates+=1
            if not a:break
            a=(a-1)&can
    profiles=[]
    for a in range(1<<len(supports)):
        for b in range(1<<len(boundary)):
            value=rows[(a<<len(boundary))|b];profiles.append(dict(activation=a,boundary=b,value=value[0] if value else None,cover=[v for v in B if value and value[1]>>v&1] if value else None))
    return supports,profiles,candidates,updates
def emit():
    gate=json.loads((ROOT/GATE).read_bytes());assert gate['exit']==0 and gate['stderr']['lf']==sha256(b'').hexdigest() and sha256((ROOT/'audits/phase28-rs0003-articulation-profiles/geometry-replay-stdout.log').read_bytes().replace(b'\r\n',b'\n')).hexdigest()==gate['stdout']['lf']
    src=list(map(json.loads,(ROOT/SOURCE).read_bytes().splitlines()));T=[5,7,10,14,17,20,22,25,29];q=next(r for r in src if r['kind']=='maximum_T' and r['T']==T);old={r['bits']:r for r in src if r['kind']=='case' and r['tid']==q['tid']};full=src[0]['full_edges'];vs=set(q['vertices']);demands=[dict(center=m['center'],**d) for m in q['attachment_maps'] for d in m['incident']];potential=q['residual_edges']+[d['pair'] for d in demands];adj=graph(vs,potential);assert len(parts(vs,adj))==1;bags=sorted(split(vs,adj));degrees=Counter(v for B in bags for v in B);art=sorted(v for v,n in degrees.items() if n>1);nb={v:[i for i,B in enumerate(bags) if v in B] for v in art};root=max(range(len(bags)),key=lambda i:len(bags[i]));assert len(bags)==46 and len(art)==37 and max(map(len,bags))==17 and sum(len(x) for x in nb.values())==len(bags)+len(art)-1
    for e in potential:assert sum(set(e)<=set(B) for B in bags)==1
    say(kind='setup',T=T,source_tid=q['tid'],vertices=sorted(vs),residual_edges=q['residual_edges'],full_edges=full,attachment_maps=q['attachment_maps'],bags=bags,articulations=art,articulation_bags={str(v):ids for v,ids in nb.items()},root_bag=root,geometry_gate=GATE,geometry_gate_sha256_lf=GATE_PIN)
    lp=local_profile([0,1],[0],[[0,1]],{})[1];rp=local_profile([0,2],[0],[[0,2]],{})[1];sp=local_profile([0],[0],[[0]],{})[1];assert [r['value'] for r in lp]==[1,1] and [r['value'] for r in sp]==[None,1]
    say(kind='boundary_controls',left=lp,right=rp,singleton=sp,union_tau=1,banned_union_tau=2,uncorrected_scalar_sum=2,scope='auxiliary mixed-constraint controls;no source/arithmetic/full-host ledger inherited')
    catalog=[];luts=[];total_candidates=total_updates=0
    for i,B in enumerate(bags):
        boundary=[v for v in B if degrees[v]>1];res=[e for e in q['residual_edges'] if set(e)<=set(B)];dd={t:[d['pair'] for d in demands if d['center']==t and set(d['pair'])<=set(B)] for t in T};dd={t:e for t,e in dd.items() if e};support,profiles,candidates,updates=local_profile(B,boundary,res,dd);r=dict(kind='bag',id=i,vertices=B,boundary=boundary,support=support,residual_edges=res,demands={str(t):es for t,es in dd.items()},profiles=profiles,vertex_subsets=candidates,compatible_updates=updates);catalog.append(r);luts.append({(p['activation'],p['boundary']):p for p in profiles});total_candidates+=candidates;total_updates+=updates;say(**r)
    all_messages=0;counter=[];hist=Counter();signature=set()
    for s in range(512):
        S={t for j,t in enumerate(T) if s>>j&1};activations=[sum(1<<j for j,t in enumerate(B['support']) if t in S) for B in catalog]
        @cache
        def bmsg(i,parent,state):
            B=catalog[i];best=(INF,0,(),())
            for b in range(1<<len(B['boundary'])):
                if parent!=-1 and ((b>>B['boundary'].index(parent))&1)!=state:continue
                row=luts[i][activations[i],b]
                if row['value'] is None:continue
                value=row['value'];C=mask(row['cover']);chosen=[(i,b)];assigned=[];ok=True
                for j,v in enumerate(B['boundary']):
                    bit=(b>>j)&1;assigned.append((v,bit))
                    if v==parent:continue
                    x=amsg(v,i,bit)
                    if x[0]>=INF:ok=False;break
                    value+=x[0];C|=x[1];chosen.extend(x[2]);assigned.extend(x[3])
                if ok:
                    candidate=(value,C,tuple(chosen),tuple(assigned))
                    if candidate[:2]<best[:2]:best=candidate
            return best
        @cache
        def amsg(v,parent,state):
            value=-(len(nb[v])-1)*state;C=0;chosen=[];assigned=[]
            for i in nb[v]:
                if i==parent:continue
                x=bmsg(i,v,state)
                if x[0]>=INF:return INF,0,(),()
                value+=x[0];C|=x[1];chosen.extend(x[2]);assigned.extend(x[3])
            return value,C,tuple(chosen),tuple(assigned)
        result=bmsg(root,-1,-1);tau,C,choices,assign=result;cc=[v for v in sorted(vs) if C>>v&1];active=q['residual_edges']+[d['pair'] for d in demands if d['center'] in S];assert tau==len(cc)==old[s]['tau'] and all(set(e)&set(cc) for e in active);fullcover=sorted(set(cc)|(set(T)-S));assert len(fullcover)==old[s]['tau']+9-len(S) and all(set(e)&set(fullcover) for e in full);chosen=dict(choices);assignment=dict(assign);assert len(chosen)==46 and all(assignment[v]==((chosen[i]>>catalog[i]['boundary'].index(v))&1) for v in art for i in nb[v]);messages={str(v):[None if amsg(v,root,b)[0]>=INF else amsg(v,root,b)[0] for b in (0,1)] for v in catalog[root]['boundary']};rootvals=[]
        for b in range(1<<len(catalog[root]['boundary'])):
            r=luts[root][activations[root],b];terms=[messages[str(v)][(b>>j)&1] for j,v in enumerate(catalog[root]['boundary'])];rootvals.append(None if r['value'] is None or any(x is None for x in terms) else r['value']+sum(terms))
        assert min(x for x in rootvals if x is not None)==tau;key=json.dumps([activations[root],messages],sort_keys=True);signature.add(key);row=dict(kind='case',bits=s,source_tau=tau,extra=tau-26,credit=len(S)-(tau-26),residual_cover=cc,full_cover=fullcover,bag_activations=activations,bag_boundary_masks=[chosen[i] for i in range(46)],articulation_states={str(v):assignment[v] for v in art},root_activation=activations[root],incoming_messages=messages,root_values=rootvals);say(**row);hist[tau-26]+=1;all_messages+=bmsg.cache_info().currsize+amsg.cache_info().currsize
        if s in (0,1,2,3,4,5,6,16,17,20,21):counter.append(row)
    assert sum(len(B['profiles']) for B in catalog)==4338 and total_candidates==131600
    say(kind='counterexample_profiles',cases=counter)
    say(kind='summary',bags=46,articulations=37,max_bag_points=17,max_bag_boundary=8,max_bag_support=4,local_profile_rows=4338,feasible_profiles=sum(p['value'] is not None for B in catalog for p in B['profiles']),infeasible_profiles=sum(p['value'] is None for B in catalog for p in B['profiles']),local_vertex_subsets=total_candidates,compatible_updates=total_updates,global_patterns=512,tree_message_states=all_messages,root_response_signatures=len(signature),root_bag=root,root_vertices=catalog[root]['vertices'],root_boundary=catalog[root]['boundary'],root_support=catalog[root]['support'],extra_histogram=dict(hist),full_tau=31,base_tau=26,maximumT=9,W=2821,full_ledger=5642,scope='general conditional articulation gluing plus complete literal local profiles/one-host saved-T reconstruction;no universal recovery/density')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_articulation_profiles_io.py'))['run'](SELF,emit,{GATE:GATE_PIN},'certificates')
