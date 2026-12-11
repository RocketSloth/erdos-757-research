#!/usr/bin/env python3
"""Independent complete matching tables and literal one-spoke verification."""
from pathlib import Path
from collections import Counter
from itertools import combinations,permutations,product
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_one_spoke_exposure.py'
CERT='audits/phase28-rs0003-one-spoke-exposure/certificates.jsonl';CERT_PIN='bc46a3b7fa1f13af3e8fa20a896af08cdd09d5c80b1e76a72a4d4599336d5587'
CORE=((0,1,2),(2,3,4),(1,4,5),(3,5,6),(0,6,7));CV={29,32,35,95,96,97,98,99}
PATTERNS={'P-A':(8,10,23,29,32),'P-B':(5,8,10,29,32),'Q-A':(4,7,11,24,35),'Q-B':(5,7,11,29,32),'Q-C':(7,11,24,29,32),'Q-D':(7,11,24,29,35),'Q-E':(7,11,24,32,35),'Q-F':(7,22,24,29,35)}
FIXED=((14,17,20,25),(14,16,19,26),(13,17,19,27),(13,16,20,28),(25,26,27,28));FV=set().union(*map(set,FIXED))
LITERAL={'B':(3,4,5),'G':(0,3,6),'C':(0,1,2),'D':(1,9,12),'H':(2,15,18),'N':(21,4,29),'X':(9,10,11),'Y':(23,11,37),'Z':(37,63,64),'F0':(12,13,14),'F1':(15,16,17),'F2':(18,19,20)}
def mask(vs):return sum(1<<v for v in set(vs))
def say(**r):print(json.dumps(r,sort_keys=True))
def split(vertices,edges):
    adj={v:set() for v in vertices}
    for e in edges:
        for v in e:adj[v].update(e)
    rem=set(vertices);out=[]
    while rem:
        todo=[min(rem)];vs=set()
        while todo:
            v=todo.pop()
            if v in vs:continue
            vs.add(v);todo.extend(adj[v]-vs)
        rem-=vs;out.append(sorted(vs))
    return out
def table(adj):
    dp=[0]*(1<<len(adj))
    for s in range(1,len(dp)):
        b=s&-s;v=b.bit_length()-1;rest=s^b;best=dp[rest];neighbors=adj[v]&rest
        while neighbors:
            b=neighbors&-neighbors;neighbors^=b;best=max(best,1+dp[rest^b])
        dp[s]=best
    return dp
