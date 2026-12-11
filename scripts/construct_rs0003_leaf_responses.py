#!/usr/bin/env python3
"""Complete maximum-domain response audit by direct cover branching."""
from pathlib import Path
from functools import cache
from collections import Counter
from itertools import product
import json,runpy
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/construct_rs0003_leaf_responses.py'
def mask(vs):return sum(1<<v for v in set(vs))
def say(**r):print(json.dumps(r,sort_keys=True))
def parts(vertices,edges):
    out=[];remain=set(vertices)
    while remain:
        vs={min(remain)};old=set()
        while old!=vs:old=vs.copy();vs|=set().union(*(set(e) for e in edges if set(e)&vs))
        remain-=vs;out.append(sorted(vs))
    return out
@cache
def cover(es):
    if not es:return 0
    return min(((1<<v)|cover(tuple(f for f in es if not f&(1<<v))) for v in range(101) if es[0]>>v&1),key=lambda x:(x.bit_count(),x))
@cache
def maxima(adj):
    @cache
    def rec(s):
        if not s:return 0,(0,)
        b=s&-s;v=b.bit_length()-1;rest=s^b;a,aa=rec(rest);c,cc=rec(rest&~adj[v]);c+=1;cc=tuple(x|b for x in cc)
        return (a,aa) if a>c else (c,cc) if c>a else (a,tuple(sorted(aa+cc)))
    return rec((1<<len(adj))-1)
