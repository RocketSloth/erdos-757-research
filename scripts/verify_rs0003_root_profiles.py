#!/usr/bin/env python3
"""Independent complete dual matching and actual forced-root checks."""
from pathlib import Path
from collections import Counter
from itertools import combinations,product
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_root_profiles.py'
CERT='audits/phase28-rs0003-root-profiles/certificates.jsonl';CERT_PIN='46bd259c0da8372941181ca796a161a495abb9b1d53fa73c6b4df003d571d6f7';PORTS=(30,31,53,55)
def mask(vs):return sum(1<<v for v in set(vs))
def say(**r):print(json.dumps(r,sort_keys=True))
def split(vertices,edges):
    adjacency={v:set() for v in vertices}
    for e in edges:
        for v in e:adjacency[v].update(e)
    rem=set(vertices);out=[]
    while rem:
        todo=[min(rem)];vs=set()
        while todo:
            v=todo.pop()
            if v in vs:continue
            vs.add(v);todo.extend(adjacency[v]-vs)
        rem-=vs;out.append(sorted(vs))
    return out
def matchings(edges):
    adj=[mask(j for j,f in enumerate(edges) if i!=j and set(e)&set(f)) for i,e in enumerate(edges)];dp=[0]*(1<<len(edges))
    for s in range(1,len(dp)):
        b=s&-s;v=b.bit_length()-1;rest=s^b;best=dp[rest];neighbors=adj[v]&rest
        while neighbors:
            b=neighbors&-neighbors;neighbors^=b;best=max(best,1+dp[rest^b])
        dp[s]=best
    return dp
