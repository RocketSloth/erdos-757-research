#!/usr/bin/env python3
"""Independent component matching, exact boundary patterns and mixed differences."""
from pathlib import Path
from functools import cache
from collections import Counter
from itertools import combinations
import json,runpy
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/verify_rs0003_selection_matrices.py'
CERT='audits/phase28-rs0003-selection-matrices/certificates.jsonl'
CERT_PIN='3fff167da166b0fb09d41066c0964d8005d050ec8ed131da4f6f3a8033a2d482'
Z=(12,15,18);BRIDGES=((1,9,12),(2,15,18))
ROWS=((14,17,20,25),(14,16,19,26),(13,17,19,27),(13,16,20,28),(25,26,27,28))
def mask(vs):return sum(1<<v for v in set(vs))
def say(**r):print(json.dumps(r,sort_keys=True))
def components(vertices,edges):
    neighbors={v:set() for v in vertices}
    for e in edges:
        for v in e:neighbors[v].update(e)
    remaining=set(vertices);out=[]
    while remaining:
        stack=[min(remaining)];part=set()
        while stack:
            v=stack.pop()
            if v in part:continue
            part.add(v);stack.extend(neighbors[v]-part)
        remaining-=part;out.append(part)
    return out
STATS=Counter()
@cache
def dual_minimum(es):
    assert es and all(es) and len(es)<=13
    assert max(Counter(v for e in es for v in range(100) if e>>v&1).values())<=2
    m=len(es);adj=[mask(j for j,f in enumerate(es) if i!=j and e&f) for i,e in enumerate(es)]
    dp=[0]*(1<<m)
    for s in range(1,len(dp)):
        b=s&-s;v=b.bit_length()-1;rest=s^b;value=dp[rest];nb=adj[v]&rest
        while nb:
            w=nb&-nb;nb^=w;value=max(value,1+dp[rest^w])
        dp[s]=value
    STATS['tables']+=1;STATS['states']+=len(dp)
    return m-dp[-1]
def minimum(edges):
    if not edges:return 0
    vertices=set().union(*map(set,edges));answer=0
    for vs in components(vertices,edges):answer+=dual_minimum(tuple(sorted(mask(e) for e in edges if set(e)<=vs)))
    return answer
def check_profiles(edges,records):
    assert len(records)==8;values=[]
    for s,q in enumerate(records):
        take={v for i,v in enumerate(Z) if s>>i&1};ban=set(Z)-take
        rem=[set(e)-ban for e in edges if not set(e)&take];assert all(rem)
        value=len(take)+minimum(rem);C=set(q['cover'])
        assert q['size']==value==len(C)==len(q['cover']) and C&set(Z)==take and all(C&set(e) for e in edges)
        values.append(value)
    return values
