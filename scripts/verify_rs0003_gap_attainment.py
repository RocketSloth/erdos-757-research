#!/usr/bin/env python3
"""Independent literal hosts, complete triple geometry and vertex-cover DP.

No mathematical producer, submitted helper or prior verifier is imported.
Shared I/O handles pins, isolated execution and evidence comparison only.
"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations,product
from math import comb,prod
from pathlib import Path
import json
import runpy

ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/verify_rs0003_gap_attainment.py'
CERT='audits/phase28-rs0003-gap-attainment/certificates.jsonl'
CERT_PIN='71bcfd08830fc9a6033ddf7ca7d98a9f3a60f515b59038eb1a056c158c1a1e7f'
def bits(vertices):return sum(2**v for v in set(vertices))
def say(**row):print(json.dumps(row,sort_keys=True))

def literal_graph(template,completed):
    blocks=[list(range(3*b,3*b+3)) for b in range(7)]
    connectors=[[0,3,6],[1,9,12],[2,15,18]] if template=='star' else [[0,3,6],[7,9,12],[13,15,18]]
    triples=[[0,1,2],[0,3,4],[0,5,6]] if template=='star' else [[0,1,2],[2,3,4],[4,5,6]]
    leaves=[1,2,3,4,5,6] if template=='star' else [0,1,3,5,6]
    occupied=set(v for e in connectors for v in e)
    private={str(b):sorted(set(blocks[b])-occupied) for b in leaves}
    choices=((0,0,0),(0,1,1),(1,0,1),(1,1,0))
    cursor=29;spokes=[];routes={}
    for center in range(21,29):
        cluster=leaves[:3] if center<25 else leaves[3:];route=[]
        for j,b in enumerate(cluster):
            v=private[str(b)][choices[(center-21)%4][j]]
            spokes.append([center,v,cursor]);route.append(v);cursor+=1
        if len(cluster)==2:spokes.append([center,cursor,cursor+1]);route.append(cursor);cursor+=2
        routes[str(center)]=route
    bare_n=cursor;fresh=list(range(29,bare_n));attachments=[]
    if completed:
        for v in fresh:attachments.append([v,cursor,cursor+1]);cursor+=2
    return dict(blocks=blocks,connectors=connectors,triples=triples,leaves=leaves,private=private,
        spokes=spokes,routes=routes,bare_n=bare_n,fresh=fresh,attachments=attachments,n=cursor,
        edges=blocks+connectors+spokes+attachments)

@lru_cache(None)
def exact_forced_core(core,a):
    # Optional inclusion of each non-forced vertex; states retain exactly
    # which core edges have been covered. This covers every vertex subset.
    incident=[bits(i for i,e in enumerate(core) if v in e) for v in range(21)]
    covered=0
    for v in range(21):
        if a&(1<<v):covered|=incident[v]
    costs={covered:a.bit_count()}
    for v in range(21):
        if a&(1<<v):continue
        after=costs.copy()
        for h,c in costs.items():
            target=h|incident[v]
            if c+1<after.get(target,100):after[target]=c+1
        costs=after
    return costs[(1<<len(core))-1]

def hall_defects(triples,hit_blocks,hit_connectors):
    eligible=[i for i in range(3) if i not in hit_connectors];rows=[]
    for size in range(len(eligible)+1):
        for chosen in combinations(eligible,size):
            neighbors=set().union(*(set(triples[i]) for i in chosen))
            rows.append((size-len(neighbors-hit_blocks),size<=2))
    return max(d for d,_ in rows),max(d for d,q in rows if q)

@lru_cache(None)
def no_independent_nine(adjacency):
    checked=0
    for chosen in combinations(range(len(adjacency)),9):
        s=bits(chosen);assert any(adjacency[v]&s for v in chosen)
        checked+=1
    assert checked==comb(len(adjacency),9)
    return checked

def verify_host(r):
    expected=literal_graph(r['template'],r['completed']);completed=r['completed']
    for key in ('blocks','connectors','triples','leaves','private','spokes','routes','bare_n','fresh','attachments','n','edges'):
        assert r[key]==expected[key],key
    n=expected['n'];x=r['values'];edges=expected['edges'];edge_set={tuple(sorted(e)) for e in edges};T=set(range(21,29))
    assert r['centers']==list(range(21,29)) and r['t']==8 and r['m']==len(edges)==len(edge_set)
    assert len(x)==len(set(x))==n and all(type(v)is int and v>0 for v in x)
    sums={}
    for a,b in combinations(range(n),2):
        total=x[a]+x[b];assert total not in sums;sums[total]=(a,b)
    # Independent triple enumeration, not the producer's midpoint lookup.
    aps=set();middles=set();triples_checked=0
    for triple in combinations(range(n),3):
        triples_checked+=1;ordered=sorted(triple,key=lambda v:x[v])
        if x[ordered[0]]+x[ordered[2]]==2*x[ordered[1]]:
            assert ordered[1] not in middles;middles.add(ordered[1]);aps.add(triple)
    assert aps==edge_set and len(middles)==len(edges)
    for a,b in combinations(edge_set,2):assert len(set(a)&set(b))<=1
    degree=Counter(v for e in edges for v in e);assert set(degree)==set(range(n)) and max(degree.values())==3
    assert all(degree[c]==3 for c in T) and all(len(set(e)&T)<=1 for e in edges)
    reached={0}
    while True:
        new=set().union(reached,*(set(e) for e in edges if reached&set(e)))
        if new==reached:break
        reached=new
    assert len(reached)==n
    degree3=sorted(v for v,d in degree.items() if d==3);assert len(degree3)==(20 if r['template']=='star' else 18)
    for c in degree3:
        pairs=[set(e)-{c} for e in edges if c in e]
        assert len(pairs)==3 and len(set().union(*pairs))==6
        # All full-host F7 candidates centered at this vertex.
        for chosen in product(*pairs):
            remaining=set().union(*pairs)-set(chosen)
            assert not (tuple(sorted(chosen)) in edge_set and tuple(sorted(remaining)) in edge_set)
    adjacency=tuple(bits(j for j,w in enumerate(degree3) if v!=w and any(v in e and w in e for e in edges)) for v in degree3)
    assert all(any(v in e and set(e)&T for e in edges) for v in set(degree3)-T)
    nines=no_independent_nine(adjacency)
    geometry=r['geometry']
    assert geometry=={'pair_sums':comb(n,2),'AP_edges':len(edges),'degree3_vertices':degree3,
        'maximum_selected_degree3':8,'largest_coordinate_digits':max(len(str(v)) for v in x)}
    residual=[e for e in edges if not set(e)&T];core=tuple(map(tuple,expected['blocks']+expected['connectors']))
    assert {tuple(e) for e in residual}==set(core)|set(map(tuple,expected['attachments']))
    pieces=[set(range(21))]+([set(e) for e in expected['attachments']] if completed else [{v} for v in expected['fresh']])
    assert set().union(*pieces)==set(range(n))-T
    assert sum(map(len,pieces))==n-8 and all(a.isdisjoint(b) for a,b in combinations(pieces,2))
    assert exact_forced_core(core,0)==7
    outcomes=[]
    for d in range(256):
        requested={v for i,c in enumerate(range(21,29)) if d&(1<<i) for v in expected['routes'][str(c)]}
        main=requested&set(range(21));a=bits(main);forced=exact_forced_core(core,a);emain=forced-7
        hb={v//3 for v in main};hq={i for i,e in enumerate(expected['connectors']) if set(e)&main}
        full,short=hall_defects(expected['triples'],hb,hq)
        assert emain==len(main)-len(hb)+full
        other=0
        for piece in pieces[1:]:
            if len(piece)==1:other+=len(requested&piece)
            else:
                vertices=sorted(piece);local=bits(i for i,v in enumerate(vertices) if v in requested)
                other+=min(s.bit_count() for s in range(1,8) if s&local==local)-1
        e=emain+other;c=len(main)-len(hb)+short+other;gap=e-c
        assert gap==int(bool(d&15) and bool(d&240))
        witness=r['outcomes'][d][6]
        assert witness>>21==0 and witness&a==a and witness.bit_count()==forced and all(witness&bits(e) for e in core)
        outcomes.append([d,a,e,c,gap,d.bit_count()-e,witness,other])
    assert outcomes==r['outcomes']
    best=max(row[5] for row in outcomes);best_masks=[row[0] for row in outcomes if row[5]==best]
    tauR=7+(len(expected['fresh']) if completed else 0);tauH=tauR if completed else 15-best
    assert (r['tau_R'],r['tau_H'])==(tauR,tauH)
    for key,size,family in (('cover_R',tauR,residual),('cover_H',tauH,edges)):
        cover=set(r[key]);assert len(cover)==len(r[key])==size and all(cover&set(e) for e in family)
        if key=='cover_R':assert not cover&T
    # Bare exactness follows from the checked degree-one endpoint dominance;
    # completed exactness follows from residual-subgraph lower bound plus cover.
    if not completed:assert all(degree[v]==1 for v in expected['fresh'])
    else:assert all(degree[v]==2 for v in expected['fresh'])
    k=8-(tauH-tauR);W=88*n+53*len(edges)-300*tauH
    assert (r['k'],r['W'])==(k,W) and W>0
    gamma=556+sum(176 if len(p)==1 else 34 for p in pieces[1:]);base=gamma-848
    assert (r['gamma_R'],r['ledger_base'])==(gamma,base) and 2*W==base+600*k
    efull=F(sum(row[2] for row in outcomes),256);eshort=F(sum(row[3] for row in outcomes),256);pi=efull-eshort
    ledger=base+600*(4-efull)
    assert (r['half_full_cost'],r['half_short_cost'],r['half_gap'],r['half_ledger'])==tuple(map(str,(efull,eshort,pi,ledger)))
    assert pi==F(225,256) and 556-600*pi==F(917,32) and ledger<=2*W
    assert r['fixed_route_best_saving']==best and r['fixed_route_best_masks']==best_masks
    assert F(r['fixed_best_ledger'])==base+600*best>0
    alternatives={str(c):[min(v for v in e if v!=c and v>=21) for e in expected['spokes'] if c in e] for c in range(21,29)}
    assert r['alternative_routes']==alternatives
    requested=set(v for ps in alternatives.values() for v in ps);assert requested.isdisjoint(range(21))
    altcost=sum(len(requested&p) if len(p)==1 else max(0,len(requested&p)-1) for p in pieces[1:])
    assert r['alternative_all_center_extra']==altcost and F(r['alternative_all_center_ledger'])==base+600*(8-altcost)
    if completed:assert altcost==0 and F(r['alternative_all_center_ledger'])==2*W
    assert len(r['probability_controls'])==8
    for control in r['probability_controls']:
        ps=list(map(F,control['probabilities']));assert len(ps)==8 and all(0<=p<=1 for p in ps)
        masses=[prod(p if d&(1<<i) else 1-p for i,p in enumerate(ps)) for d in range(256)]
        assert sum(masses)==1
        full=sum(w*row[2] for w,row in zip(masses,outcomes));short=sum(w*row[3] for w,row in zip(masses,outcomes))
        gap=sum(w*row[4] for w,row in zip(masses,outcomes));bound=base+600*(sum(ps)-full)
        assert gap==(1-prod(1-p for p in ps[:4]))*(1-prod(1-p for p in ps[4:]))
        assert (control['full'],control['short'],control['gap'],control['ledger'])==tuple(map(str,(full,short,gap,bound)))
        assert bound<=2*W
    say(kind='verified_host',template=r['template'],completed=completed,n=n,m=len(edges),t=8,
        tauR=tauR,tauH=tauH,k=k,W=W,degree3_centers_checked=len(degree3),maximum_selected_degree3=8,
        pair_sums=comb(n,2),triples_checked=triples_checked,APs=len(edges),actual_gap=str(pi),
        fixed_half_ledger=str(ledger),fixed_best_saving=best,alternative_all_center_ledger=r['alternative_all_center_ledger'],
        probability_controls=8,cover_method='vertex-to-edge-coverage DP and exact endpoint/residual decomposition',
        nine_sets_in_conflict_graph=nines)
    return len(degree3),comb(n,2),triples_checked

def emit():
    rows=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()]
    assert len(rows)==6 and Counter(r['kind'] for r in rows)=={'host':4,'negative_controls':1,'summary':1}
    hosts=rows[:4];assert [(r['template'],r['completed']) for r in hosts]==[('star',False),('star',True),('path',False),('path',True)]
    totals=[verify_host(r) for r in hosts]
    bad=rows[4];x=bad['repeated_matching_values'];a,b=bad['equal_sum_pairs'];four=bad['bad_four_labels']
    assert len(x)==len(set(x))==53 and len(set(a+b))==4 and x[a[0]]+x[a[1]]==x[b[0]]+x[b[1]]
    assert four==sorted(set(a+b)) and bad['bad_four_distances']==sorted({abs(x[i]-x[j]) for i,j in combinations(four,2)})
    assert len(bad['bad_four_distances'])<5
    # Literal graph remains linear; only this midpoint realization is rejected.
    assert len(bad['repeated_matching_edges'])==34 and all(len(set(a)&set(b))<=1 for a,b in combinations(bad['repeated_matching_edges'],2))
    path=hosts[2];extra=[e for e in path['spokes'] if e[1]>=21]
    edges=[e for e in path['edges'] if e not in extra];degree=Counter(v for e in edges for v in e)
    assert bad['missing_third_spokes']=={'removed_edges':extra,'n':49,'m':30,'selected_degrees':[3]*4+[2]*4}
    assert len(degree)==49 and len(edges)==30 and [degree[c] for c in path['centers']]==[3]*4+[2]*4
    summary=rows[-1]
    assert all(summary[k]==v for k,v in {'hosts':4,'star_sizes':[53,101],'path_sizes':[57,113],
        'actual_gap':'225/256','all_positive_residual_hosts':2,'center_subsets':1024}.items())
    assert no_independent_nine.cache_info().currsize==2
    say(kind='summary',integer_hosts=4,all_positive_residual_hosts=2,center_subsets=1024,
        degree3_F7_stars=sum(t[0] for t in totals),pair_sums=sum(t[1] for t in totals),
        explicit_triples_checked=sum(t[2] for t in totals),unique_conflict_graphs=2,nine_subsets_checked=comb(20,9)+comb(18,9),
        probability_controls=32,actual_gap='225/256',completed_star_bad_half_ledger=hosts[1]['half_ledger'],
        completed_star_good_subpool_ledger=hosts[1]['fixed_best_ledger'],negative_controls=2,
        scope='actual conditional sharp-gap attainment, positive W and alternate certifying pools; no universal density')

if __name__=='__main__':
    runpy.run_path(str(ROOT/'scripts/rs0003_attainment_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
