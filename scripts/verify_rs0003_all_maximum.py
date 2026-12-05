#!/usr/bin/env python3
"""Independent full local-set enumeration and complete dual matching DP."""
from collections import Counter
from itertools import combinations,product
from pathlib import Path
import json,runpy
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/verify_rs0003_all_maximum.py'
CERT='audits/phase28-rs0003-all-maximum/certificates.jsonl'
CERT_PIN='d405faca04c6f7b16bd70d36669352dc5fc1eef61e018513e92d3ed629fe739f'
def mask(vs):return sum(1<<v for v in set(vs))
def say(**r):print(json.dumps(r,sort_keys=True))
def split(vertices,edges):
    neighbors={v:set() for v in vertices}
    for e in edges:
        for v in e:neighbors[v].update(e)
    remaining=set(vertices);out=[]
    while remaining:
        todo=[min(remaining)];part=set()
        while todo:
            v=todo.pop()
            if v in part:continue
            part.add(v);todo.extend(neighbors[v]-part)
        remaining-=part;out.append(sorted(part))
    return out
def matching_table(edges):
    m=len(edges);adj=[mask(j for j,f in enumerate(edges) if i!=j and set(e)&set(f)) for i,e in enumerate(edges)]
    dp=[0]*(1<<m)
    for s in range(1,len(dp)):
        bit=s&-s;v=bit.bit_length()-1;rest=s^bit;dp[s]=dp[rest];neighbors=adj[v]&rest
        while neighbors:
            b=neighbors&-neighbors;neighbors^=b;dp[s]=max(dp[s],1+dp[rest^b])
    return dp