def emit():
    leaf=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-leaf-coupling/certificates.jsonl').read_bytes().splitlines()][1:-1]
    old=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-all-maximum/certificates.jsonl').read_bytes().splitlines()]
    source=[r for r in old if r['kind']=='case'];oldcat=[r for r in old if r['kind']=='component'];catalog=[];ids={};cases=[]
    def register(vs,es):
        key=(tuple(vs),tuple(sorted(map(mask,es))))
        if key not in ids:
            c=cover(key[1]);tau=c.bit_count();n,m=len(vs),len(es);idx=len(catalog);ids[key]=idx
            catalog.append(dict(kind='component',id=idx,vertices=vs,edges=es,tau=tau,cover=[v for v in vs if c>>v&1],W=88*n+53*m-300*tau,L=600*tau-123*n-159*m))
        return ids[key]
    transitions=Counter();profiles=Counter();taus=Counter();spectra=Counter();isohist=Counter();newtypes=Counter();response_real=Counter();witness={};occ=0;total=real=0
    for a,b in zip(leaf,source):
        i=a['index'];assert i==b['index'] and a['injection']==b['injection'];es=a['original_edges'];degree=Counter(v for e in es for v in e)
        d3=sorted(v for v,d in degree.items() if d==3);assert d3==a['degree3'] and degree[53]==degree[55]==1
        full=es+[[53,55,100]];assert len(es)==60 and len(full)==61 and all(set(e)&set(a['C']) for e in full) and len(a['C'])==31
        assert sorted(v for v,d in Counter(v for e in full for v in e).items() if d==3)==d3
        conflict=[sorted(set(e)&set(d3)) for e in es];locals=[]
        for vs,prior in zip(parts(d3,[e for e in conflict if e]),b['local_components']):
            adj=tuple(mask(j for j,w in enumerate(vs) if w!=v and any(v in e and w in e for e in es)) for v in vs);alpha,ss=maxima(adj)
            local=dict(vertices=vs,alpha=alpha,maxima=[[v for j,v in enumerate(vs) if s>>j&1] for s in sorted(ss)]);assert local==prior;locals.append(local)
        assert len(locals)==len(b['local_components'])==2 and sum(x['alpha'] for x in locals)==9
        assert [sorted(sum(q,[])) for q in product(*(x['maxima'] for x in locals))]==[c['T'] for c in b['choices']]
        choices=[];values=set()
        for j,c in enumerate(b['choices']):
            T=set(c['T']);oe=[e for e in es if not set(e)&T];ne=oe+[[53,55,100]]
            assert len(T)==9 and all(len(set(e)&T)<=1 for e in full) and len(oe)==33 and max(Counter(v for e in ne for v in e).values())<=2
            oldids=[register(vs,[e for e in oe if set(e)<=set(vs)]) for vs in parts(set(range(100))-T,oe)]
            newids=[register(vs,[e for e in ne if set(e)<=set(vs)]) for vs in parts(set(range(101))-T,ne)]
            assert [(catalog[x]['vertices'],tuple(sorted(map(mask,catalog[x]['edges'])))) for x in oldids]==[(oldcat[x]['vertices'],tuple(sorted(map(mask,oldcat[x]['edges'])))) for x in c['components']]
            ot=sum(catalog[x]['tau'] for x in oldids);nt=sum(catalog[x]['tau'] for x in newids);assert ot==c['values'][0]
            eprofile=[];fc=[];leafids=[]
            for v in (53,55):
                idx=next(x for x in oldids if v in catalog[x]['vertices']);q=catalog[idx];mm=tuple(sorted(map(mask,q['edges'])))
                assert sum(v in e for e in q['edges'])==1
                cm=(1<<v)|cover(tuple(e for e in mm if not e&(1<<v)));eprofile.append(cm.bit_count()-q['tau']);fc.append([w for w in q['vertices'] if cm>>w&1]);leafids.append(idx)
            delta=nt-ot;assert delta==min(1,*eprofile)
            D=sorted(T-set(a['C']));routes=[[min(set(e)&set(a['C'])) for e in full if v in e] for v in D];asks=set(v for q in routes for v in q)
            costs=[];iso=gamma=loss=nonpos=icost=positive=0
            for idx in newids:
                q=catalog[idx];mm=tuple(sorted(map(mask,q['edges'])));take=mask(asks&set(q['vertices']));extra=take.bit_count()+cover(tuple(e for e in mm if not e&take)).bit_count()-q['tau'];costs.append(extra)
                iso+=not q['edges'];gamma+=2*q['W'];loss+=q['L'];positive+=q['L']>0
                if q['L']<=0:nonpos+=extra
                if not q['edges']:icost+=extra
            k=nt-22;assert len(D)-sum(costs)==k and gamma-954+600*k==5642 and loss==3074-gamma
            assert gamma-sum(2*catalog[x]['W'] for x in oldids)==282-600*delta
            newidx=next(x for x in newids if 100 in catalog[x]['vertices']);q=catalog[newidx];newtypes[len(q['vertices']),len(q['edges']),q['tau']]+=1
            vals=[ot,nt,k,delta,iso,gamma,loss,len(D),sum(costs),positive,nonpos,icost]
            choices.append(dict(T=c['T'],old_components=oldids,new_components=newids,leaf_components=leafids,forced_leaf_covers=fc,endpoint_extras=eprofile,component_route_extras=costs,values=vals))
            transitions[ot,nt]+=1;profiles[tuple(eprofile)]+=1;taus[nt]+=1;isohist[iso]+=1;values.add(nt);total+=1;occ+=len(newids)
            realized=a['source_chart'] is not None;response_real[realized,delta]+=1
            if realized:real+=1
            witness.setdefault(str((delta,tuple(eprofile))),[i,j,c['T'],ot,nt])
        assert choices[b['canonical_index']]['T']==a['T'] and choices[b['canonical_index']]['values'][1:3]==[26,4]
        assert values=={c['values'][0] for c in b['choices']};spectra[str(sorted(values))]+=1
        cases.append(dict(kind='case',index=i,injection=a['injection'],realized=a['source_chart'] is not None,local_components=locals,canonical_index=b['canonical_index'],choices=choices))
    assert total==10170 and real==9570 and transitions=={(25,25):3264,(25,26):384,(26,26):4776,(26,27):96,(27,27):1458,(28,28):192}
    assert profiles=={(0,0):5148,(0,1):3582,(1,0):960,(1,1):480} and taus=={25:3264,26:5160,27:1554,28:192}
    say(kind='setup',graphs=336,catalog_size=len(catalog),choice_value_fields=['old_tau','new_tau','k','increment','isolates','gamma','L','D_size','extra','positive_L','nonpositive_extra','isolate_extra'])
    for q in catalog:say(**q)
    for q in cases:say(**q)
    say(kind='summary',graphs=336,selections=total,realized_selections=real,graph_only_selections=total-real,catalog_size=len(catalog),new_component_occurrences=occ,
        transitions={str(k):v for k,v in transitions.items()},endpoint_profiles={str(k):v for k,v in profiles.items()},new_tau_histogram=dict(taus),spectra=dict(spectra),isolate_histogram=dict(isohist),
        new_point_component_types={str(k):v for k,v in newtypes.items()},realized_increment_histogram={str(k):v for k,v in response_real.items()},witnesses=witness,
        maximum_component_vertices=max(len(q['vertices']) for q in catalog),maximum_component_edges=max(len(q['edges']) for q in catalog),ledger=5642,t=9,W=2821,
        scope='all maximum responses;known-optimal full cover remains;no unrestricted recovery/density or new geometry')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_leaf_responses_io.py'))['run'](SELF,emit,{},'certificates')
