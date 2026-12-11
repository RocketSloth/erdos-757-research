#!/usr/bin/env python3
"""Independent Tarjan blocks,forced/banned vertex search and factor elimination."""
from pathlib import Path
from functools import cache
from collections import Counter
from hashlib import sha256
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_articulation_profiles.py';CERT='audits/phase28-rs0003-articulation-profiles/certificates.jsonl';CERT_PIN='d4d7af5f79761b8f1745ceb40b9929cf49d504f741c38487d9496bc6940069cf';SOURCE='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';GATE='audits/phase28-rs0003-articulation-profiles/geometry-replay-manifest.json';GATE_PIN='a2a8ef5aacae2dea55536a357b0cd80aec9a97470623556e59ee7c589c29d91b';INF=10**6
def say(**r):print(json.dumps(r,sort_keys=True))
def clean(es):
    ss={tuple(sorted(set(e))) for e in es};return tuple(sorted(e for e in ss if not any(set(f)<set(e) for f in ss)))
@cache
def optimum(es):
    if not es:return 0
    if () in es:return INF
    F={e[0] for e in es if len(e)==1}
    if F:
        v=optimum(clean(e for e in es if not set(e)&F));return INF if v>=INF else len(F)+v
    freq=Counter(v for e in es for v in e);v=min(freq,key=lambda w:(-freq[w],w));a=optimum(clean(e for e in es if v not in e));b=optimum(clean(tuple(w for w in e if w!=v) for e in es));return min(INF if a>=INF else 1+a,b)
def graph(vs,es):
    adj={v:set() for v in vs}
    for e in es:
        for v in e:adj[v]|=set(e)-{v}
    return adj
def connected(adj,ban=None):
    todo=set(adj)-({ban} if ban is not None else set());parts=[]
    while todo:
        seen={min(todo)};front=list(seen)
        while front:
            v=front.pop();new=(adj[v]-({ban} if ban is not None else set()))-seen;seen|=new;front.extend(new)
        todo-=seen;parts.append(seen)
    return parts
def tarjan(adj):
    seen={};low={};stack=[];bags=[];clock=[0]
    def dfs(v,parent):
        seen[v]=low[v]=clock[0];clock[0]+=1
        for w in sorted(adj[v]):
            if w not in seen:
                stack.append((v,w));dfs(w,v);low[v]=min(low[v],low[w])
                if low[w]>=seen[v]:
                    B=set()
                    while True:
                        e=stack.pop();B.update(e)
                        if e==(v,w):break
                    bags.append(tuple(sorted(B)))
            elif w!=parent and seen[w]<seen[v]:stack.append((v,w));low[v]=min(low[v],seen[w])
    dfs(min(adj),None);assert len(seen)==len(adj) and not stack;return sorted(bags)
