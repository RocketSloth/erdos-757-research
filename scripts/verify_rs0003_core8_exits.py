#!/usr/bin/env python3
"""Independent cover enumeration, component independence DP and Cramer checks.

No mathematical producer/submitted/prior helper is imported. Shared I/O
checks immutable pins and stores/compares isolated process evidence only.
"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations,permutations,product
from math import lcm
from pathlib import Path
import json,runpy

ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/verify_rs0003_core8_exits.py'
CERT='audits/phase28-rs0003-core8-exits/certificates.jsonl'
CERT_PIN='020a42ae19aa31c9388399accf1711ee94161600b10c0ce6ca3a697558468e92'
CORE=((0,1,2),(2,3,4),(1,4,5),(3,5,6),(0,6,7))
PORTS=(29,32,35)
def mask(vs):return sum(2**v for v in set(vs))
def say(**r):print(json.dumps(r,sort_keys=True))

def determinant(matrix):
    # Integer Leibniz formula, no elimination or solver imports.
    total=0
    for p in permutations(range(5)):
        term=(-1)**sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))
        for i,j in enumerate(p):term*=matrix[i][j]
        total+=term
    return total

@lru_cache(None)
def component_alpha(adjacency):
    legal=bytearray(1<<len(adjacency));legal[0]=1;best=0
    for s in range(1,len(legal)):
        bit=s&-s;v=bit.bit_length()-1;rest=s^bit
        legal[s]=bool(legal[rest] and not adjacency[v]&rest)
        if legal[s]:best=max(best,s.bit_count())
    return best

@lru_cache(None)
def tree_minimum(edges):
    if not edges:return 0
    first=min(edges,key=int.bit_count)
    return 1+min(tree_minimum(tuple(e for e in edges if not e&(1<<v)))
        for v in range(21) if first&(1<<v))

def graph_check(edges,d3,peeling,witness):
    assert len(edges)==60 and len(set(map(frozenset,edges)))==60
    for a,b in combinations(edges,2):assert len(set(a)&set(b))<=1
    degrees=Counter(v for e in edges for v in e);assert set(degrees)==set(range(100)) and max(degrees.values())==3
    assert d3==sorted(v for v,d in degrees.items() if d==3)
    T=set(range(21,29));assert all(degrees[v]==3 for v in T) and all(len(set(e)&T)<=1 for e in edges)
    reached={0}
    while True:
        more=set().union(reached,*(set(e) for e in edges if reached&set(e)))
        if more==reached:break
        reached=more
    assert len(reached)==100
    edge_set=set(map(frozenset,edges))
    for v in d3:
        pairs=[set(e)-{v} for e in edges if v in e]
        assert len(pairs)==3 and len(set().union(*pairs))==6
        for chosen in product(*pairs):
            other=set().union(*pairs)-set(chosen)
            assert not (frozenset(chosen) in edge_set and frozenset(other) in edge_set)
    remaining=set(range(60));assert len(peeling)==60
    for i,v in peeling:
        assert i in remaining and v in edges[i]
        assert sum(v in edges[j] for j in remaining)==1
        remaining.remove(i)
    assert not remaining
    assert all(any(v in e and set(e)&T for e in edges) for v in set(d3)-T)
    neighbors={v:set().union(*(set(e)&set(d3) for e in edges if v in e))-{v} for v in d3}
    unseen=set(d3);components=[]
    while unseen:
        start=min(unseen);part={start};previous=set()
        while part!=previous:
            previous=part.copy();part|=set().union(*(neighbors[v] for v in part))
        unseen-=part;components.append(sorted(part))
    assert sorted(map(len,components)) in ([10,12],[10,13])
    upper=0
    for part in components:
        adj=tuple(mask(i for i,w in enumerate(part) if w in neighbors[v]) for v in part)
        upper+=component_alpha(adj)
    assert upper==9 and len(set(witness))==len(witness)==9 and set(witness)<=set(d3)
    assert all(len(set(e)&set(witness))<=1 for e in edges)
    return len(d3)

def verify_arithmetic(cell,code,middle,injection,locations,unknown,oldx,edges):
    # Opposite row signs from the producer, with a direct determinant solve.
    a=[[2 if v==m else -int(v in e) for v in unknown] for e,m in zip(CORE,middle)]
    rhs=[-sum((2 if v==m else -int(v in e))*oldx[locations[v]] for v in injection) for e,m in zip(CORE,middle)]
    det=determinant(a);assert det and det==-cell['determinant']
    sol=[]
    for col in range(5):
        replaced=[row.copy() for row in a]
        for i in range(5):replaced[i][col]=rhs[i]
        sol.append(F(determinant(replaced),det))
    assert list(map(str,sol))==cell['new_values']
    x=oldx+sol
    for e,m in zip(CORE,middle):assert sum(x[locations[v]] for v in e if v!=m)==2*x[locations[m]]
    assert len(set(x))==100
    if code==2:
        p,q=cell['equal_sum_pairs'];assert len(set(p+q))==4 and x[p[0]]+x[p[1]]==x[q[0]]+x[q[1]]
        four=set(p+q);assert len({abs(x[i]-x[j]) for i,j in combinations(four,2)})<5
        return False,False
    assert code in (3,4)
    sums={}
    for i,j in combinations(range(100),2):
        value=x[i]+x[j];assert value not in sums;sums[value]=(i,j)
    # Fresh exact AP enumeration by ordered two-pointer sweeps, rather than
    # the constructor's dictionary midpoint lookup.
    order=sorted(range(100),key=lambda v:x[v]);actual=set();middles=set()
    for k,mid in enumerate(order):
        i,j=0,99
        while i<j:
            if i==k:i+=1;continue
            if j==k:j-=1;continue
            value=x[order[i]]+x[order[j]];target=2*x[mid]
            if value==target:
                assert mid not in middles;middles.add(mid);actual.add(tuple(sorted((order[i],mid,order[j]))));i+=1;j-=1
            elif value<target:i+=1
            else:j-=1
    assert actual=={tuple(sorted(e)) for e in edges} and len(middles)==60
    scale=lcm(*(v.denominator for v in sol));assert cell['scale']==scale and cell['positive'] and min(x)>0
    assert cell['integer_new_values']==[int(v*scale) for v in sol] and all((v*scale).denominator==1 for v in sol)
    assert (code==3)==(scale==1)
    return True,scale==1

def emit():
    rows=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];assert len(rows)==338
    setup=rows[0];assert setup['kind']=='setup' and setup['CORE']==list(map(list,CORE)) and setup['ports']==list(PORTS)
    parent=[json.loads(s) for s in (ROOT/'audits/phase28-rs0003-gap-attainment/certificates.jsonl').read_bytes().splitlines()][1]
    removed={53,54,59,60,65,66};keep=[v for v in range(101) if v not in removed];mapping={v:i for i,v in enumerate(keep)}
    base=[tuple(mapping[v] for v in e) for e in parent['edges'] if not set(e)&removed]
    singles=[tuple(mapping[v] for v in e) for e in parent['attachments'] if e[0] not in PORTS]
    roots=[mapping[e[0]] for e in parent['attachments'] if e[0] not in PORTS]
    oldx=[parent['values'][v] for v in keep]
    assert setup['source_record']==1 and setup['kept_source_labels']==keep and setup['removed_source_labels']==sorted(removed)
    assert setup['old_to_new']==[[v,mapping[v]] for v in keep] and setup['old_values']==oldx
    assert setup['base_edges']==list(map(list,base)) and setup['singleton_edges']==list(map(list,singles)) and setup['singleton_roots']==roots
    assert len(keep)==95 and len(base)==55 and len(singles)==21
    assert all(mapping[v]==v for v in range(53))
    for p,c,v in ((29,21,4),(32,22,4),(35,23,5)):assert 2*oldx[p]==oldx[c]+oldx[v]
    tree_cover=set(setup['tree_cover']);assert len(tree_cover)==7 and 4 in tree_cover
    tree_edges=[tuple(e) for e in parent['blocks']+parent['connectors']]
    assert all(set(e)&tree_cover for e in tree_edges)
    assert all(set(a).isdisjoint(b) for a,b in combinations(parent['blocks'],2))
    covers=[]
    for n in range(9):
        covers.extend(mask(c) for c in combinations(range(8),n) if all(set(c)&set(e) for e in CORE))
    minimum=[s for s in covers if s.bit_count()==3]
    assert len(minimum)==13 and sorted(minimum)==setup['core_minimum_covers'] and min(s.bit_count() for s in covers)==3
    bad_pairs=[list(p) for p in combinations(range(8),2) if not any(s&mask(p)==mask(p) for s in minimum)]
    assert bad_pairs==setup['bad_core_pairs']==[[0,7],[1,5],[2,3],[4,7],[6,7]]
    assert all(any(s&(1<<v) for s in minimum) for v in range(8))
    hybrid={str(c):[4 if v in (29,32) else mapping[v] for v in parent['alternative_routes'][str(c)]] for c in range(21,29)}
    assert setup['hybrid_routes']==hybrid
    # Freshly verify the private-route projection once; all substitutions
    # retain exactly this main tree and request no other component there.
    tree_masks=tuple(sorted(map(mask,tree_edges)));private_full=[];private_short=[]
    assert tree_minimum(tree_masks)==7
    for d in range(256):
        requested={v for i,c in enumerate(range(21,29)) if d&(1<<i) for v in parent['routes'][str(c)]}
        assert requested<=set(range(21))
        a=mask(requested);full=len(requested)+tree_minimum(tuple(e for e in tree_masks if not e&a))-7
        hb={v//3 for v in requested};defects=[]
        for chosen in range(8):
            neighbors=set(v for i,t in enumerate(parent['triples']) if chosen&(1<<i) for v in t)
            defects.append((chosen.bit_count()-len(neighbors-hb),chosen.bit_count()<=2))
        short=len(requested)-len(hb)+max(v for v,q in defects if q)
        assert (full,short)==tuple(parent['outcomes'][d][2:4]) and full-short==int(bool(d&15) and bool(d&240))
        private_full.append(full);private_short.append(short)
    assert F(sum(private_full)-sum(private_short),256)==F(225,256)
    assert 560+600*(4-F(sum(private_full),256))==F(-1915,16)
    totals=Counter();triple_hist=Counter();mean_hist=Counter();degree_hist=Counter();case_classes=Counter()
    realizations=integral_cases=valid_cells=eligible=F7_stars=0;higher=real_higher=0
    cases=rows[1:-1];assert len(cases)==336
    # Independent injection domain: distinct ordered labels from a cube.
    domain=[t for t in product(range(8),repeat=3) if len(set(t))==3]
    assert len(domain)==336
    for index,(injection,r) in enumerate(zip(domain,cases)):
        assert r['kind']=='case' and r['index']==index and r['injection']==list(injection)
        unknown=[v for v in range(8) if v not in injection];locations=dict(zip(injection,PORTS));locations.update({v:95+i for i,v in enumerate(unknown)})
        assert r['core_map']==[locations[v] for v in range(8)]
        ce=[tuple(locations[v] for v in e) for e in CORE];edges=base+ce
        assert r['core_edges']==list(map(list,ce))
        F7_stars+=graph_check(edges,r['degree3_vertices'],r['peeling'],r['max_degree3_set']);degree_hist[len(r['degree3_vertices'])]+=1
        assert r['T_maximal'] and not r['T_maximum'] and r['maximum_degree3']==9
        exact=[]
        for s in range(8):
            options=[c.bit_count() for c in covers if all(bool(c&(1<<v))==bool(s&(1<<i)) for i,v in enumerate(injection))]
            exact.append(min(options) if options else None)
        assert r['exact_port_presence']==exact
        profiles=[]
        for si in range(27):
            state=(si//9,(si//3)%3,si%3);options=[]
            for c in covers:
                if all(t==0 or (bool(c&(1<<v)) if t==1 else not c&(1<<v)) for t,v in zip(state,injection)):options.append(c.bit_count())
            profiles.append(min(options) if options else None)
        assert r['forced_banned_profiles']==profiles
        costs=[]
        for s in range(8):
            options=[c.bit_count() for c in covers if all(c&(1<<v) for i,v in enumerate(injection) if s&(1<<i))]
            costs.append(min(options)-3)
        assert r['forced_costs']==costs and all(costs[s]==0 for s in (0,1,2,4))
        b=sum(costs[s] for s in (3,5,6));h=costs[7];mean=F(sum(costs),8)
        assert h in (0,1) and (r['bad_pair_count'],r['triple_extra'])==(b,h)
        assert r['exit_cost_polynomial']==[0,0,b,h-b] and r['exit_half_cost']==str(mean)
        for p in map(F,('0','1/8','1/3','1/2','1')):
            expected=sum(F(c)*p**s.bit_count()*(1-p)**(3-s.bit_count()) for s,c in enumerate(costs))
            assert expected==b*p*p+(h-b)*p**3
        triple_hist[h]+=1;mean_hist[str(mean)]+=1;higher+=b==0 and h==1
        assert r['all_exit_deterministic_ledger']==5360-600*h and r['all_exit_best_saving']==8-h
        assert r['all_exit_half_ledger']==str(2960-600*mean)
        residual=[e for e in edges if not set(e)&set(range(21,29))]
        pieces=[set(range(21)),set(locations.values())]+list(map(set,singles))
        assert sum(map(len,pieces))==92 and set().union(*pieces)==set(range(100))-set(range(21,29))
        assert all(a.isdisjoint(b) for a,b in combinations(pieces,2))
        assert set(map(frozenset,residual))==set(map(frozenset,tree_edges+ce+singles))
        for key in ('cover_R','cover_H'):
            cover=set(r[key]);assert len(cover)==len(r[key])==31 and all(set(e)&cover for e in edges)
            assert not cover&set(range(21,29))
        assert set(v for vs in hybrid.values() for v in vs)<=set(r['cover_H'])
        for c in range(21,29):
            spokes=[tuple(mapping[v] for v in e) for e in parent['spokes'] if c in e]
            assert len(spokes)==len(hybrid[str(c)])==3 and all(v in e and v!=c for v,e in zip(hybrid[str(c)],spokes))
        assert all(r[k]==v for k,v in {'tau_R':31,'tau_H':31,'k':8,'W':2680,'hybrid_all_center_ledger':5360,
            'private_half_ledger':'-1915/16','private_gap':'225/256'}.items())
        cells={c['orientation']:c for c in r['arithmetic_cells']};assert len(cells)==len(r['arithmetic_cells'])
        eligible_ids=[];codes=[];valid=[];integer=[]
        for oi in range(243):
            digits=[(oi//3**(4-j))%3 for j in range(5)];middle=[CORE[j][digits[j]] for j in range(5)]
            if len(set(middle))!=5:code=0
            elif set(middle)&set(injection):code=1
            else:
                eligible_ids.append(oi);cell=cells[oi];code=cell['status']
                assert cell['middle']==middle
                success,integral=verify_arithmetic(cell,code,middle,injection,locations,unknown,oldx,edges)
                eligible+=1
                if success:valid.append(cell);valid_cells+=1
                if integral:integer.append(cell)
            codes.append(code);totals[code]+=1
        assert sorted(cells)==eligible_ids and r['middle_status_codes']==codes
        assert r['has_fixed_source_rational']==bool(valid) and r['has_fixed_source_integer']==bool(integer)
        realizations+=bool(valid);integral_cases+=bool(integer);real_higher+=bool(valid) and b==0 and h==1
        if valid:
            chosen=min(valid,key=lambda c:(c['status']!=3,c['orientation']))['orientation'];case_classes['realized']+=1
        else:
            chosen=None;case_classes['no_middle' if not cells else 'all_bad_pairs']+=1
            if cells:assert len(cells)==1 and next(iter(cells.values()))['status']==2
        assert r['chosen_chart']==chosen
    assert dict(totals)=={0:55440,1:25740,2:12,3:84,4:372} and (realizations,integral_cases,valid_cells,eligible)==(294,66,456,468)
    assert case_classes=={'realized':294,'no_middle':30,'all_bad_pairs':12}
    assert triple_hist=={0:78,1:258} and mean_hist=={'0':78,'1/8':96,'1/4':144,'3/8':18} and higher==96
    s=rows[-1];assert s['kind']=='summary'
    for k,v in {'injections':336,'graph_survivors':336,'forced_banned_profiles':9072,'peeling_steps':20160,
      'orientation_cells':81648,'eligible_cells':468,'fixed_source_rational_injections':294,'fixed_source_integer_injections':66,
      'no_fixed_source_extension_injections':42,'no_admissible_middle_injections':30,'pair_excluded_injections':12,
      'valid_arithmetic_cells':456,'tauR':31,'tauH':31,'k':8,'W':2680,'hybrid_ledger':5360,
      'pairwise_zero_triple_positive_cases':96,'arithmetic_realized_higher_order_cases':real_higher}.items():assert s[k]==v,k
    assert {int(k):v for k,v in s['arithmetic_status_totals'].items()}==totals
    assert {int(k):v for k,v in s['maximum_degree3_histogram'].items()}=={9:336}
    assert {int(k):v for k,v in s['degree3_count_histogram'].items()}==degree_hist
    assert {int(k):v for k,v in s['triple_extra_histogram'].items()}==triple_hist and s['exit_half_cost_histogram']==mean_hist
    say(kind='summary',graph_injections=336,hereditary_peeling_steps=20160,F7_degree3_stars=F7_stars,
        maximum_degree3=9,T8_maximal_not_maximum=336,forced_banned_profiles=9072,
        triple_extra_histogram=dict(triple_hist),exit_half_cost_histogram=dict(mean_hist),
        pairwise_zero_triple_positive=96,realized_higher_order_cases=real_higher,
        orientation_cells=81648,eligible_Cramer_systems=468,arithmetic_status_totals=dict(totals),
        fixed_source_rational_injections=294,fixed_source_integer_injections=66,fixed_source_excluded_injections=42,
        valid_arithmetic_cells=456,tauR=31,tauH=31,k=8,W=2680,hybrid_ledger=5360,
        scope='prescribed-coordinate census, not arbitrary reconstruction exclusion; T9 residual reduction remains open')

if __name__=='__main__':
    runpy.run_path(str(ROOT/'scripts/rs0003_core8_exit_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
