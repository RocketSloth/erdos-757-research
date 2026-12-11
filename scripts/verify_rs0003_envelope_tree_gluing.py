#!/usr/bin/env python3
"""Independent Tarjan blocks, raw covers, graph-edge matchings and factor peeling."""
from pathlib import Path
from functools import cache
from collections import Counter
from itertools import combinations,product
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_envelope_tree_gluing.py';SOURCE='audits/phase28-rs0003-articulation-profiles/certificates.jsonl';CERT='audits/phase28-rs0003-envelope-tree-gluing/certificates.jsonl';CERT_PIN='bba3b3ab3f74099da0f6fcc8ce32f81988c581d3b7f5fc4369cc71bffc9693d1'
def say(**r):print(json.dumps(r,sort_keys=True))
@cache
def matching(J):
    if not J:return ()
    e=J[0];a=matching(J[1:]);b=tuple(sorted((e,*matching(tuple(f for f in J if not set(f)&set(e))))));return min((a,b),key=lambda M:(-len(M),M))
@cache
def search(E,A):
    if not E:return 0,()
    if any(set(e)<=set(A) for e in E):return None
    degree=Counter(v for e in E for v in e if v not in A);v=min(degree,key=lambda v:(-degree[v],v));a=search(tuple(e for e in E if v not in e),A);b=search(E,tuple(sorted((*A,v))));rows=[]
    if a is not None:rows.append((a[0]+1,tuple(sorted((*a[1],v)))))
    if b is not None:rows.append(b)
    return min(rows) if rows else None
def raw(E,R=(),A=()):
    if set(R)&set(A):return None
    x=search(tuple(sorted(tuple(sorted(set(e))) for e in E if not set(e)&set(R))),tuple(sorted(A)));return None if x is None else (len(R)+x[0],tuple(sorted((*R,*x[1]))))
def connected(adj):
    todo=set(adj);out=[]
    while todo:
        seen={min(todo)};stack=list(seen)
        while stack:
            node=stack.pop()
            for other in sorted(adj[node]):
                if other not in seen:seen.add(other);stack.append(other)
        todo-=seen;out.append(seen)
    return out
def tarjan(adj):
    seen={};low={};stack=[];bags=[]
    def visit(v,parent):
        seen[v]=low[v]=len(seen)
        if not adj[v]:bags.append((v,))
        for w in sorted(adj[v]):
            if w not in seen:
                stack.append((v,w));visit(w,v);low[v]=min(low[v],low[w])
                if low[w]>=seen[v]:
                    B=set()
                    while True:
                        e=stack.pop();B.update(e)
                        if e==(v,w):break
                    bags.append(tuple(sorted(B)))
            elif w!=parent and seen[w]<seen[v]:stack.append((v,w));low[v]=min(low[v],seen[w])
    for v in sorted(adj):
        if v not in seen:visit(v,None)
    assert not stack;return sorted(bags)
