#!/usr/bin/env python3
"""Fresh matching envelopes and recursive forest messages, with exact witnesses."""
from pathlib import Path
from functools import cache
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_envelope_tree_gluing.py';SOURCE='audits/phase28-rs0003-articulation-profiles/certificates.jsonl'
def say(**r):print(json.dumps(r,sort_keys=True))
def clean(E):return tuple(sorted(set(tuple(sorted(set(e))) for e in E)))
@cache
def matching(adj,s):
    if not s:return ()
    b=s&-s;i=b.bit_length()-1;t=s^b;choices=[matching(adj,t)];neighbors=adj[i]&t
    while neighbors:
        q=neighbors&-neighbors;neighbors-=q;j=q.bit_length()-1;choices.append(tuple(sorted(((i,j),*matching(adj,t^q)))))
    return min(choices,key=lambda M:(-len(M),M))
def parts(V,adj):
    todo=set(V);out=[]
    while todo:
        seen={min(todo)};front=list(seen)
        while front:
            v=front.pop();new=(adj[v]&set(V))-seen;seen|=new;front.extend(new)
        todo-=seen;out.append(seen)
    return out
def split(V,adj):
    for v in sorted(V):
        pp=parts(V-{v},adj)
        if len(pp)>1:return [B for p in pp for B in split(p|{v},adj)]
    return [tuple(sorted(V))]