def emit():
    source=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-core8-exits/certificates.jsonl').read_bytes().splitlines()]
    old=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-all-maximum/certificates.jsonl').read_bytes().splitlines()]
    size=old[0]['catalog_size'];catalog=old[1:1+size];oldcases=old[1+size:-1]
    rows=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];assert len(rows)==338
    setup=rows[0];W=set(setup['W']);assert setup['kind']=='setup' and W==set(range(12,21))|set(range(25,29))|set(range(41,53))|set(range(71,95))
    assert setup['Z']==list(Z) and setup['bridges']==list(map(list,BRIDGES))
    B=setup['B_edges'];assert len(W)==49 and len(B)==27 and all(set(e)<=W for e in B)
    blocks=[{12,13,14},{15,16,17},{18,19,20}];completions=source[0]['singleton_edges']
    completionB=[e for e in completions if set(e)<=W];assert len(completionB)==12 and all(a.isdisjoint(b) for a,b in combinations(map(set,completionB),2))
    assert set(e[0] for e in completionB)==set(range(41,53))
    profiles=[]
    for i,(row,branch) in enumerate(zip(ROWS,setup['branches'])):
        assert branch['T']==list(row) and branch['vertices']==sorted(W-set(row))
        es=[e for e in B if not set(e)&set(row)];assert branch['edges']==es and len(es)==15
        p=check_profiles(es,branch['profiles']);profiles.append(p)
        assert p==[12+s.bit_count() if i<4 else 15 for s in range(8)]
        if i<4:
            assert all(not set(e)&set(Z) for e in es) and all(frozenset(e) in set(map(frozenset,es)) for e in completionB)
            assert set(v for e in es for v in e)==W-set(row)-set(Z)
            assert all(set(e)&set(range(41,53)) for e in es)
        else:
            assert set(map(frozenset,es))==set(map(frozenset,completionB+list(map(list,blocks))))
            assert all(a.isdisjoint(b) for a,b in combinations(map(set,es),2))
    assert len(setup['branches'])==5
    for c in catalog:
        tau=minimum(c['edges']);C=set(c['cover']);n,m=len(c['vertices']),len(c['edges'])
        assert tau==c['tau']==len(C) and C<=set(c['vertices']) and all(set(e)&C for e in c['edges'])
        assert c['W']==88*n+53*m-300*tau and c['L']==600*tau-123*n-159*m
    joint=Counter();mixed=Counter();classes=Counter();cohorts=Counter();columns=entries=0
    keys=('tau','k','isolates','gamma','L','ledger')
    for index,(r,s,previous) in enumerate(zip(rows[1:-1],source[1:-1],oldcases)):
        assert r['kind']=='case' and r['index']==index and r['injection']==s['injection'] and r['realized']==(s['chosen_chart'] is not None)
        edges=source[0]['base_edges']+s['core_edges'];assert [e for e in edges if set(e)<=W]==B
        cut=[e for e in edges if tuple(e) not in BRIDGES];cutparts=components(range(100),cut)
        assert len(cutparts)==2 and W in cutparts and sorted(map(len,cutparts))==[49,51]
        A=[e for e in edges if not set(e)<=W];assert len(A)==33 and set().union(*map(set,A))&W==set(Z)
        assert [tuple(e) for e in A if set(e)&set(Z)]==list(BRIDGES)
        ri=next(i for i,c in enumerate(previous['local_components']) if len(c['vertices'])==10);ci=1-ri
        assert previous['local_components'][ri]['maxima']==list(map(list,ROWS))
        var=previous['local_components'][ci]['maxima'];q=len(var);assert len(r['variable_columns'])==q
        side=[]
        for j,(col,record) in enumerate(zip(var,r['variable_columns'])):
            assert record['T']==col and len(col)==5 and not set(col)&W and not set(col)&set(v for e in BRIDGES for v in e)
            ae=[e for e in A if not set(e)&set(col)];qe=[e for e in ae if tuple(e) not in BRIDGES]
            av=((set(range(100))-W)|set(Z))-set(col)
            assert record['vertices']==sorted(av) and len(av)==49 and record['A_edges']==ae and record['Q_edges']==qe and len(ae)==18 and len(qe)==16
            a,b=minimum(ae),minimum(qe);p=check_profiles(ae,record['A_profiles']);d=a-b
            assert (record['a'],record['q'],record['d'])==(a,b,d) and d in (0,1,2)
            assert a==min(p) and b==min(v-s.bit_count() for s,v in enumerate(p))
            if j==0:assert d==2
            side.append((a,b,d,p));joint[a,b,d]+=1;columns+=1
        matrices={k:[[None]*q for i in range(5)] for k in keys}
        for choice in previous['choices']:
            T=set(choice['T']);i=next(i for i,row in enumerate(ROWS) if set(row)<=T);j=next(j for j,col in enumerate(var) if set(col)<=T)
            residual=[e for e in edges if not set(e)&T];vertices=set(range(100))-T
            cs=[catalog[k] for k in choice['components']];parts=[set(c['vertices']) for c in cs]
            assert all(a.isdisjoint(b) for a,b in combinations(parts,2)) and set().union(*parts)==vertices
            assert set(map(frozenset,residual))==set(frozenset(e) for c in cs for e in c['edges'])
            tau=sum(c['tau'] for c in cs);iso=sum(not c['edges'] for c in cs);a,b,d,p=side[j]
            assert tau==(12+a if i<4 else 15+b)==min(p[s]+profiles[i][s]-s.bit_count() for s in range(8))==choice['values'][0]
            gamma=sum(2*c['W'] for c in cs);loss=sum(c['L'] for c in cs);k=tau-22
            assert gamma==19514-600*tau and loss==600*tau-16440 and gamma-954+600*k==5360
            # No branch-off-boundary point or boundary point is a global isolate.
            degree=Counter(v for e in residual for v in e);assert iso==len(vertices-set(degree)) and not (vertices-set(degree))&W
            for key,value in zip(keys,(tau,k,iso,gamma,loss,5360)):matrices[key][i][j]=value
            entries+=1
        assert r['matrices']==matrices
        deltas={k:[[m[i][j]-m[i][0]-m[0][j]+m[0][0] for j in range(q)] for i in range(5)] for k,m in matrices.items()}
        assert r['mixed_differences']==deltas
        values=set(v for row in deltas['tau'] for v in row);classes[str(sorted(values))]+=1;cohorts[r['realized'],values!={0}]+=1
        for i in range(5):
            for j in range(q):
                v=deltas['tau'][i][j];assert v==(0 if i<4 else 2-side[j][2]);mixed[v]+=1
                assert deltas['k'][i][j]==v and deltas['gamma'][i][j]==-600*v and deltas['L'][i][j]==600*v
                assert deltas['isolates'][i][j]==deltas['ledger'][i][j]==0
        if index==1:assert r['realized'] and deltas['tau'][4][3]==1 and deltas['tau'][4][5]==2
    assert (columns,entries)==(2034,10170) and joint=={(13,11,2):384,(13,12,1):432,(13,13,0):96,(14,12,2):1026,(14,13,1):96}
    assert mixed=={0:9546,1:528,2:96} and classes=={'[0]':114,'[0, 1]':126,'[0, 1, 2]':96} and cohorts=={(True,False):72,(True,True):222,(False,False):42}
    summary=rows[-1];assert summary['kind']=='summary'
    for key,value in {'graphs':336,'entries':10170,'variable_columns':2034,'boundary_patterns':8,'branch_profiles':40,'exterior_profiles':16272,'full_ledger':5360,'nonadditive_graphs':222,'additive_graphs':114}.items():assert summary[key]==value,key
    assert summary['joint_a_q_d']=={str(k):v for k,v in joint.items()} and summary['mixed_difference_cells']=={str(k):v for k,v in mixed.items()}
    assert summary['matrix_classes']==classes and summary['cohorts']=={str(k):v for k,v in cohorts.items()}
    say(kind='summary',graphs=336,entries=entries,branch_profiles=40,exterior_profiles=16272,columns=columns,joint_a_q_d={str(k):v for k,v in joint.items()},
        mixed_difference_cells=dict(mixed),additive=114,nonadditive_realized=222,isolate_mixed_differences=0,full_ledger=5360,
        dual_tables=STATS['tables'],dual_states=STATS['states'],scope='proved conditional boundary formula,finite complete audit; no general recovery/density')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_selection_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