def emit():
    data=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];setup=data[0];families={r['fid']:r for r in data if r['kind']=='family'};bs=[r for r in data if r['kind']=='bag'];cases={r['bits']:r for r in data if r['kind']=='case'};summary=data[-1];src=[json.loads(s) for s in (ROOT/SOURCE).read_bytes().splitlines()];old=src[0];oldbs=[r for r in src if r['kind']=='bag'];oldcases={r['bits']:r for r in src if r['kind']=='case'};T=[5,7,10,14,17,20,22,25,29];full=old['full_edges'];V=sorted(set(range(101))-set(T));res=[e for e in full if not set(e).intersection(T)];attachments=[]
    for t in T:
        incident=[]
        for i in range(len(full)):
            if t in full[i]:incident.append(dict(edge=full[i],edge_index=i,pair=sorted(v for v in full[i] if v!=t)))
        attachments.append(dict(center=t,incident=incident))
    assert setup['T']==old['T']==T and setup['vertices']==old['vertices']==V and setup['full_edges']==full and setup['residual_edges']==old['residual_edges']==res and setup['attachment_maps']==old['attachment_maps']==attachments;potential=[*res,*(q['pair'] for a in attachments for q in a['incident'])];adj={v:set() for v in V}
    for e in potential:
        for v in e:adj[v]|=set(e)-{v}
    bags=tarjan(adj);assert [list(B) for B in bags]==setup['bags']==old['bags'];nb={v:[i for i,B in enumerate(bags) if v in B] for v in V if sum(v in B for B in bags)>1};tree={('b',i):{('v',v) for v in B if v in nb} for i,B in enumerate(bags)};tree.update({('v',v):{('b',i) for i in ids} for v,ids in nb.items()});assert len(connected(tree))==1 and sum(map(len,tree.values()))//2==len(tree)-1==82 and setup['incidence_nodes']==83 and setup['incidence_edges']==82 and setup['articulation_bags']=={str(v):ids for v,ids in nb.items()};assert len(bags)==len(bs)==46 and len(nb)==37 and set(cases)==set(oldcases)==set(range(512)) and setup['roots']==[old['root_bag']]
    owners=[]
    for e in potential:
        ids=[i for i,B in enumerate(bags) if set(e)<=set(B)];assert len(ids)==1;owners.append(ids[0])
    assert owners==setup['potential_constraint_owners'];unique=0;familyused=set();luts=[];counts=Counter();references=0
    assert set(families)==set(range(len(families))) and len({tuple(map(tuple,f['E'])) for f in families.values()})==len(families)
    for fid,f in sorted(families.items()):
        E=tuple(map(tuple,f['E']));assert E==tuple(sorted(set(E))) and all(e and e==tuple(sorted(set(e))) for e in E);freq=Counter(v for e in E for v in e);Q=sorted(v for v,d in freq.items() if d>=3);assert f['Q']==Q;J=tuple((i,j) for i in range(len(E)) for j in range(i+1,len(E)) if set(E[i])&set(E[j]));rows={tuple(c['F']):c for c in f['candidates']};assert len(rows)==len(f['candidates'])==2**len(Q);values=[];opt=raw(E);assert opt is not None
        for k in range(len(Q)+1):
            for F in combinations(Q,k):
                c=rows[F];B=[i for i,e in enumerate(E) if any(v in e for v in F)];Jd=tuple(e for e in J if not set(e)&set(B));M=tuple(map(tuple,c['matching']));flat=[v for e in M for v in e];nu=len(matching(Jd));value=len(F)+len(E)-len(B)-nu;C=c['cover'];assert len(M)==nu and len(flat)==len(set(flat)) and all(e in Jd for e in M) and c['B']==B and c['value']==value and set(F)<=set(C) and len(C)==len(set(C))<=value and all(set(e)&set(C) for e in E) and opt[0]<=value;values.append(value);unique+=1
        assert f['value']==min(values)==opt[0] and len(f['cover'])==len(set(f['cover']))==opt[0] and all(set(e)&set(f['cover']) for e in E);say(kind='family_checked',fid=fid,candidates=len(values),value=opt[0])
    for i,(B,q) in enumerate(zip(bags,bs,strict=True)):
        boundary=[v for v in B if v in nb];lr=[e for e in res if set(e)<=set(B)];dd={a['center']:[x['pair'] for x in a['incident'] if set(x['pair'])<=set(B)] for a in attachments};dd={t:es for t,es in dd.items() if es};support=sorted(dd);assert q['id']==i and q['vertices']==list(B) and q['boundary']==boundary and q['support']==support and q['residual_edges']==lr and q['demands']=={str(t):es for t,es in dd.items()};lut={(r['activation'],r['boundary']):r for r in q['profiles']};prior={(r['activation'],r['boundary']):r for r in oldbs[i]['profiles']};assert len(lut)==len(q['profiles'])==2**(len(support)+len(boundary)) and set(lut)==set(prior)
        for ab,r in lut.items():
            a,b=ab;R=tuple(v for j,v in enumerate(boundary) if b>>j&1);A=tuple(v for v in boundary if v not in R);E=[*lr,*(e for j,t in enumerate(support) if a>>j&1 for e in dd[t])];groups={};mapping=[None]*len(E);empty=[]
            for j,e in enumerate(E):
                if set(e)&set(R):mapping[j]=-1
                else:
                    shrunk=tuple(v for v in sorted(set(e)) if v not in A);groups.setdefault(shrunk,[]).append(j)
                    if not shrunk:empty.append(j)
            K=tuple(sorted(groups))
            for j,e in enumerate(K):
                for origin in groups[e]:mapping[origin]=j
            assert r['original_map']==mapping and r['empty_origins']==empty;opt=raw(E,R,A);value=None if opt is None else opt[0];assert r['value']==prior[ab]['value']==value
            if value is None:assert r['cover'] is r['fid'] is prior[ab]['cover'] is None
            else:
                f=families[r['fid']];familyused.add(f['fid']);assert f['E']==list(map(list,K)) and len(R)+f['value']==value;references+=len(f['candidates'])
                for C in [r['cover'],prior[ab]['cover']]:assert len(C)==len(set(C))==value and set(R)<=set(C)<=set(B) and not set(C)&set(A) and all(set(e)&set(C) for e in E)
            counts['local_profiles']+=1;counts['local_infeasible']+=value is None
        luts.append(lut);say(kind='bag_checked',id=i,profiles=len(lut))
    calls=operations=0
    def eliminate(ids,activations,fixed):
        nonlocal calls,operations
        calls+=1;constant=-sum((len(nb[v])-1)*b for v,b in fixed.items());factors=[]
        for i in ids:
            variables=tuple(v for v in bs[i]['boundary'] if v not in fixed);vals=[]
            for bits in product((0,1),repeat=len(variables)):
                assignment=dict(zip(variables,bits));assignment.update(fixed);b=sum(1<<j for j,v in enumerate(bs[i]['boundary']) if assignment[v]);key=sum(bit<<j for j,bit in enumerate(bits));vals.append((key,luts[i][activations[i],b]['value']))
            factors.append([variables,[v for k,v in sorted(vals)]])
        while factors:
            operations+=1;scalar=next((i for i,(vv,_) in enumerate(factors) if not vv),None)
            if scalar is not None:
                x=factors.pop(scalar)[1][0]
                if x is None:return None
                constant+=x;continue
            freq=Counter(v for vv,_ in factors for v in vv);private=next((v for v in sorted(freq) if freq[v]==1),None)
            if private is not None:
                i=next(i for i,(vv,_) in enumerate(factors) if private in vv);vv,vals=factors[i];rest=tuple(v for v in vv if v!=private);new=[]
                for s in range(1<<len(rest)):
                    assign={v:(s>>j)&1 for j,v in enumerate(rest)};choices=[]
                    for bit in (0,1):
                        assign[private]=bit;k=sum(1<<j for j,v in enumerate(vv) if assign[v]);x=vals[k]
                        if x is not None:choices.append(x-(len(nb[private])-1)*bit)
                    new.append(min(choices) if choices else None)
                factors[i]=[rest,new];continue
            i=next((i for i,(vv,_) in enumerate(factors) if len(vv)==1),None);assert i is not None,'non-forest factor structure';v=factors[i][0][0];msg=factors[i][1];j=next(j for j,(vv,_) in enumerate(factors) if j!=i and v in vv);vv,vals=factors[j];pos=vv.index(v);factors[j]=[vv,[None if x is None or msg[(s>>pos)&1] is None else x+msg[(s>>pos)&1] for s,x in enumerate(vals)]];factors.pop(i)
        return constant
    root=setup['roots'][0];branches={}
    for v in bs[root]['boundary']:
        reduced={n:ns-{('b',root)} for n,ns in tree.items() if n!=('b',root)};C=next(C for C in connected(reduced) if ('v',v) in C);assert not any(('v',w) in C for w in bs[root]['boundary'] if w!=v);branches[v]=tuple(sorted(n[1] for n in C if n[0]=='b'))
    hist=Counter();signature=set()
    for k in range(10):
        for S in combinations(T,k):
            s=sum(1<<j for j,t in enumerate(T) if t in S);r=cases[s];prior=oldcases[s];activ=[sum(1<<j for j,t in enumerate(q['support']) if t in S) for q in bs];tau=eliminate(tuple(range(46)),activ,{});assert r['tau']==prior['source_tau']==tau and r['bag_activations']==activ;C=r['residual_cover'];E=[*res,*(q['pair'] for a in attachments if a['center'] in S for q in a['incident'])];assert len(C)==len(set(C))==tau and set(C)<=set(V) and all(set(e)&set(C) for e in E);trace=[luts[i][activ[i],b] for i,b in enumerate(r['bag_boundary_masks'])];assert all(q['value'] is not None for q in trace) and sorted({v for q in trace for v in q['cover']})==C;states={int(v):b for v,b in r['articulation_states'].items()};assert set(states)==set(nb) and all(states[v]==((r['bag_boundary_masks'][i]>>bs[i]['boundary'].index(v))&1) for v in nb for i in nb[v]);charge=sum((len(nb[v])-1)*states[v] for v in nb);assert r['shared_charge']==charge and sum(q['value'] for q in trace)-charge==tau
            fullcover=sorted(set(C)|(set(T)-set(S)));assert r['full_cover']==fullcover and len(fullcover)==tau+9-len(S) and all(set(e)&set(fullcover) for e in full) and r['extra']==tau-26 and r['credit']==len(S)-(tau-26);messages={str(v):[eliminate(branches[v],activ,{v:b}) for b in (0,1)] for v in bs[root]['boundary']};assert messages==r['incoming_messages']==prior['incoming_messages'];values=[]
            for b in range(256):
                local=luts[root][activ[root],b]['value'];terms=[messages[str(v)][(b>>j)&1] for j,v in enumerate(bs[root]['boundary'])];values.append(None if local is None or any(x is None for x in terms) else local+sum(terms))
            assert values==r['root_values']==prior['root_values'] and min(v for v in values if v is not None)==tau;hist[tau-26]+=1;signature.add(json.dumps([activ[root],messages],sort_keys=True));say(kind='case_checked',bits=s,tau=tau,shared_charge=charge)
    controls=[r for r in data if r['kind']=='control'];assert len(controls)==7
    for r in controls:
        CB=r['bags'];CE=r['edges'];vv=sorted({v for B in CB for v in B});dd=Counter(v for B in CB for v in B);cn={v:[i for i,B in enumerate(CB) if v in B] for v in dd if dd[v]>1};ct={('b',i):{('v',v) for v in B if v in cn} for i,B in enumerate(CB)};ct.update({('v',v):{('b',i) for i in ids} for v,ids in cn.items()});valid=all(sum(len(ct[n]) for n in C)//2==len(C)-1 for C in connected(ct));assert valid==r['tree_valid'];fixed={int(v):x for v,x in r['fixed'].items()};best=None
        for size in range(len(vv)+1):
            choices=[C for C in combinations(vv,size) if all((v in C)==bool(b) for v,b in fixed.items()) and all(set(e)&set(C) for E in CE for e in E)]
            if choices:best=(size,choices[0]);break
        assert r['value']==(None if best is None else best[0])
        if best is None:assert r['cover'] is None
        else:assert len(r['cover'])==len(set(r['cover']))==best[0] and all((v in r['cover'])==bool(b) for v,b in fixed.items()) and all(set(e)&set(r['cover']) for E in CE for e in E)
        if r['name']=='cyclic-triangle':assert not valid and best[0]==2 and r['uncorrected_scalar_sum']==3
    assert familyused==set(families) and dict(counts)==summary['counts'] and counts=={'local_profiles':4338,'local_infeasible':536} and references==summary['candidate_references'] and unique==summary['unique_candidates'] and summary['extra_histogram']=={str(k):v for k,v in hist.items()} and len(signature)==summary['root_response_signatures'];say(kind='summary',counts=dict(counts),bags=46,articulations=37,global_patterns=512,root_boundary_values=131072,root_response_signatures=len(signature),extra_histogram=dict(hist),canonical_families=len(families),unique_candidates=unique,candidate_references=references,matching_edge_states=matching.cache_info().currsize,raw_cover_states=search.cache_info().currsize,factor_elimination_calls=calls,factor_elimination_steps=operations,controls=7,full_tau=31,base_tau=26,maximumT=9,W=2821,full_ledger=5642,scope='independent raw-cover/matching/Tarjan/factor-elimination audit of one savedT;not global recovery/human/formal certification')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_envelope_tree_gluing_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
