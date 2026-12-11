#!/usr/bin/env python3
"""Independent subset selection lemmas,component matching,and gadget covers."""
from pathlib import Path
from collections import Counter
from itertools import combinations,product
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_four_port_structure.py';PORTS=(30,31,53,55)
CERT='audits/phase28-rs0003-four-port-structure/certificates.jsonl';CERT_PIN='4b63edc95196143e0c0f67b75f8653aa6dee315090352d5633103ae0589e505f'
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
def matching(es):
    adj=[mask(j for j,f in enumerate(es) if i!=j and set(e)&set(f)) for i,e in enumerate(es)];dp=[0]*(1<<len(es))
    for s in range(1,len(dp)):
        b=s&-s;v=b.bit_length()-1;rest=s^b;best=dp[rest];neighbors=adj[v]&rest
        while neighbors:
            b=neighbors&-neighbors;neighbors^=b;best=max(best,1+dp[rest^b])
        dp[s]=best
    return dp
def emit():
    src=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-root-profiles/certificates.jsonl').read_bytes().splitlines()];pcat=[r for r in src if r['kind']=='component'];pcases=[r for r in src if r['kind']=='case']
    leaf=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-leaf-coupling/certificates.jsonl').read_bytes().splitlines()][1:-1]
    data=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];setup=data[0];cat=data[1:680];cases=data[680:-1];summary=data[-1];base=setup['base_edges']
    assert len(data)==1017 and len(cat)==setup['catalog_size']==679 and len(cases)==len(pcases)==len(leaf)==336 and setup['ports']==list(PORTS)
    attachments={21:[4,7,10],22:[4,8,11],23:[5,7,11],24:[5,8,10],25:[13,16,19],26:[13,17,20],27:[14,16,20],28:[14,17,19]}
    expected=[{3*b,3*b+1,3*b+2} for b in range(7)]+[{0,3,6},{1,9,12},{2,15,18}]
    for center,treepoints in attachments.items():
        for j,v in enumerate(treepoints):expected.append({center,v,29+3*(center-21)+j})
    for j,v in enumerate(v for v in range(29,53) if v not in {29,32,35}):expected.append({v,53+2*j,54+2*j})
    assert list(map(set,base))==expected and len(base)==55
    fixed=[13,14,16,17,19,20,25,26,27,28];remaining=[4,5,8,11,22,23,24,29,32,35];fixedbest=variablebest=0;fixedsets=[];varsets=[]
    for bits in range(1024):
        for vs,which in ((fixed,0),(remaining,1)):
            X={v for j,v in enumerate(vs) if bits>>j&1}
            if not all(len(X&set(e))<=1 for e in base) or (which and len(X&{29,32,35})>2):continue
            score=len(X)
            if which:
                if score>variablebest:variablebest=score;varsets=[]
                if score==variablebest:varsets.append(sorted(X))
            else:
                if score>fixedbest:fixedbest=score;fixedsets=[]
                if score==fixedbest:fixedsets.append(sorted(X))
    assert fixedbest==4 and len(fixedsets)==5 and variablebest==5 and varsets==[[5,8,11,29,32]]
    assert len(setup['selection_atlas'])==128;maxima=[-1]*8;seen=set()
    for q in setup['selection_atlas']:
        X=set(q['tree']);assert X<=set(remaining[:7]) and tuple(q['tree']) not in seen;seen.add(tuple(q['tree']));legal=all(len(X&set(e))<=1 for e in base)
        eligible=[v for v in (29,32,35) if all(len((X|{v})&set(e))<=1 for e in base)];centers=sum(1<<j for j,v in enumerate((22,23,24)) if v in X)
        # Infeasible tree patterns need not have any eligible core extension.
        if legal:assert q['eligible_core']==eligible
        assert q['independent']==legal and q['center_mask']==centers and q['score']==(len(X)+min(2,len(q['eligible_core'])) if legal else None)
        if legal:maxima[centers]=max(maxima[centers],q['score'])
    assert maxima==setup['center_subset_maxima']==[5,3,4,3,4,4,4,4]
    ge=setup['gadget_edges'];gv=setup['gadget_vertices'];assert set(map(frozenset,ge))=={frozenset(e) for e in ((30,53,54),(31,55,56),(21,7,30),(21,10,31),(23,7,36),(36,61,62),(24,10,40),(40,69,70))}
    assert gv==sorted(set().union(*map(set,ge))) and len(gv)==17;pos={v:j for j,v in enumerate(gv)};em=[mask(pos[v] for v in e) for e in ge];best=[18]*16
    for bits in range(1<<17):
        if not all(bits&e for e in em):continue
        for b in range(16):
            take=mask(pos[v] for j,v in enumerate(PORTS) if b>>j&1)
            if bits&take==take:best[b]=min(best[b],bits.bit_count())
    assert setup['gadget_tau']==best[0]==4 and len(setup['gadget_forced'])==16
    for b,(entry,minimum) in enumerate(zip(setup['gadget_forced'],best)):
        force={v for j,v in enumerate(PORTS) if b>>j&1};C=entry['cover'];assert entry['extra']==minimum-4 and len(C)==len(set(C))==minimum and force<=set(C)<=set(gv) and all(set(e)&set(C) for e in ge)
    for q in setup['gadget_packings']:
        force={v for j,v in enumerate(PORTS) if q['force']>>j&1};edges=[set(ge[j]) for j in q['edges']]
        assert all(not(e&force) for e in edges) and all(not(e&f) for e,f in combinations(edges,2)) and len(force)+len(edges)==best[q['force']]
    tables=[];forced=[];keys={};states=0;priorids=set()
    for idx,c in enumerate(cat):
        vs,es=c['vertices'],c['edges'];p=pcat[c['prior_id']];assert c['kind']=='component' and c['id']==idx and c['prior_id'] not in priorids and vs==p['vertices'] and es==p['edges'];priorids.add(c['prior_id'])
        assert all(len(e)==len(set(e))==3 and set(e)<=set(vs) for e in es) and max(Counter(v for e in es for v in e).values(),default=0)<=2 and all(len(set(e)&set(f))<=1 for e,f in combinations(es,2)) and split(vs,es)==[vs]
        dp=matching(es);tables.append(dp);states+=len(dp);tau=len(es)-dp[-1];assert tau==c['tau']==p['tau'] and len(c['forced'])==16;ff=[]
        for b,q in enumerate(c['forced']):
            req={v for j,v in enumerate(PORTS) if b>>j&1 and v in vs};unhit=mask(j for j,e in enumerate(es) if not req&set(e));extra=len(req)+unhit.bit_count()-dp[unhit]-tau
            C=q['cover'];assert q['extra']==extra and len(C)==len(set(C))==tau+extra and req<=set(C)<=set(vs) and all(set(e)&set(C) for e in es);ff.append(extra)
        forced.append(ff);keys[tuple(vs),tuple(sorted(map(mask,es)))]=idx
    spoke=Counter();profiles=Counter();witness={};realwitness={};local_subsets=total=real=both=0;used=set();corevertices={29,32,35,95,96,97,98,99}
    for i,(r,p,a) in enumerate(zip(cases,pcases,leaf)):
        assert r['index']==p['index']==a['index']==i and r['injection']==p['injection']==a['injection'] and r['realized']==p['realized']==(a['source_chart'] is not None)
        es=a['original_edges'];assert list(map(set,es[:55]))==expected;core=es[55:];assert len(core)==5 and set().union(*map(set,core))==corevertices and max(Counter(v for e in core for v in e).values())==2
        degree=Counter(v for e in es for v in e);d3=sorted(v for v,d in degree.items() if d==3);conflict=[sorted(set(e)&set(d3)) for e in es];domains=[]
        blocks=split(d3,[e for e in conflict if e]);assert len(blocks)==len(r['local_maxima'])==2
        for vs,q in zip(blocks,r['local_maxima']):
            assert vs==q['vertices'];pairs=[(j,k) for j,k in combinations(range(len(vs)),2) if any(vs[j] in e and vs[k] in e for e in es)];alpha=0;allbest=[]
            for bits in range(1<<len(vs)):
                if any(bits>>j&1 and bits>>k&1 for j,k in pairs):continue
                n=bits.bit_count()
                if n>alpha:alpha=n;allbest=[]
                if n==alpha:allbest.append([v for j,v in enumerate(vs) if bits>>j&1])
            local_subsets+=1<<len(vs);assert q['alpha']==alpha and q['maxima']==allbest;domains.append(allbest)
        assert sum(q['alpha'] for q in r['local_maxima'])==9 and [sorted(sum(q,[])) for q in product(*domains)]==[q['T'] for q in r['choices']]==[q['T'] for q in p['choices']]
        for j,(q,pq) in enumerate(zip(r['choices'],p['choices'])):
            T=set(q['T']);assert len(T)==9 and T<=set(d3) and all(len(T&set(e))<=1 for e in es) and len(T&set(fixed))<=4 and len(T&corevertices)<=2
            residual=[e for e in es if not T&set(e)];ids=[keys[tuple(vs),tuple(sorted(mask(e) for e in residual if set(e)<=set(vs)))] for vs in split(set(range(100))-T,residual)]
            assert ids==q['components'] and [cat[x]['prior_id'] for x in ids]==pq['old_components'];used.update(ids)
            old=[sum(forced[x][b] for x in ids) for b in range(16)];aa,bb=old[4],old[8];present=set(map(frozenset,residual));pp=int(frozenset((21,7,30)) in present);qq=int(frozenset((21,10,31)) in present)
            assert [pp,qq]==q['spokes'] and q['a']==aa and q['b']==bb
            if not pp:assert aa==0 and old[12]==bb
            if not qq:assert bb==0 and old[12]==aa
            if pp and qq:
                assert T&(set(remaining)|{7,10,21})=={5,8,11,29,32};comp=next(cat[x] for x in ids if 21 in cat[x]['vertices'])
                assert comp['vertices']==gv and set(map(frozenset,comp['edges']))==set(map(frozenset,ge)) and aa==bb==old[12]==1;both+=1
            assert old==q['old_four_port']==pq['old_four_port']==[0,0,0,0,aa,1,aa,1,bb,bb,1,1,max(aa,bb),1+bb,1+aa,2]
            tau=sum(cat[x]['tau'] for x in ids);assert q['old_tau']==tau==pq['values'][0] and q['inherited_new_tau']==pq['values'][1]
            nt=q['inherited_new_tau'];delta=nt-tau;new=[0,bb-delta,aa-delta,1-delta];assert delta==min(1,aa,bb) and new==pq['new_roots'] and q['inherited_full_ledger']==(19796-600*nt)-954+600*(nt-22)==5642
            key=str((pp,qq,aa,bb));spoke[key]+=1;profiles[str(tuple(new))]+=1;point=[i,j,q['T']];witness.setdefault(key,point)
            if r['realized']:real+=1;realwitness.setdefault(key,point)
            total+=1
    assert used==set(range(679)) and states==112168 and local_subsets==2580480 and total==10170 and real==9570 and both==480
    assert summary['spoke_states']==spoke and summary['new_root_profiles']==profiles and summary['witnesses']==witness and summary['realized_witnesses']==realwitness
    for key,v in {'graphs':336,'selections':total,'realized_selections':real,'graph_only_selections':total-real,'catalog_size':679,'local_forced_entries':10864,'old_four_port_checks':162720,'both_spokes_closed_components':480,'ledger':5642,'t':9}.items():assert summary[key]==v,key
    say(kind='summary',graphs=336,selections=total,independent_matching_states=states,local_forced_entries=10864,old_four_port_checks=162720,source_local_independent_subsets=local_subsets,
        structural_lemma_subsets=2048,gadget_cover_subsets=131072,spoke_states=dict(spoke),new_root_profiles=dict(profiles),both_spokes_closed_components=both,inherited_full_ledger=5642,
        scope='conditional literal-template structural proof,actual old forced minima;no unrestricted recovery/density or new geometry')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_four_port_structure_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