def emit():
    src=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-core8-exits/certificates.jsonl').read_bytes().splitlines()]
    prior=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-maximum-nine/certificates.jsonl').read_bytes().splitlines()]
    data=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];setup=data[0];size=setup['catalog_size']
    assert setup['kind']=='setup' and setup['cases']==336 and len(data)==size+338
    assert setup['choice_value_fields']==['tau_R','k','isolates','D_size','extra','positive_L_components','nonpositive_extra','isolate_extra']
    catalog=data[1:1+size];cases=data[1+size:-1];summary=data[-1]
    tables=[];keys={};catalog_states=0
    for i,c in enumerate(catalog):
        assert c['kind']=='component' and c['id']==i
        vs=c['vertices'];edges=c['edges'];assert vs==sorted(set(vs)) and set(vs)<=set(range(100))
        assert len(vs)<=27 and len(edges)<=13 and all(len(e)==len(set(e))==3 and set(e)<=set(vs) for e in edges)
        if edges:assert set().union(*map(set,edges))==set(vs) and max(Counter(v for e in edges for v in e).values())<=2
        else:assert len(vs)==1
        assert split(vs,edges)==[vs]
        key=(tuple(vs),tuple(sorted(map(mask,edges))));assert key not in keys;keys[key]=i
        dp=matching_table(edges);tables.append(dp);catalog_states+=len(dp)
        tau=len(edges)-dp[-1];n,m=len(vs),len(edges);W=88*n+53*m-300*tau;L=600*tau-123*n-159*m
        cover=c['cover'];assert len(set(cover))==len(cover)==tau and set(cover)<=set(vs) and all(set(e)&set(cover) for e in edges)
        assert (c['tau'],c['W'],c['L'])==(tau,W,L)
    used=set();total=occurrences=expanded_vertices=expanded_dual=real=local_subsets=0
    types=Counter();taus=Counter();isolates=Counter();spectra=Counter();counts=Counter();realtaus=Counter();localhist=Counter()
    for i,(r,s) in enumerate(zip(cases,src[1:-1])):
        assert r['kind']=='case' and r['index']==s['index']==i and r['injection']==s['injection']
        assert r['realized']==(s['chosen_chart'] is not None)
        edges=src[0]['base_edges']+s['core_edges'];degree=Counter(v for e in edges for v in e)
        assert len(edges)==60 and len(set(map(frozenset,edges)))==60 and set(degree)==set(range(100)) and max(degree.values())==3
        assert all(len(set(a)&set(b))<=1 for a,b in combinations(edges,2))
        d3=sorted(v for v,d in degree.items() if d==3);conflict=[sorted(set(e)&set(d3)) for e in edges]
        domains=[]
        conflict_parts=split(d3,[e for e in conflict if e]);assert len(conflict_parts)==len(r['local_components'])==2
        for vs,local in zip(conflict_parts,r['local_components']):
            assert local['vertices']==vs
            conflict_pairs=[(a,b) for a,b in combinations(range(len(vs)),2) if any(vs[a] in e and vs[b] in e for e in edges)]
            maximum=0;all_best=[]
            # Exhaustive local power set, independent of producer recursion.
            for bits in range(1<<len(vs)):
                if any(bits&(1<<a) and bits&(1<<b) for a,b in conflict_pairs):continue
                n=bits.bit_count()
                if n>maximum:maximum=n;all_best=[]
                if n==maximum:all_best.append([v for j,v in enumerate(vs) if bits>>j&1])
            local_subsets+=1<<len(vs)
            assert local['alpha']==maximum and local['maxima']==all_best
            domains.append(all_best);localhist[len(vs),maximum,len(all_best)]+=1
        assert len(domains)==len(r['local_components'])==2 and sum(l['alpha'] for l in r['local_components'])==9
        assert len(r['choices'])==len(domains[0])*len(domains[1])
        C=set(s['cover_H']);assert len(C)==31 and all(set(e)&C for e in edges)
        # Separate full optimum31 lower bound, valid for every new T.
        oldR=[e for e in edges if not set(e)&set(range(21,29))];tree=[e for e in oldR if set(e)<=set(range(21))]
        singles=src[0]['singleton_edges'];core=s['core_edges']
        assert set(map(frozenset,oldR))==set(map(frozenset,tree+singles+core))
        assert all(frozenset((3*b,3*b+1,3*b+2)) in set(map(frozenset,tree)) for b in range(7))
        pieces=[set(range(21)),set(s['core_map'])]+list(map(set,singles))
        assert len(singles)==21 and all(a.isdisjoint(b) for a,b in combinations(pieces,2))
        assert len(core)==5 and max(Counter(v for e in core for v in e).values())==2
        seen=set();case_tau=set()
        for (a,b),choice in zip(product(*domains),r['choices']):
            T=sorted(a+b);ts=set(T);assert choice['T']==T and len(ts)==9 and tuple(T) not in seen;seen.add(tuple(T))
            assert all(degree[v]==3 for v in T) and all(len(set(e)&ts)<=1 for e in edges)
            residual=[e for e in edges if not set(e)&ts];assert len(residual)==33 and len(set(range(100))-ts)==91
            assert max(Counter(v for e in residual for v in e).values())<=2
            D=sorted(ts-C);endpoints=[[min(set(e)&C) for e in edges if v in e] for v in D]
            assert choice['endpoints']==endpoints and all(len(q)==3 for q in endpoints)
            requests=set(v for q in endpoints for v in q);partids=[];tauR=iso=gamma=loss=extra=positive=nonpos=icost=0
            for vs in split(set(range(100))-ts,residual):
                es=[e for e in residual if set(e)<=set(vs)];key=(tuple(vs),tuple(sorted(map(mask,es))));idx=keys[key]
                c=catalog[idx];partids.append(idx);used.add(idx);dp=tables[idx];req=requests&set(vs)
                unhit=mask(j for j,e in enumerate(c['edges']) if not set(e)&req)
                e=len(req)+unhit.bit_count()-dp[unhit]-c['tau'];assert e>=0
                n,m=len(vs),len(es);occurrences+=1;expanded_vertices+=1<<n;expanded_dual+=1<<m;types[n,m,c['tau'],c['L']]+=1
                tauR+=c['tau'];iso+=not es;gamma+=2*c['W'];loss+=c['L'];extra+=e;positive+=c['L']>0
                if c['L']<=0:nonpos+=e
                if not es:icost+=e
            k=tauR-22;assert choice['components']==partids
            assert choice['values']==[tauR,k,iso,len(D),extra,positive,nonpos,icost]
            assert len(D)-extra==k and gamma-954+600*k==5360 and loss==53*58-gamma
            assert 2<=iso<=5 and k in (3,4,5,6)
            taus[tauR]+=1;isolates[iso]+=1;case_tau.add(tauR);total+=1
            if r['realized']:real+=1;realtaus[tauR]+=1
        assert tuple(prior[i]['T']) in seen
        assert r['choices'][r['canonical_index']]['T']==prior[i]['T'] and r['choices'][r['canonical_index']]['values'][:2]==[26,4]
        lo=min(range(len(r['choices'])),key=lambda j:(r['choices'][j]['values'][0],r['choices'][j]['T']))
        hi=min(range(len(r['choices'])),key=lambda j:(-r['choices'][j]['values'][0],r['choices'][j]['T']))
        assert (r['minimum_index'],r['maximum_index'])==(lo,hi) and len(case_tau)>1
        spectra[str(sorted(case_tau))]+=1;counts[len(r['choices'])]+=1
    assert used==set(range(size)) and total==10170 and real==9570 and occurrences==255510
    assert (expanded_vertices,expanded_dual,local_subsets)==(39150134352,5970396,2580480)
    assert taus=={25:3648,26:4872,27:1458,28:192} and isolates=={2:3390,3:2460,4:2400,5:1920}
    assert spectra=={'[25, 26, 27]':52,'[25, 26, 27, 28]':170,'[26, 27]':114}
    assert counts=={10:78,15:36,25:32,30:72,40:16,45:58,60:44}
    assert summary['kind']=='summary'
    for key,v in {'graphs':336,'selections':10170,'realized_selections':9570,'graph_only_selections':600,'catalog_size':size,
        'catalog_dual_subsets':catalog_states,'component_occurrences':255510,'max_component_vertices':27,'max_component_edges':13,
        'expanded_vertex_cover_subsets':39150134352,'expanded_dual_matching_subsets':5970396,'ledger':5360,'t':9,'W':2680,'all_positive_residual_selections':0}.items():assert summary[key]==v,key
    for key,counter in (('tau_R_histogram',taus),('isolate_histogram',isolates),('selections_per_graph',counts),('realized_tau_R_histogram',realtaus)):
        assert summary[key]=={str(k):v for k,v in counter.items()}
    assert summary['spectra']==spectra and summary['local_maximum_histogram']=={str(k):v for k,v in localhist.items()}
    assert summary['component_types']=={str(k):v for k,v in types.items()}
    say(kind='summary',graphs=336,all_maximum_selections=total,local_vertex_subsets=local_subsets,catalog_components=size,catalog_matching_states=catalog_states,
        component_occurrences=occurrences,expanded_dual_subsets=expanded_dual,unexecuted_vertex_cover_subsets=expanded_vertices,
        tau_R_histogram=dict(taus),isolate_histogram=dict(isolates),spectra=dict(spectra),realized_selections=real,graph_only_selections=total-real,
        selection_invariance_failed_graphs=336,all_positive_residual_selections=0,full_lifted_ledger=5360,
        scope='finite complete all-maxima audit; known-optimal-cover hypothesis remains; no universal recovery/density')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_all_maximum_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