def emit():
    data=list(map(json.loads,(ROOT/CERT).read_bytes().splitlines()));setup=data[0];summary=data[-1];bs=[r for r in data if r['kind']=='bag'];cases=[r for r in data if r['kind']=='case'];src=list(map(json.loads,(ROOT/SOURCE).read_bytes().splitlines()));T=[5,7,10,14,17,20,22,25,29];t=next(r for r in src if r['kind']=='maximum_T' and r['T']==T);prior={r['bits']:r for r in src if r['kind']=='case' and r['tid']==t['tid']};full=src[0]['full_edges'];vs=set(t['vertices']);demands=[dict(center=m['center'],**d) for m in t['attachment_maps'] for d in m['incident']];potential=t['residual_edges']+[d['pair'] for d in demands];adj=graph(vs,potential);bags=tarjan(adj);deg=Counter(v for B in bags for v in B);art=sorted(v for v,n in deg.items() if n>1);assert art==[v for v in sorted(vs) if len(connected(adj,v))>1] and bags==list(map(tuple,setup['bags'])) and len(bs)==46 and len(art)==37 and len(cases)==512
    assert setup['T']==T and setup['residual_edges']==t['residual_edges'] and setup['vertices']==sorted(vs) and setup['attachment_maps']==t['attachment_maps'] and setup['full_edges']==full and setup['articulations']==art
    allT=[r for r in src if r['kind']=='maximum_T'];assert len(allT)==45
    for q in allT:assert len(connected(graph(q['vertices'],q['residual_edges']+[d['pair'] for m in q['attachment_maps'] for d in m['incident']])))==1
    nb={v:[i for i,B in enumerate(bags) if v in B] for v in art};tree={('b',i):{('v',v) for v in B if v in nb} for i,B in enumerate(bags)};tree.update({('v',v):{('b',i) for i in ids} for v,ids in nb.items()});assert sum(map(len,tree.values()))//2==len(tree)-1 and len(connected(tree))==1
    assert setup['articulation_bags']=={str(v):ids for v,ids in nb.items()};luts=[];rows=feasible=0
    for i,(B,q) in enumerate(zip(bags,bs,strict=True)):
        boundary=[v for v in B if v in nb];res=[e for e in t['residual_edges'] if set(e)<=set(B)];dd={c:[d['pair'] for d in demands if d['center']==c and set(d['pair'])<=set(B)] for c in T};dd={c:es for c,es in dd.items() if es};support=sorted(dd);assert q['id']==i and q['vertices']==list(B) and q['boundary']==boundary and q['support']==support and q['residual_edges']==res and q['demands']=={str(c):es for c,es in dd.items()}
        expected=[(a,b) for a in range(1<<len(support)) for b in range(1<<len(boundary))];assert [(r['activation'],r['boundary']) for r in q['profiles']]==expected;lut={}
        for r in q['profiles']:
            a,b=r['activation'],r['boundary'];F={v for j,v in enumerate(boundary) if b>>j&1};U=set(boundary)-F;es=res+[e for j,c in enumerate(support) if a>>j&1 for e in dd[c]];remaining=clean(set(e)-U for e in es if not set(e)&F);value=optimum(remaining);minimum=None if value>=INF else len(F)+value;assert r['value']==minimum
            if minimum is None:assert r['cover'] is None
            else:
                C=r['cover'];assert len(C)==len(set(C))==minimum and F<=set(C)<=set(B) and not U&set(C) and all(set(e)&set(C) for e in es);feasible+=1
            lut[a,b]=r;rows+=1
        luts.append(lut);say(kind='bag_checked',id=i,points=len(B),boundary=len(boundary),support=len(support),profiles=len(expected))
    for e in potential:assert sum(set(e)<=set(B) for B in bags)==1
    root=setup['root_bag'];assert len(bags[root])==17;branches={}
    for v in bs[root]['boundary']:
        seen={('v',v)};front=list(seen)
        while front:
            node=front.pop();new=tree[node]-seen-{('b',root)};seen|=new;front.extend(new)
        branches[v]=tuple(sorted(i for typ,i in seen if typ=='b'));assert not any(('v',w) in seen for w in bs[root]['boundary'] if w!=v)
    calls=operations=0
    def eliminate(ids,activations,fixed):
        nonlocal calls,operations
        calls+=1;constant=-sum((deg[v]-1)*b for v,b in fixed.items());factors=[]
        for i in ids:
            variables=tuple(v for v in bs[i]['boundary'] if v not in fixed);vals=[]
            for s in range(1<<len(variables)):
                assignment={v:(s>>j)&1 for j,v in enumerate(variables)};assignment.update(fixed);b=sum(1<<j for j,v in enumerate(bs[i]['boundary']) if assignment[v]);vals.append(luts[i][activations[i],b]['value'])
            factors.append([variables,vals])
        while factors:
            operations+=1;scalar=next((i for i,(vv,aa) in enumerate(factors) if not vv),None)
            if scalar is not None:
                value=factors.pop(scalar)[1][0]
                if value is None:return None
                constant+=value;continue
            count=Counter(v for vv,aa in factors for v in vv);private=next((v for v in sorted(count) if count[v]==1),None)
            if private is not None:
                i=next(i for i,(vv,aa) in enumerate(factors) if private in vv);vv,aa=factors[i];rest=tuple(v for v in vv if v!=private);new=[]
                for s in range(1<<len(rest)):
                    assignment={v:(s>>j)&1 for j,v in enumerate(rest)};choices=[]
                    for b in (0,1):
                        assignment[private]=b;key=sum(1<<j for j,v in enumerate(vv) if assignment[v]);value=aa[key]
                        if value is not None:choices.append(value-(deg[private]-1)*b)
                    new.append(min(choices) if choices else None)
                factors[i]=[rest,new];continue
            i=next((i for i,(vv,aa) in enumerate(factors) if len(vv)==1),None);assert i is not None,'factor cycle or invalid decomposition';v=factors[i][0][0];message=factors[i][1];j=next(j for j,(vv,aa) in enumerate(factors) if j!=i and v in vv);vv,aa=factors[j];pos=vv.index(v);factors[j]=[vv,[None if value is None or message[(s>>pos)&1] is None else value+message[(s>>pos)&1] for s,value in enumerate(aa)]];factors.pop(i)
        return constant
    signature=set();hist=Counter()
    for s,r in enumerate(cases):
        S={c for j,c in enumerate(T) if s>>j&1};activations=[sum(1<<j for j,c in enumerate(q['support']) if c in S) for q in bs];tau=eliminate(tuple(range(46)),activations,{});assert r['bits']==s and r['bag_activations']==activations and r['source_tau']==tau==prior[s]['tau'];C=r['residual_cover'];active=t['residual_edges']+[d['pair'] for d in demands if d['center'] in S];assert len(C)==len(set(C))==tau and set(C)<=vs and all(set(e)&set(C) for e in active)
        trace=[luts[i][activations[i],b] for i,b in enumerate(r['bag_boundary_masks'])];assert all(q['value'] is not None for q in trace);union=sorted({v for q in trace for v in q['cover']});assert union==C
        states={int(v):b for v,b in r['articulation_states'].items()};assert set(states)==set(art) and all(states[v]==((r['bag_boundary_masks'][i]>>bs[i]['boundary'].index(v))&1) for v in art for i in nb[v])
        assert sum(q['value'] for q in trace)-sum((deg[v]-1)*states[v] for v in art)==tau;fullcover=sorted(set(C)|(set(T)-S));assert r['full_cover']==fullcover and len(fullcover)==9-len(S)+tau and all(set(e)&set(fullcover) for e in full) and r['extra']==tau-26 and r['credit']==len(S)-(tau-26)
        messages={str(v):[eliminate(branches[v],activations,{v:b}) for b in (0,1)] for v in bs[root]['boundary']};assert messages==r['incoming_messages'];rootvals=[]
        for b in range(1<<len(bs[root]['boundary'])):
            local=luts[root][activations[root],b]['value'];terms=[messages[str(v)][(b>>j)&1] for j,v in enumerate(bs[root]['boundary'])];rootvals.append(None if local is None or any(x is None for x in terms) else local+sum(terms))
        assert r['root_activation']==activations[root] and rootvals==r['root_values'] and min(x for x in rootvals if x is not None)==tau;signature.add(json.dumps([activations[root],messages],sort_keys=True));hist[tau-26]+=1
        say(kind='case_checked',bits=s,tau=tau,root_boundary_patterns=len(rootvals),independent_messages=16)
    counter=next(r for r in data if r['kind']=='counterexample_profiles');assert counter['cases']==[r for r in cases if r['bits'] in (0,1,2,3,4,5,6,16,17,20,21)];assert cases[2]['extra']==cases[5]['extra']==0 and cases[3]['extra']==cases[6]['extra']==1 and all(cases[s]['extra']==0 for s in [1,4,16,5,17,20]) and cases[21]['extra']==1
    ctl=next(r for r in data if r['kind']=='boundary_controls')
    for name,vertices,edges in [('left',[0,1],[[0,1]]),('right',[0,2],[[0,2]]),('singleton',[0],[[0]])]:
        for b,r in enumerate(ctl[name]):
            F={0} if b else set();U=set() if b else {0};value=optimum(clean(set(e)-U for e in edges if not set(e)&F));expected=None if value>=INF else len(F)+value;assert r['boundary']==b and r['activation']==0 and r['value']==expected
            if expected is None:assert r['cover'] is None
            else:assert len(r['cover'])==expected and F<=set(r['cover'])<=set(vertices) and not U&set(r['cover']) and all(set(e)&set(r['cover']) for e in edges)
    assert ctl['union_tau']==optimum(clean([[0,1],[0,2]]))==1 and ctl['banned_union_tau']==optimum(clean([[1],[2]]))==2 and ctl['uncorrected_scalar_sum']==2
    assert rows==4338==summary['local_profile_rows'] and feasible==summary['feasible_profiles'] and rows-feasible==summary['infeasible_profiles'] and summary['root_response_signatures']==len(signature) and summary['extra_histogram']=={str(k):v for k,v in hist.items()}
    say(kind='summary',bags=46,articulations=37,max_bag_points=17,local_profile_rows=rows,feasible_profiles=feasible,infeasible_profiles=rows-feasible,vertex_branch_states=optimum.cache_info().currsize,global_patterns=512,factor_elimination_calls=calls,factor_elimination_steps=operations,verified_root_boundary_values=512*256,root_response_signatures=len(signature),all_T_connected=45,base_tau=26,full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='independent Tarjan/forced-banned minima/factor elimination verifies complete conditional profiles and literal actual-host counterexamples;not universal closure/human/formal certification')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_articulation_profiles_io.py'))['run'](SELF,emit,{CERT:CERT_PIN,GATE:GATE_PIN},'independent')
