#!/usr/bin/env python3
"""Independent local power sets and complete residual dual matching DP."""
from pathlib import Path
from collections import Counter
from itertools import combinations,product
import json,runpy
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/verify_rs0003_leaf_responses.py'
CERT='audits/phase28-rs0003-leaf-responses/certificates.jsonl'
CERT_PIN='439b15a3b7eaa088fb5aeec5412752a9ee855a0f2670787c1f16601ef5275baf'
def mask(vs):return sum(1<<v for v in set(vs))
def say(**r):print(json.dumps(r,sort_keys=True))
def split(vertices,edges):
    neighbors={v:set() for v in vertices}
    for e in edges:
        for v in e:neighbors[v].update(e)
    remain=set(vertices);out=[]
    while remain:
        todo=[min(remain)];part=set()
        while todo:
            v=todo.pop()
            if v in part:continue
            part.add(v);todo.extend(neighbors[v]-part)
        remain-=part;out.append(sorted(part))
    return out
def matching_table(edges):
    adjacency=[mask(j for j,f in enumerate(edges) if j!=i and set(e)&set(f)) for i,e in enumerate(edges)];dp=[0]*(1<<len(edges))
    for s in range(1,len(dp)):
        b=s&-s;i=b.bit_length()-1;rest=s^b;best=dp[rest];neighbors=adjacency[i]&rest
        while neighbors:
            c=neighbors&-neighbors;neighbors^=c;best=max(best,1+dp[rest^c])
        dp[s]=best
    return dp