def dual(es):return [mask(j for j,f in enumerate(es) if i!=j and set(e)&set(f)) for i,e in enumerate(es)]
def emit():
    src=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-four-port-structure/certificates.jsonl').read_bytes().splitlines()];source=[r for r in src if r['kind']=='case'];base=src[0]['base_edges']
    leaf=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-leaf-coupling/certificates.jsonl').read_bytes().splitlines()][1:-1]
    data=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];setup=data[0];ext=[r for r in data if r['kind']=='exterior'];comps=[r for r in data if r['kind']=='component'];cases=[r for r in data if r['kind']=='case'];summary=data[-1]
    assert len(cases)==len(source)==len(leaf)==336 and len(ext)==setup['exterior_count']==21 and len(comps)==setup['component_count']==22 and setup['core_model']==list(map(list,CORE))
    assert setup['patterns']=={k:list(v) for k,v in PATTERNS.items()} and setup['fixed_rows']==list(map(list,FIXED))
    generic=setup['generic_variable_vertices'];assert generic==sorted({4,5,7,8,10,11,21,22,23,24,29,32,35});alpha=0;patterns=set()
    for bits in range(8192):
        T={v for j,v in enumerate(generic) if bits>>j&1}
        if len(T&{29,32,35})>2 or any(len(T&set(e))>1 for e in base):continue
        alpha=max(alpha,len(T));p=not T&{21,7};q=not T&{21,10}
        if len(T)==5 and p!=q:patterns.add(tuple(sorted(T)))
    assert alpha==setup['generic_variable_maximum']==5 and patterns==set(PATTERNS.values())
    fixedbest=0;fixedsets=[];fvertices=sorted(FV)
    for bits in range(1024):
        T={v for j,v in enumerate(fvertices) if bits>>j&1}
        if any(len(T&set(e))>1 for e in base):continue
        if len(T)>fixedbest:fixedbest=len(T);fixedsets=[]
        if len(T)==fixedbest:fixedsets.append(tuple(sorted(T)))
    assert fixedbest==4 and set(fixedsets)==set(FIXED)
    d=Counter(v for e in CORE for v in e);pairs=[(u,v) for u,v in permutations(range(8),2) if d[u]==d[v]==2 and all(not {u,v}<=set(e) for e in CORE)]
    assert len(pairs)==16 and setup['ordered_core_pairs']==list(map(list,pairs))
    estate=0;edp=[]
    for i,e in enumerate(ext):
        names=e['names'];triples=e['hyperedges'];assert e['id']==i and names==sorted(set(names)) and len(names)==len(triples);mapping=dict(zip(names,map(tuple,triples)));kind=e['model'];mark=e['mark']
        edges={(names[j],names[k]) for j,k in combinations(range(len(names)),2) if set(triples[j])&set(triples[k])};assert e['edges']==[list(q) for q in sorted(edges)]
        if kind=='PAIR':assert names==[] and mark is None
        elif kind=='CHAIN':
            assert mark=='S0' and set(names)=={'S0','S1','S2','L0','L1','L2'} and edges=={tuple(sorted(q)) for q in [('S0','S1'),('S1','S2'),('S0','L0'),('S1','L1'),('S2','L2')]}
            alternatives=[{'S0':(23,7,36),'S1':(23,11,37),'S2':(22,11,34),'L0':(36,61,62),'L1':(37,63,64),'L2':(34,59,60)},
                {'S0':(24,10,40),'S1':(24,8,39),'S2':(22,8,33),'L0':(40,69,70),'L1':(39,67,68),'L2':(33,57,58)}];assert mapping in alternatives
        else:
            for label,edge in mapping.items():
                if label!='K':assert edge==LITERAL[label]
            if kind.startswith('F-'):
                expected=[('X','Y'),('Y','Z'),('X','D'),('D','C'),('C','G'),('G','B'),('C','H')];assert mark=='X' and set(names)-{'F0','F1','F2'}=={'X','Y','Z','D','C','G','B','H'};high=kind=='F-HIGH'
            else:
                assert kind in ('C-LOW0','C-LOW1','C-HIGH0','C-HIGH1') and mark=='N';expected=[('N','B'),('B','G'),('G','C'),('C','D'),('C','H')];high='HIGH' in kind
                assert ('K' in names)==kind.endswith('1')
                if 'K' in names:assert 29 in mapping['K'];expected.append(('N','K'))
            assert (set(names)&{'F0','F1','F2'})==({'F0','F1','F2'} if high else set())
            if high:expected += [('D','F0'),('H','F1'),('H','F2')]
            assert edges=={tuple(sorted(q)) for q in expected}
        adj=dual(triples);dp=table(adj);edp.append(dp);estate+=len(dp);afterbits=(1<<len(names))-1
        if mark is not None:afterbits^=1<<names.index(mark)
        assert (e['nu'],e['nu_after'])==(dp[-1],dp[afterbits])
        for matching,vc,deleted,minimum in ((e['matching'],e['vertex_cover'],None,e['nu']),(e['after_matching'],e['after_vertex_cover'],mark,e['nu_after'])):
            endpoints=[v for q in matching for v in q];assert len(matching)==len(vc)==minimum and len(endpoints)==len(set(endpoints)) and deleted not in endpoints and deleted not in vc and set(vc)<=set(names)
            assert all(tuple(sorted(q)) in edges for q in matching) and all(set(q)&set(vc) for q in edges if deleted not in q)
    cstate=0;cdp=[]
    for i,c in enumerate(comps):
        vs,es=c['vertices'],c['edges'];u=c['leaf'];assert c['id']==i and vs==sorted(set(vs)) and u in vs and split(vs,es)==[vs] and max(Counter(v for e in es for v in e).values())<=2 and all(len(set(e)&set(f))<=1 for e,f in combinations(es,2))
        dp=table(dual(es));cdp.append(dp);cstate+=len(dp);tau=len(es)-dp[-1];hit=[j for j,e in enumerate(es) if u in e];assert len(hit)==1;unhit=((1<<len(es))-1)^(1<<hit[0]);extra=1+unhit.bit_count()-dp[unhit]-tau
        assert (c['tau'],c['extra'])==(tau,extra)
        for field,minimum,required in (('cover',tau,set()),('forced_cover',tau+extra,{u})):
            C=c[field];assert len(C)==len(set(C))==minimum and required<=set(C)<=set(vs) and all(set(e)&set(C) for e in es)
    hist=Counter();phist=Counter();rowhist=Counter();realhist=Counter();witness={};n=free=total_source=0;usedc=set();usede=set();injections=set()
    for i,(r,p,a) in enumerate(zip(cases,source,leaf)):
        assert r['index']==p['index']==a['index']==i and r['injection']==p['injection']==a['injection'] and r['realized']==p['realized']==(a['source_chart'] is not None)
        inj=tuple(r['injection']);injections.add(inj);mapping=dict(zip(inj,(29,32,35)));mapping.update({v:95+j for j,v in enumerate(v for v in range(8) if v not in inj)})
        es=a['original_edges'];core=es[55:];assert list(map(mask,es[:55]))==list(map(mask,base)) and list(map(mask,core))==[mask(mapping[v] for v in e) for e in CORE]
        assert [sorted(sum(q,[])) for q in product(*(x['maxima'] for x in p['local_maxima']))]==[q['T'] for q in p['choices']]
        expected=[j for j,q in enumerate(p['choices']) if sum(q['spokes'])==1];assert [q['source_choice'] for q in r['choices']]==expected;total_source+=len(p['choices']);degree=Counter(v for e in es for v in e)
        for q in r['choices']:
            j=q['source_choice'];pq=p['choices'][j];T=set(q['T']);name=q['pattern'];fi=q['fixed_index'];side=name[0];u=53 if side=='P' else 55
            assert q['T']==pq['T'] and len(T)==9 and all(degree[v]==3 for v in T) and all(len(T&set(e))<=1 for e in es) and tuple(sorted(T-FV))==PATTERNS[name] and tuple(sorted(T&FV))==FIXED[fi]
            residual=[e for e in es if not T&set(e)];vs=next(vs for vs in split(set(range(100))-T,residual) if u in vs);actual=[e for e in residual if set(e)<=set(vs)];c=comps[q['component']];e=ext[q['exterior']];usedc.add(q['component']);usede.add(q['exterior'])
            assert c['vertices']==vs and set(map(frozenset,c['edges']))==set(map(frozenset,actual)) and c['leaf']==u
            A=(30,53,54) if side=='P' else (31,55,56);P=(21,7,30) if side=='P' else (21,10,31);remaining=set(map(frozenset,actual))-{frozenset(A),frozenset(P)}
            assert set(map(frozenset,actual))==remaining|{frozenset(A),frozenset(P)} and len(actual)==len(remaining)+2 and remaining==set(map(frozenset,e['hyperedges']))
            neighbors=[label for label,edge in zip(e['names'],e['hyperedges']) if set(P)&set(edge)];assert neighbors==([] if e['mark'] is None else [e['mark']])
            K=[edge for edge in core if not T&set(edge)]
            if len(T&CV)==2:assert len(K)==1 and q['core_remaining']==K[0]
            else:assert q['core_remaining']==[]
            if name in ('P-A','Q-A','Q-C','Q-D'):assert e['model']=='PAIR'
            elif name in ('P-B','Q-B'):assert e['model']=='CHAIN'
            elif name=='Q-F':assert e['model']==('F-HIGH' if fi==4 else 'F-LOW')
            else:assert name=='Q-E' and e['model']=='C-'+('HIGH' if fi==4 else 'LOW')+str(int(29 in K[0])) and ('K' not in e['names'] or set(e['hyperedges'][e['names'].index('K')])==set(K[0]))
            pred=1-int(e['mark'] is not None and e['nu']==e['nu_after']);assert pred==q['extra']==c['extra']==pq['a']+pq['b']
            structural=(name=='Q-F' and fi==4) or (name=='Q-E' and fi<4 and 29 not in K[0]);assert structural==(pred==0)
            # The pendant-pair matching identity is checked on the actual full component.
            dp=cdp[q['component']];mu=len(actual)-c['tau'];assert mu==1+e['nu'];aindex=next(k for k,edge in enumerate(c['edges']) if u in edge);withoutA=((1<<len(actual))-1)^(1<<aindex);assert mu-dp[withoutA]==pred
            assert q['inherited_old_tau']==pq['old_tau']==q['inherited_new_tau']==pq['inherited_new_tau'] and q['inherited_full_ledger']==pq['inherited_full_ledger']==5642
            hist[e['model'],pred]+=1;phist[name]+=1;rowhist[name,fi,pred]+=1;realhist[r['realized'],pred]+=1;witness.setdefault(str((e['model'],pred)),[i,j,q['T']]);n+=1;free+=pred==0
    assert injections==set(permutations(range(8),3)) and total_source==setup['source_selections']==10170 and n==4830 and free==288 and usedc==set(range(len(comps))) and usede==set(range(len(ext)))
    assert hist=={('PAIR',1):2910,('CHAIN',1):960,('F-LOW',1):384,('F-HIGH',0):96,('C-LOW0',0):192,('C-LOW1',1):192,('C-HIGH0',1):48,('C-HIGH1',1):48}
    for key,counter in (('models',hist),('fixed_row_states',rowhist),('realized_states',realhist)):
        assert summary[key]=={str(k):v for k,v in counter.items()},key
    assert summary['patterns']==phist and summary['witnesses']==witness
    for key,value in {'graphs':336,'one_spoke_selections':n,'free':288,'costly':4542,'p_only_free':0,'q_only_free':288,'component_count':22,'exterior_count':21,'inherited_full_ledger':5642,'t':9}.items():assert summary[key]==value,key
    say(kind='summary',graphs=336,one_spoke_selections=n,free=288,costly=4542,exterior_catalogs=21,full_component_catalogs=22,exterior_matching_states=estate,component_matching_states=cstate,selection_lemma_subsets=9216,
        fixed_branch_free=96,core_edge_free=192,realized_states={str(k):v for k,v in realhist.items()},models={str(k):v for k,v in hist.items()},inherited_full_ledger=5642,
        scope='general pendant exposure identity and complete conditional template asymmetry proof;no unrestricted recovery/density or new geometry')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_one_spoke_exposure_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