def emit():
    src=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-leaf-responses/certificates.jsonl').read_bytes().splitlines()]
    priorcat=[r for r in src if r['kind']=='component'];priorcases=[r for r in src if r['kind']=='case']
    leaf=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-leaf-coupling/certificates.jsonl').read_bytes().splitlines()][1:-1]
    data=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];setup=data[0];cat=data[1:704];cases=data[704:-1];summary=data[-1]
    assert len(cat)==len(priorcat)==setup['catalog_size']==703 and len(cases)==len(leaf)==len(priorcases)==336 and len(data)==1041
    assert setup['ports']==list(PORTS) and setup['root_bits']==[30,31] and setup['local_forced_entries']==11248
    control=setup['graph_only_control'];cp=setup['graph_only_control_ports'];assert cp==[2,7,0,5] and len(control)==2
    assert control[0]['edges']==[[0,1,2],[2,3,4],[5,6,7],[7,8,9]] and control[1]['edges']==control[0]['edges']+[[0,5,10]]
    control_subsets=0
    for n,q in zip((10,11),control):
        assert q['n']==n;es=q['edges'];requests=[{v for j,v in enumerate(cp) if bits>>j&1} for bits in range(16 if n==10 else 4)];best=[n+1]*len(requests);opt=n+1
        for bits in range(1<<n):
            C={v for v in range(n) if bits>>v&1}
            if all(set(e)&C for e in es):
                opt=min(opt,len(C))
                for b,force in enumerate(requests):
                    if force<=C:best[b]=min(best[b],len(C))
        control_subsets+=1<<n;assert q['tau']==opt and len(q['forced'])==len(best)
        for force,minimum,entry in zip(requests,best,q['forced']):
            C=entry['cover'];assert entry['extra']==minimum-opt and len(C)==len(set(C))==minimum and force<=set(C)<=set(range(n)) and all(set(e)&set(C) for e in es)
    oldcontrol=[q['extra'] for q in control[0]['forced']];newcontrol=[q['extra'] for q in control[1]['forced']]
    assert control[0]['tau']==2 and control[1]['tau']==3 and oldcontrol[:4]==newcontrol==[0]*4 and oldcontrol[4]==oldcontrol[8]==oldcontrol[9]==oldcontrol[6]==1 and oldcontrol[12]==2
    tables=[];keys={};forced_tables=[];states=localchecks=0
    for i,(c,p) in enumerate(zip(cat,priorcat)):
        vs,es=c['vertices'],c['edges'];assert c['kind']=='component' and c['id']==i and vs==p['vertices'] and es==p['edges'] and vs==sorted(set(vs))
        assert all(len(e)==len(set(e))==3 and set(e)<=set(vs) for e in es) and all(len(set(e)&set(f))<=1 for e,f in combinations(es,2))
        assert max(Counter(v for e in es for v in e).values(),default=0)<=2 and split(vs,es)==[vs]
        dp=matchings(es);tables.append(dp);states+=len(dp);tau=len(es)-dp[-1];n,m=len(vs),len(es)
        assert (c['tau'],c['W'],c['L'])==(tau,88*n+53*m-300*tau,600*tau-123*n-159*m)
        assert len(c['forced'])==16;row=[]
        for bits,q in enumerate(c['forced']):
            force={v for b,v in enumerate(PORTS) if bits>>b&1 and v in vs};unhit=mask(j for j,e in enumerate(es) if not force&set(e));value=len(force)+unhit.bit_count()-dp[unhit]-tau
            C=q['cover'];assert q['extra']==value and len(C)==len(set(C))==tau+value and force<=set(C)<=set(vs) and all(set(e)&set(C) for e in es)
            row.append(value);localchecks+=1
        forced_tables.append(row);key=(tuple(vs),tuple(sorted(map(mask,es))));assert key not in keys;keys[key]=i
    hist=Counter();oldhist=Counter();leafhist=Counter();fulltypes=Counter();realhist=Counter();defects=Counter();bad=Counter();witness={};realwitness={};used=set();total=real=occ=0
    for i,(r,p,a) in enumerate(zip(cases,priorcases,leaf)):
        assert r['kind']=='case' and r['index']==p['index']==a['index']==i and r['injection']==p['injection']==a['injection'] and r['realized']==p['realized']==(a['source_chart'] is not None)
        es=a['original_edges'];full=es+[[53,55,100]];degree=Counter(v for e in es for v in e);C=set(a['C'])
        assert len(es)==60 and len(full)==61 and len(C)==31 and all(C&set(e) for e in full) and all(degree[v]==2 for v in (30,31)) and all(degree[v]==1 for v in (53,55))
        assert [30,53,54] in es and [31,55,56] in es
        expected=[sorted(sum(q,[])) for q in product(*(x['maxima'] for x in p['local_components']))];assert expected==[q['T'] for q in r['choices']]==[q['T'] for q in p['choices']]
        for j,(q,pq) in enumerate(zip(r['choices'],p['choices'])):
            T=set(q['T']);assert len(T)==9 and all(degree[v]==3 for v in T) and not T&set(PORTS) and all(len(T&set(e))<=1 for e in full)
            oe=[e for e in es if not T&set(e)];ne=[e for e in full if not T&set(e)];assert len(oe)==33 and len(ne)==34 and all(sum(v in e for e in oe)==1 for v in (53,55))
            for vertices,edges,field in ((set(range(100))-T,oe,'old_components'),(set(range(101))-T,ne,'new_components')):
                ids=[keys[tuple(vs),tuple(sorted(mask(e) for e in edges if set(e)<=set(vs)))] for vs in split(vertices,edges)];assert ids==q[field]==pq[field];used.update(ids)
            old=[sum(forced_tables[x][b] for x in q['old_components']) for b in range(16)];new=[sum(forced_tables[x][b] for x in q['new_components']) for b in range(4)]
            ot=sum(cat[x]['tau'] for x in q['old_components']);nt=sum(cat[x]['tau'] for x in q['new_components']);delta=nt-ot;aa,bb=old[4],old[8]
            assert q['old_four_port']==old and q['new_roots']==new and old[:4]==[0]*4 and old[9]==bb and old[6]==aa
            assert old==[0,0,0,0,aa,1,aa,1,bb,bb,1,1,max(aa,bb),1+bb,1+aa,2]
            predicted=[min(1+old[b],old[b|4],old[b|8])-delta for b in range(4)];assert new==predicted==[0,bb-delta,aa-delta,1-delta] and delta==min(1,aa,bb)
            D=T-C;asks=set(min(set(e)&C) for v in D for e in full if v in e);cost=iso=gamma=loss=nonpos=icost=0
            for idx in q['new_components']:
                c=cat[idx];req=asks&set(c['vertices']);unhit=mask(k for k,e in enumerate(c['edges']) if not req&set(e));extra=len(req)+unhit.bit_count()-tables[idx][unhit]-c['tau']
                cost+=extra;iso+=not c['edges'];gamma+=2*c['W'];loss+=c['L'];occ+=1
                if c['L']<=0:nonpos+=extra
                if not c['edges']:icost+=extra
            assert q['values']==[ot,nt,nt-22,delta,iso,gamma,loss,len(D),cost,nonpos,icost] and [ot,nt,nt-22,delta,iso,gamma,loss,len(D),cost]==pq['values'][:9]
            assert len(D)-cost==nt-22 and gamma-954+600*(nt-22)==5642 and loss==3074-gamma and [nonpos,icost]==pq['values'][10:12]
            defect=new[3]-new[1]-new[2];assert defect==q['root_joint_defect'];key=str(tuple(new));hist[key]+=1;oldhist[str(tuple(old[:4]))]+=1;leafhist[str((aa,bb))]+=1;fulltypes[str(tuple(old))]+=1;realhist[str((r['realized'],tuple(new)))]+=1;defects[str(defect)]+=1
            bad['uniform_canonical_choices']+=new!=[old[b]+int(b==3) for b in range(4)];bad['omitted_delta_entries']+=sum(new[b]!=predicted[b]+delta for b in range(4));point=[i,j,q['T'],old,new,delta];witness.setdefault(key,point)
            if r['realized']:real+=1;realwitness.setdefault(key,point)
            total+=1
        assert r['canonical_index']==p['canonical_index'] and r['choices'][r['canonical_index']]['T']==a['T'] and r['choices'][r['canonical_index']]['new_roots']==[0,0,0,1]
    assert used==set(range(703)) and total==10170 and real==9570 and occ==245820 and localchecks==11248 and states==289872 and control_subsets==3072
    assert hist=={'(0, 0, 0, 1)':5148,'(0, 1, 0, 1)':3582,'(0, 0, 1, 1)':960,'(0, 0, 0, 0)':480} and bad=={'uniform_canonical_choices':5022,'omitted_delta_entries':1920}
    for key,counter in (('old_root_profiles',oldhist),('new_root_profiles',hist),('leaf_profiles',leafhist),('old_four_port_types',fulltypes),('realized_profiles',realhist),('joint_defects',defects),('failed_rules',bad)):
        assert summary[key]==counter,key
    assert summary['witnesses']==witness and summary['realized_witnesses']==realwitness
    for key,value in {'graphs':336,'selections':total,'realized_selections':real,'graph_only_selections':total-real,'catalog_size':703,'local_forced_entries':localchecks,'old_four_port_checks':16*total,'new_root_checks':4*total,'new_component_occurrences':occ,'ledger':5642,'t':9,'W':2821}.items():assert summary[key]==value,key
    say(kind='summary',graphs=336,selections=total,independent_matching_states=states,local_forced_entries=localchecks,old_four_port_checks=16*total,new_root_checks=4*total,
        graph_only_control_subsets=control_subsets,new_root_profiles=dict(hist),joint_defects=dict(defects),realized_profiles=dict(realhist),failed_rules=dict(bad),full_ledger=5642,
        scope='general forced update plus conditional local reduction and finite profiles;no universal recovery/density or new geometry')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_root_profiles_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