def emit():
    leaf=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-leaf-coupling/certificates.jsonl').read_bytes().splitlines()][1:-1]
    source=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-all-maximum/certificates.jsonl').read_bytes().splitlines()]
    oldcases=[r for r in source if r['kind']=='case'];oldcat=[r for r in source if r['kind']=='component']
    data=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];setup=data[0];size=setup['catalog_size'];cat=data[1:size+1];cases=data[size+1:-1];summary=data[-1]
    assert len(cases)==len(leaf)==len(oldcases)==336 and setup['graphs']==336
    assert setup['choice_value_fields']==['old_tau','new_tau','k','increment','isolates','gamma','L','D_size','extra','positive_L','nonpositive_extra','isolate_extra']
    tables=[];keys={};states=0
    for idx,c in enumerate(cat):
        vs,es=c['vertices'],c['edges'];assert c['kind']=='component' and c['id']==idx and vs==sorted(set(vs)) and set(vs)<=set(range(101))
        assert all(len(e)==len(set(e))==3 and set(e)<=set(vs) for e in es) and all(len(set(a)&set(b))<=1 for a,b in combinations(es,2))
        assert max(Counter(v for e in es for v in e).values(),default=0)<=2 and split(vs,es)==[vs]
        if not es:assert len(vs)==1
        key=(tuple(vs),tuple(sorted(map(mask,es))));assert key not in keys;keys[key]=idx
        dp=matching_table(es);tables.append(dp);states+=len(dp);tau=len(es)-dp[-1];n,m=len(vs),len(es)
        assert (c['tau'],c['W'],c['L'])==(tau,88*n+53*m-300*tau,600*tau-123*n-159*m)
        C=c['cover'];assert len(C)==len(set(C))==tau and set(C)<=set(vs) and all(set(e)&set(C) for e in es)
    transitions=Counter();profiles=Counter();taus=Counter();spectra=Counter();isohist=Counter();newtypes=Counter();realhist=Counter();witness={}
    total=real=occ=expanded=unexecuted=local_subsets=0;used=set()
    for i,(r,a,b) in enumerate(zip(cases,leaf,oldcases)):
        assert r['kind']=='case' and r['index']==a['index']==b['index']==i and r['injection']==a['injection']==b['injection']
        es=a['original_edges'];full=es+[[53,55,100]];degree=Counter(v for e in es for v in e);after=Counter(v for e in full for v in e)
        assert len(es)==60 and len(full)==len(set(map(frozenset,full)))==61 and all(len(set(e)&set(f))<=1 for e,f in combinations(full,2))
        assert set(after)==set(range(101)) and max(after.values())==3 and after[53]==after[55]==2 and after[100]==1 and degree[53]==degree[55]==1
        d3=sorted(v for v,d in degree.items() if d==3);assert d3==a['degree3']==sorted(v for v,d in after.items() if d==3)
        conflict=[sorted(set(e)&set(d3)) for e in es];blocks=split(d3,[e for e in conflict if e]);assert len(blocks)==len(r['local_components'])==2
        domains=[];alpha=0
        for vs,q in zip(blocks,r['local_components']):
            assert q['vertices']==vs
            pairs=[(j,k) for j,k in combinations(range(len(vs)),2) if any(vs[j] in e and vs[k] in e for e in es)];best=0;maxima=[]
            for bits in range(1<<len(vs)):
                if any(bits>>j&1 and bits>>k&1 for j,k in pairs):continue
                count=bits.bit_count()
                if count>best:best=count;maxima=[]
                if count==best:maxima.append([v for j,v in enumerate(vs) if bits>>j&1])
            local_subsets+=1<<len(vs);assert (q['alpha'],q['maxima'])==(best,maxima);domains.append(maxima);alpha+=best
        assert alpha==9 and r['local_components']==b['local_components']
        expected=[sorted(sum(q,[])) for q in product(*domains)];assert expected==[q['T'] for q in r['choices']]==[q['T'] for q in b['choices']]
        C=set(a['C']);assert len(C)==31 and all(C&set(e) for e in full);values=set()
        assert r['realized']==(a['source_chart'] is not None)
        for j,(q,prior) in enumerate(zip(r['choices'],b['choices'])):
            T=set(q['T']);assert len(T)==9 and T<=set(d3) and all(len(set(e)&T)<=1 for e in full)
            oe=[e for e in es if not set(e)&T];ne=[e for e in full if not set(e)&T];assert len(oe)==33 and len(ne)==34 and [53,55,100] in ne
            computed=[]
            for vertices,edges,field in ((set(range(100))-T,oe,'old_components'),(set(range(101))-T,ne,'new_components')):
                ids=[keys[tuple(vs),tuple(sorted(mask(e) for e in edges if set(e)<=set(vs)))] for vs in split(vertices,edges)]
                assert ids==q[field];used.update(ids);computed.append(sum(cat[x]['tau'] for x in ids))
            oldids,newids=q['old_components'],q['new_components'];ot,nt=computed;assert ot==prior['values'][0]
            assert [(cat[x]['vertices'],tuple(sorted(map(mask,cat[x]['edges'])))) for x in oldids]==[(oldcat[x]['vertices'],tuple(sorted(map(mask,oldcat[x]['edges'])))) for x in prior['components']]
            eprofile=[]
            for v,idx,forced in zip((53,55),q['leaf_components'],q['forced_leaf_covers']):
                assert idx in oldids and v in cat[idx]['vertices'];c=cat[idx];hit=[k for k,e in enumerate(c['edges']) if v in e];assert len(hit)==1
                dp=tables[idx];extra=dp[-1]-dp[((1<<len(c['edges']))-1)^(1<<hit[0])];eprofile.append(extra)
                assert v in forced and len(forced)==len(set(forced))==c['tau']+extra and set(forced)<=set(c['vertices']) and all(set(e)&set(forced) for e in c['edges'])
            delta=nt-ot;assert eprofile==q['endpoint_extras'] and delta==min(1,*eprofile)
            D=sorted(T-C);asks=set(min(set(e)&C) for v in D for e in full if v in e);costs=[];iso=gamma=loss=nonpos=icost=positive=0
            for idx in newids:
                c=cat[idx];req=asks&set(c['vertices']);unhit=mask(k for k,e in enumerate(c['edges']) if not req&set(e));extra=len(req)+unhit.bit_count()-tables[idx][unhit]-c['tau']
                assert extra>=0;costs.append(extra);iso+=not c['edges'];gamma+=2*c['W'];loss+=c['L'];positive+=c['L']>0
                if c['L']<=0:nonpos+=extra
                if not c['edges']:icost+=extra
                occ+=1;expanded+=len(tables[idx]);unexecuted+=1<<len(c['vertices'])
            k=nt-22;assert costs==q['component_route_extras'] and q['values']==[ot,nt,k,delta,iso,gamma,loss,len(D),sum(costs),positive,nonpos,icost]
            assert len(D)-sum(costs)==k and gamma-954+600*k==5642 and loss==3074-gamma and gamma-sum(2*cat[x]['W'] for x in oldids)==282-600*delta
            c=next(cat[x] for x in newids if 100 in cat[x]['vertices']);newtypes[len(c['vertices']),len(c['edges']),c['tau']]+=1
            transitions[ot,nt]+=1;profiles[tuple(eprofile)]+=1;taus[nt]+=1;isohist[iso]+=1;values.add(nt);realhist[r['realized'],delta]+=1;total+=1
            if r['realized']:real+=1
            witness.setdefault(str((delta,tuple(eprofile))),[i,j,q['T'],ot,nt])
        assert r['canonical_index']==b['canonical_index'] and r['choices'][r['canonical_index']]['T']==a['T'] and r['choices'][r['canonical_index']]['values'][1:3]==[26,4]
        assert values=={q['values'][0] for q in b['choices']};spectra[str(sorted(values))]+=1
    assert used==set(range(size)) and total==10170 and real==9570 and local_subsets==2580480
    assert transitions=={(25,25):3264,(25,26):384,(26,26):4776,(26,27):96,(27,27):1458,(28,28):192} and profiles=={(0,0):5148,(0,1):3582,(1,0):960,(1,1):480}
    for key,counter in (('transitions',transitions),('endpoint_profiles',profiles),('new_point_component_types',newtypes),('realized_increment_histogram',realhist)):
        assert summary[key]=={str(k):v for k,v in counter.items()}
    for key,counter in (('new_tau_histogram',taus),('isolate_histogram',isohist)):
        assert summary[key]=={str(k):v for k,v in counter.items()}
    for key,value in {'graphs':336,'selections':total,'realized_selections':real,'graph_only_selections':total-real,'catalog_size':size,'new_component_occurrences':occ,
      'maximum_component_vertices':max(len(c['vertices']) for c in cat),'maximum_component_edges':max(len(c['edges']) for c in cat),'ledger':5642,'t':9,'W':2821}.items():assert summary[key]==value,key
    assert summary['spectra']==spectra and summary['witnesses']==witness
    say(kind='summary',graphs=336,selections=total,unchanged=9690,raised=480,catalog_size=size,independent_matching_states=states,expanded_new_matching_states=expanded,
        UNEXECUTED_component_cover_subsets=unexecuted,local_independent_subsets=local_subsets,new_component_occurrences=occ,transitions={str(k):v for k,v in transitions.items()},
        endpoint_profiles={str(k):v for k,v in profiles.items()},new_tau_histogram=dict(taus),spectra=dict(spectra),realized_increment_histogram={str(k):v for k,v in realhist.items()},
        full_ledger=5642,scope='general single-edge identity and complete finite responses;no universal recovery/density or new geometry')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_leaf_responses_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