def topology(bags):
    degree=Counter(v for B in bags for v in B);nb={v:[i for i,B in enumerate(bags) if v in B] for v in sorted(degree) if degree[v]>1};tree={('b',i):{('v',v) for v in B if v in nb} for i,B in enumerate(bags)};tree.update({('v',v):{('b',i) for i in ids} for v,ids in nb.items()});components=parts(set(tree),tree);valid=all(sum(len(tree[n]) for n in C)//2==len(C)-1 for C in components);roots=[max((n[1] for n in C if n[0]=='b'),key=lambda i:(len(bags[i]),-i)) for C in components];return nb,tree,roots,valid
def solve(catalog,nb,roots,activations,fixed={}):
    @cache
    def bmsg(i,parent,state):
        B=catalog[i];best=None
        for b in range(1<<len(B['boundary'])):
            if parent!=-1 and ((b>>B['boundary'].index(parent))&1)!=state:continue
            if any(v in fixed and ((b>>j)&1)!=fixed[v] for j,v in enumerate(B['boundary'])):continue
            row=B['lut'][activations[i],b]
            if row['value'] is None:continue
            value=row['value'];C=set(row['cover']);choices=[(i,b)];ok=True
            for j,v in enumerate(B['boundary']):
                if v==parent:continue
                child=vmsg(v,i,(b>>j)&1)
                if child is None:ok=False;break
                value+=child[0];C.update(child[1]);choices.extend(child[2])
            if ok:
                candidate=(value,tuple(sorted(C)),tuple(sorted(choices)))
                if best is None or candidate<best:best=candidate
        return best
    @cache
    def vmsg(v,parent,state):
        value=-(len(nb[v])-1)*state;C=set();choices=[]
        for i in nb[v]:
            if i==parent:continue
            child=bmsg(i,v,state)
            if child is None:return None
            value+=child[0];C.update(child[1]);choices.extend(child[2])
        return value,tuple(sorted(C)),tuple(sorted(choices))
    out=[bmsg(i,-1,-1) for i in roots]
    result=None if any(x is None for x in out) else (sum(x[0] for x in out),tuple(sorted({v for x in out for v in x[1]})),tuple(sorted(q for x in out for q in x[2])))
    return result,bmsg,vmsg
def emit():
    src=[json.loads(s) for s in (ROOT/SOURCE).read_bytes().splitlines()];old=src[0];oldbags=[r for r in src if r['kind']=='bag'];oldcases={r['bits']:r for r in src if r['kind']=='case'};T=old['T'];full=old['full_edges'];V=sorted(set(range(101))-set(T));res=[e for e in full if not set(e)&set(T)];attachments=[dict(center=t,incident=[dict(edge=e,edge_index=i,pair=sorted(set(e)-{t})) for i,e in enumerate(full) if t in e]) for t in T];assert old['vertices']==V and old['residual_edges']==res and old['attachment_maps']==attachments
    potential=[*res,*(d['pair'] for a in attachments for d in a['incident'])];adj={v:set() for v in V}
    for e in potential:
        for v in e:adj[v].update(set(e)-{v})
    bags=sorted(B for C in parts(set(V),adj) for B in split(C,adj));nb,tree,roots,valid=topology(bags);assert valid and len(roots)==1 and roots[0]==old['root_bag'] and [list(B) for B in bags]==old['bags'] and nb=={int(v):ids for v,ids in old['articulation_bags'].items()};owners=[next(i for i,B in enumerate(bags) if set(e)<=set(B)) for e in potential];assert all(sum(set(e)<=set(B) for B in bags)==1 for e in potential)
    say(kind='setup',T=T,vertices=V,full_edges=full,residual_edges=res,attachment_maps=attachments,bags=bags,articulation_bags={str(v):ids for v,ids in nb.items()},roots=roots,potential_constraint_owners=owners,incidence_nodes=len(tree),incidence_edges=sum(map(len,tree.values()))//2)
    families={};stats=Counter();candidate_refs=0
    def family(E):
        if E in families:return families[E]
        m=len(E);degree=Counter(v for e in E for v in e);Q=sorted(v for v,d in degree.items() if d>=3);adj=tuple(sum(1<<j for j,f in enumerate(E) if i!=j and set(e)&set(f)) for i,e in enumerate(E));rows=[]
        for s in range(1<<len(Q)):
            F={v for j,v in enumerate(Q) if s>>j&1};B=[i for i,e in enumerate(E) if set(e)&F];M=matching(adj,((1<<m)-1)^sum(1<<i for i in B));value=len(F)+m-len(B)-len(M);C=set(F);hit=set(B)
            for i,j in M:C.add(min(set(E[i])&set(E[j])));hit|={i,j}
            for i,e in enumerate(E):
                if i not in hit:C.add(min(e))
            assert len(C)<=value and all(set(e)&C for e in E);rows.append(dict(F=sorted(F),B=B,matching=M,value=value,cover=sorted(C)))
        best=min(rows,key=lambda r:(r['value'],r['F'],r['cover']));assert len(best['cover'])==best['value'];f=dict(kind='family',fid=len(families),E=E,Q=Q,candidates=rows,value=best['value'],cover=best['cover']);families[E]=f;say(**f);return f
    catalog=[]
    for i,B in enumerate(bags):
        boundary=[v for v in B if v in nb];localres=[e for e in res if set(e)<=set(B)];demands={a['center']:[d['pair'] for d in a['incident'] if set(d['pair'])<=set(B)] for a in attachments};demands={t:es for t,es in demands.items() if es};support=sorted(demands);profiles=[];saved={(r['activation'],r['boundary']):r for r in oldbags[i]['profiles']}
        for a in range(1<<len(support)):
            E=[*localres,*(e for j,t in enumerate(support) if a>>j&1 for e in demands[t])]
            for b in range(1<<len(boundary)):
                R={v for j,v in enumerate(boundary) if b>>j&1};A=set(boundary)-R;hits=[j for j,e in enumerate(E) if set(e)&R];K=clean(set(e)-A for j,e in enumerate(E) if j not in hits);index={e:j for j,e in enumerate(K)};mapping=[-1 if j in hits else index[tuple(sorted(set(e)-A))] for j,e in enumerate(E)];empty=[j for j,e in enumerate(E) if j not in hits and not set(e)-A];f=None if empty else family(K);value=None if f is None else len(R)+f['value'];C=None if f is None else sorted(R|set(f['cover']));assert value==saved[a,b]['value']
                if C is not None:assert len(C)==value and set(C)<=set(B) and set(C)&set(boundary)==R and all(set(e)&set(C) for e in E)
                row=dict(activation=a,boundary=b,value=value,cover=C,fid=None if f is None else f['fid'],original_map=mapping,empty_origins=empty);profiles.append(row);stats['local_profiles']+=1;stats['local_infeasible']+=value is None
                if f is not None:candidate_refs+=len(f['candidates'])
        record=dict(kind='bag',id=i,vertices=B,boundary=boundary,support=support,residual_edges=localres,demands={str(t):es for t,es in demands.items()},profiles=profiles);say(**record);record['lut']={(r['activation'],r['boundary']):r for r in profiles};catalog.append(record)
    message_states=0;hist=Counter();signatures=set()
    for s in range(512):
        S={t for j,t in enumerate(T) if s>>j&1};activations=[sum(1<<j for j,t in enumerate(B['support']) if t in S) for B in catalog];result,bmsg,vmsg=solve(catalog,nb,roots,activations);assert result is not None;tau,C,chosen=result;prior=oldcases[s];active=[*res,*(d['pair'] for a in attachments if a['center'] in S for d in a['incident'])];assert tau==len(C)==prior['source_tau'] and all(set(e)&set(C) for e in active);fullcover=sorted(set(C)|(set(T)-S));assert len(fullcover)==tau+9-len(S) and all(set(e)&set(fullcover) for e in full);masks=dict(chosen);states={str(v):int(v in C) for v in nb};assert len(masks)==46 and all(((masks[i]>>catalog[i]['boundary'].index(v))&1)==states[str(v)] for v in nb for i in nb[v]);charge=sum((len(nb[v])-1)*states[str(v)] for v in nb);assert sum(catalog[i]['lut'][activations[i],masks[i]]['value'] for i in range(46))-charge==tau
        root=roots[0];messages={str(v):[None if vmsg(v,root,b) is None else vmsg(v,root,b)[0] for b in (0,1)] for v in catalog[root]['boundary']};rootvals=[]
        for b in range(1<<len(catalog[root]['boundary'])):
            row=catalog[root]['lut'][activations[root],b];terms=[messages[str(v)][(b>>j)&1] for j,v in enumerate(catalog[root]['boundary'])];rootvals.append(None if row['value'] is None or any(x is None for x in terms) else row['value']+sum(terms))
        assert rootvals==prior['root_values'] and messages==prior['incoming_messages'] and min(v for v in rootvals if v is not None)==tau;signatures.add(json.dumps([activations[root],messages],sort_keys=True));hist[tau-26]+=1;message_states+=bmsg.cache_info().currsize+vmsg.cache_info().currsize;say(kind='case',bits=s,tau=tau,extra=tau-26,credit=len(S)-(tau-26),bag_activations=activations,bag_boundary_masks=[masks[i] for i in range(46)],articulation_states=states,shared_charge=charge,residual_cover=C,full_cover=fullcover,incoming_messages=messages,root_values=rootvals)
    controls=[('shared-charge',[[0,1],[0,2]],[[[0,1]],[[0,2]]],{},1),('shared-banned',[[0,1],[0,2]],[[[0,1]],[[0,2]]],{0:0},2),('infeasible-singleton',[[0],[0,1]],[[[0]],[]],{0:0},None),('empty-edge',[[0]],[[[]]],{},None),('disconnected-isolate',[[0,1],[0,2],[3]],[[[0,1]],[[0,2]],[]],{},1),('empty-family',[[0],[1]],[[],[]],{},0)]
    for name,CB,CE,fixed,expected in controls:
        cn,ct,cr,cv=topology(CB);assert cv;cat=[]
        for i,B in enumerate(CB):
            boundary=[v for v in B if v in cn];lut={}
            for b in range(1<<len(boundary)):
                wanted={v for j,v in enumerate(boundary) if b>>j&1};options=[]
                for mask in range(1<<len(B)):
                    C={v for j,v in enumerate(B) if mask>>j&1}
                    if C&set(boundary)==wanted and all(set(e)&C for e in CE[i]):options.append((len(C),sorted(C)))
                best=min(options) if options else None;lut[0,b]=dict(value=None if best is None else best[0],cover=None if best is None else best[1])
            cat.append(dict(boundary=boundary,lut=lut))
        result,_,_=solve(cat,cn,cr,[0]*len(CB),fixed);value=None if result is None else result[0];assert value==expected;say(kind='control',name=name,bags=CB,edges=CE,fixed={str(v):x for v,x in fixed.items()},value=value,cover=None if result is None else result[1],tree_valid=cv)
    cb=[[0,1],[1,2],[0,2]];_,_,_,valid=topology(cb);assert not valid;say(kind='control',name='cyclic-triangle',bags=cb,edges=[[[0,1]],[[1,2]],[[0,2]]],fixed={},tree_valid=False,value=2,cover=[0,1],uncorrected_scalar_sum=3)
    assert stats=={'local_profiles':4338,'local_infeasible':536} and hist=={0:72,1:80,2:160,3:120,4:56,5:20,6:4};say(kind='summary',counts=dict(stats),bags=46,articulations=37,global_patterns=512,root_boundary_values=512*256,root_response_signatures=len(signatures),extra_histogram=dict(hist),canonical_families=len(families),unique_candidates=sum(len(f['candidates']) for f in families.values()),candidate_references=candidate_refs,matching_vertex_states=matching.cache_info().currsize,tree_message_states=message_states,controls=7,full_tau=31,base_tau=26,maximumT=9,W=2821,full_ledger=5642,scope='exact envelope-certified one-saved-T forest gluing;not universal recovery/density/assigned-seat execution')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_envelope_tree_gluing_io.py'))['run'](SELF,emit,{},'certificates')
