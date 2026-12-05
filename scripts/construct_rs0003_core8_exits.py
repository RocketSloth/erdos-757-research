#!/usr/bin/env python3
"""Complete336 graph couplings and81,648 prescribed-coordinate AP cells."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations,permutations,product
from math import lcm
from pathlib import Path
import ast,json,runpy

ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/construct_rs0003_core8_exits.py'
CORE=((0,1,2),(2,3,4),(1,4,5),(3,5,6),(0,6,7))
PORTS=(29,32,35)
def bits(vs):return sum(1<<v for v in set(vs))
def say(**row):print(json.dumps(row,sort_keys=True))

def solve(matrix,rhs):
    a=[[F(x) for x in row]+[F(b)] for row,b in zip(matrix,rhs)];det=F(1)
    for j in range(5):
        i=next(i for i in range(j,5) if a[i][j])
        if i!=j:a[j],a[i]=a[i],a[j];det=-det
        pivot=a[j][j];det*=pivot;a[j]=[x/pivot for x in a[j]]
        for i in range(5):
            if i!=j and a[i][j]:
                z=a[i][j];a[i]=[x-z*y for x,y in zip(a[i],a[j])]
    assert det.denominator==1 and det
    return [row[-1] for row in a],int(det)

def graph_data(edges):
    assert len(edges)==len(set(map(frozenset,edges)))==60
    assert all(len(set(a)&set(b))<=1 for a,b in combinations(edges,2))
    degree=Counter(v for e in edges for v in e);assert set(degree)==set(range(100)) and max(degree.values())==3
    T=set(range(21,29));assert all(degree[v]==3 for v in T) and all(len(set(e)&T)<=1 for e in edges)
    seen={0}
    while True:
        after=set().union(seen,*(set(e) for e in edges if seen&set(e)))
        if after==seen:break
        seen=after
    assert len(seen)==100
    em=set(map(frozenset,edges));d3=sorted(v for v,d in degree.items() if d==3)
    for c in d3:
        pairs=[set(e)-{c} for e in edges if c in e]
        for chosen in product(*pairs):
            assert not (frozenset(chosen) in em and frozenset(set().union(*pairs)-set(chosen)) in em)
    remaining=list(range(60));peeling=[]
    while remaining:
        degrees=Counter(v for i in remaining for v in edges[i])
        i,v=next((i,v) for i in remaining for v in edges[i] if degrees[v]==1)
        peeling.append([i,v]);remaining.remove(i)
    positions={v:i for i,v in enumerate(d3)};adj=[0]*len(d3)
    for e in edges:
        for a,b in combinations(set(e)&set(d3),2):adj[positions[a]]|=1<<positions[b];adj[positions[b]]|=1<<positions[a]
    @cache
    def independent(s):
        if not s:return 0,0
        v=(s&-s).bit_length()-1;rest=s^(1<<v)
        n,w=independent(rest&~adj[v]);options=(independent(rest),(n+1,w|(1<<v)))
        return max(options,key=lambda a:(a[0],-a[1]))
    maximum,w=independent((1<<len(d3))-1);assert maximum==9
    witness=[v for i,v in enumerate(d3) if w>>i&1]
    assert all(any(v in e and set(e)&T for e in edges) for v in set(d3)-T)
    return d3,peeling,witness

def arithmetic_cell(index,middle,injection,locations,unknown,oldx,oldpairs,edges):
    matrix=[[-2 if v==m else int(v in e) for v in unknown] for e,m in zip(CORE,middle)]
    rhs=[-sum((-2 if v==m else int(v in e))*oldx[locations[v]] for v in injection) for e,m in zip(CORE,middle)]
    sol,det=solve(matrix,rhs);x=oldx+sol
    row={'orientation':index,'middle':middle,'determinant':det,'new_values':list(map(str,sol))}
    if len(set(x))!=100:
        pair=next((i,j) for i,j in combinations(range(100),2) if x[i]==x[j])
        return 5,dict(row,collision=pair)
    sums=oldpairs.copy()
    for b in range(95,100):
        for a in range(b):
            value=x[a]+x[b]
            if value in sums:
                pairs=(sums[value],(a,b));assert len(set(pairs[0]+pairs[1]))==4
                return 2,dict(row,equal_sum_pairs=pairs)
            sums[value]=(a,b)
    actual={tuple(sorted((*sums[2*x[v]],v))) for v in range(100) if 2*x[v] in sums}
    expected={tuple(sorted(e)) for e in edges}
    if actual!=expected:return 6,dict(row,AP_extra=sorted(actual-expected),AP_missing=sorted(expected-actual))
    scale=lcm(*(v.denominator for v in sol));assert min(x)>0
    integer=scale==1
    return (3 if integer else 4),dict(row,scale=scale,positive=True,integer_new_values=[int(scale*v) for v in sol])

def emit():
    meta=json.loads((ROOT/'audits/phase28-rs0003-gap-attainment/next-coupled-exit-inputs.json').read_bytes())
    parent=[json.loads(s) for s in (ROOT/meta['source_host']['certificate']).read_bytes().splitlines()][1]
    tree=ast.parse((ROOT/'scripts/audit_rs0002_core8.py').read_text())
    assert next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign)
        and any(isinstance(t,ast.Name) and t.id=='CORE' for t in n.targets))==CORE
    assert parent['n']==101 and parent['completed'] and parent['template']=='star'
    removed={v for e in parent['attachments'] if e[0] in PORTS for v in e[1:]}
    assert removed=={53,54,59,60,65,66}
    keep=sorted(set(range(101))-removed);mapping={v:i for i,v in enumerate(keep)}
    assert all(mapping[v]==v for v in range(53))
    oldx=[parent['values'][v] for v in keep]
    base=[tuple(mapping[v] for v in e) for e in parent['edges'] if not set(e)&removed]
    singles=[tuple(mapping[v] for v in e) for e in parent['attachments'] if e[0] not in PORTS]
    singleton_roots=[mapping[e[0]] for e in parent['attachments'] if e[0] not in PORTS]
    oldpairs={oldx[a]+oldx[b]:(a,b) for a,b in combinations(range(95),2)}
    assert len(oldpairs)==4465 and len(base)==55 and len(singles)==21
    assert {tuple(sorted((*oldpairs[2*oldx[v]],v))) for v in range(95) if 2*oldx[v] in oldpairs}==set(map(lambda e:tuple(sorted(e)),base))
    cover_masks=[s for s in range(256) if all(s&bits(e) for e in CORE)]
    minima=[s for s in cover_masks if s.bit_count()==3];assert len(minima)==13 and min(s.bit_count() for s in cover_masks)==3
    assert all(any(s&(1<<v) for s in minima) for v in range(8))
    bad_pairs=[list(pair) for pair in combinations(range(8),2) if not any(s&bits(pair)==bits(pair) for s in minima)]
    assert bad_pairs==[[0,7],[1,5],[2,3],[4,7],[6,7]]
    core_witness=parent['outcomes'][1][6]
    tree_cover=[v for v in range(21) if core_witness>>v&1]
    assert len(tree_cover)==7 and 4 in tree_cover and all(set(e)&set(tree_cover) for e in parent['blocks']+parent['connectors'])
    hybrid={str(c):[4 if v in (29,32) else mapping[v] for v in parent['alternative_routes'][str(c)]] for c in range(21,29)}
    say(kind='setup',source_record=1,kept_source_labels=keep,old_to_new=[[v,mapping[v]] for v in keep],
        removed_source_labels=sorted(removed),old_values=oldx,base_edges=base,singleton_edges=singles,
        singleton_roots=singleton_roots,tree_cover=tree_cover,CORE=CORE,ports=PORTS,
        core_minimum_covers=minima,bad_core_pairs=bad_pairs,hybrid_routes=hybrid,
        status_codes={0:'duplicate_core_middle',1:'occupied_port_middle',2:'pair_sum_collision',
                      3:'integer',4:'rational',5:'coordinate_collision',6:'AP_mismatch'})
    totals=Counter();triple_hist=Counter();mean_hist=Counter();degree_hist=Counter();valid_cases=integer_cases=positive_cells=0
    no_middle_cases=pair_excluded_cases=eligible_cells=higher=real_higher=0;all_middles=list(product(*CORE))
    for index,injection in enumerate(permutations(range(8),3)):
        unknown=sorted(set(range(8))-set(injection));locations=dict(zip(injection,PORTS));locations.update({v:95+i for i,v in enumerate(unknown)})
        core_edges=[tuple(locations[v] for v in e) for e in CORE];edges=base+core_edges
        d3,peeling,maxset=graph_data(edges);degree_hist[len(d3)]+=1
        exact=[]
        for s in range(8):
            wanted=bits(v for i,v in enumerate(injection) if s>>i&1);forbid=bits(injection)^wanted
            options=[c.bit_count() for c in cover_masks if c&wanted==wanted and not c&forbid]
            exact.append(min(options) if options else None)
        profiles=[]
        for state in product(range(3),repeat=3):
            wanted=bits(v for i,v in enumerate(injection) if state[i]==1);forbid=bits(v for i,v in enumerate(injection) if state[i]==2)
            options=[c.bit_count() for c in cover_masks if c&wanted==wanted and not c&forbid]
            profiles.append(min(options) if options else None)
        forced=[]
        for s in range(8):
            take=bits(v for i,v in enumerate(injection) if s>>i&1)
            forced.append(min(c.bit_count() for c in cover_masks if c&take==take)-3)
        assert forced[0]==0 and all(forced[s]==0 for s in (1,2,4)) and forced[7] in (0,1)
        b=sum(forced[s] for s in (3,5,6));h=forced[7];mean=F(sum(forced),8)
        assert mean==F(b+h,8)
        triple_hist[h]+=1;mean_hist[str(mean)]+=1;higher+=b==0 and h==1
        core_cover=min((c for c in minima if c&(1<<injection[2])),key=int)
        full_cover=sorted(set(tree_cover)|set(singleton_roots)|{locations[v] for v in range(8) if core_cover>>v&1})
        assert len(full_cover)==31 and all(set(e)&set(full_cover) for e in edges)
        assert set(v for vs in hybrid.values() for v in vs)<=set(full_cover)
        statuses=[];cells=[];counts=Counter()
        for oi,middle in enumerate(all_middles):
            if len(set(middle))!=5:code=0
            elif set(middle)&set(injection):code=1
            else:
                eligible_cells+=1;code,cell=arithmetic_cell(oi,middle,injection,locations,unknown,oldx,oldpairs,edges)
                cell['status']=code;cells.append(cell)
            statuses.append(code);counts[code]+=1;totals[code]+=1
        assert len(statuses)==243 and sum(counts.values())==243
        valid=[c for c in cells if c['status'] in (3,4)];integral=[c for c in cells if c['status']==3]
        valid_cases+=bool(valid);integer_cases+=bool(integral);positive_cells+=len(valid)
        no_middle_cases+=not cells;pair_excluded_cases+=bool(cells) and not valid
        real_higher+=bool(valid) and b==0 and h==1
        preferred=min(valid,key=lambda c:(c['status']!=3,c['orientation']))['orientation'] if valid else None
        say(kind='case',index=index,injection=injection,core_map=[locations[v] for v in range(8)],core_edges=core_edges,
            degree3_vertices=d3,peeling=peeling,T_maximal=True,T_maximum=False,maximum_degree3=9,max_degree3_set=maxset,
            exact_port_presence=exact,forced_banned_profiles=profiles,forced_costs=forced,bad_pair_count=b,
            triple_extra=h,exit_cost_polynomial=[0,0,b,h-b],exit_half_cost=str(mean),
            all_exit_deterministic_ledger=5360-600*h,all_exit_best_saving=8-h,all_exit_half_ledger=str(2960-600*mean),
            tau_R=31,tau_H=31,k=8,W=2680,cover_H=full_cover,cover_R=full_cover,
            hybrid_all_center_ledger=5360,private_half_ledger='-1915/16',private_gap='225/256',
            middle_status_codes=statuses,arithmetic_cells=cells,chosen_chart=preferred,
            has_fixed_source_rational=bool(valid),has_fixed_source_integer=bool(integral))
    assert dict(totals)=={0:55440,1:25740,2:12,3:84,4:372}
    assert (valid_cases,integer_cases,positive_cells,eligible_cells,no_middle_cases,pair_excluded_cases)==(294,66,456,468,30,12)
    assert dict(triple_hist)=={1:258,0:78} and dict(mean_hist)=={'1/4':144,'1/8':96,'0':78,'3/8':18} and higher==96
    say(kind='summary',injections=336,graph_survivors=336,maximum_degree3_histogram={9:336},degree3_count_histogram=dict(degree_hist),
        forced_banned_profiles=9072,peeling_steps=20160,triple_extra_histogram=dict(triple_hist),exit_half_cost_histogram=dict(mean_hist),
        pairwise_zero_triple_positive_cases=higher,arithmetic_realized_higher_order_cases=real_higher,
        orientation_cells=81648,eligible_cells=eligible_cells,arithmetic_status_totals=dict(totals),
        fixed_source_rational_injections=valid_cases,fixed_source_integer_injections=integer_cases,
        no_fixed_source_extension_injections=42,no_admissible_middle_injections=no_middle_cases,
        pair_excluded_injections=pair_excluded_cases,valid_arithmetic_cells=positive_cells,
        tauR=31,tauH=31,k=8,W=2680,hybrid_ledger=5360,
        scope='complete fixed-source graph/arithmetic census; T8 maximal but not maximum9; no global pool/density theorem')

if __name__=='__main__':
    runpy.run_path(str(ROOT/'scripts/rs0003_core8_exit_io.py'))['run'](SELF,emit,{},'certificates')
