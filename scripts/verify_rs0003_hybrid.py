#!/usr/bin/env python3
"""Independent covers, local-domain enumeration and integer-host verification.

No mathematical producer/submitted/prior helper is imported. Shared I/O only
checks pins, invokes this process and stores/compares evidence.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod
from pathlib import Path
import json
import runpy

ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/verify_rs0003_hybrid.py'
CERT='audits/phase28-rs0003-hybrid/certificates.jsonl'
CERT_PIN='3247a963aa6024362fabb90082fa670ea7786953f093d299c81d2b986e5bcdc8'

def report(**row):print(json.dumps(row,sort_keys=True))
def bits(vs):return sum(2**v for v in set(vs))
def joined(gs):
    result=0
    for g in gs:result|=g
    return result
def singleton_cost(request):
    return min(c.bit_count() for c in range(1,8) if c&request==request)-1

def check_singletons(rows):
    supplied=[r for r in rows if r['kind']=='singleton']
    actual={(tuple(r['deterministic_incidence']),tuple(r['groups'])):r for r in supplied}
    assert len(actual)==len(supplied)==461
    domain=set();per_preload=Counter();sponsor_counts=Counter();subset_count=control_count=0
    # Different domain: nondecreasing sponsor multisets, then all remaining
    # deterministic capacities. No base-three multiplicity product is used.
    for s in range(7):
        for groups in combinations_with_replacement(range(1,8),s):
            loads=[sum(g&(1<<v)!=0 for g in groups) for v in range(3)]
            if max(loads)>2:continue
            for d0 in product(*(range(3-d) for d in loads)):
                key=(d0,groups);domain.add(key);per_preload[d0]+=1;sponsor_counts[s]+=1
                row=actual[key];counts=[groups.count(g) for g in range(1,8)]
                assert row['random_multiplicities']==counts
                assert row['index']==sum(n*3**(6-i) for i,n in enumerate(counts))
                a0=bits(v for v,d in enumerate(d0) if d);initial=singleton_cost(a0)
                assert (row['A0'],row['initial'])==(a0,initial)
                costs=[];envelopes=[]
                rg=[g&~a0 for g in groups]
                increments=[singleton_cost(a0|g)-initial for g in rg]
                slack=[g.bit_count()-i for g,i in zip(rg,increments)]
                for selected in range(2**s):
                    present=[i for i in range(s) if selected&(1<<i)]
                    request=a0|joined(groups[i] for i in present)
                    cost=singleton_cost(request)
                    envelope=initial+sum(increments[i] for i in present)+sum(
                        max(0,min(slack[i],slack[j])-(rg[i]&rg[j]).bit_count())
                        for i,j in combinations(present,2))
                    assert initial<=cost<=envelope
                    costs.append(cost);envelopes.append(envelope);subset_count+=1
                assert row['subset_costs']==costs and row['subset_envelopes']==envelopes
                # Uniform polynomial from vertex-hit indicators, not subset
                # polynomial expansion used by the producer.
                coefficients=[0]*(s+1);coefficients[0]=initial
                for v in range(3):
                    if not a0&(1<<v):
                        degree=sum(bool(g&(1<<v)) for g in groups)
                        for k in range(1,degree+1):coefficients[k]+=(-1)**(k+1)*comb(degree,k)
                if not a0:
                    for k in range(1,s+1):coefficients[k]+=(-1)**k*comb(s,k)
                assert row['uniform_polynomial']==coefficients
                probabilities=[[p]*s for p in map(Fraction,('0','1/8','1/3','1/2','1'))]
                probabilities+=[[Fraction(i+1,s+2) for i in range(s)],
                   [Fraction((2*i+1)%7,7) for i in range(s)],
                   [Fraction(1,3) if i%2 else Fraction(1,2) for i in range(s)]]
                expected=[]
                for ps in probabilities:
                    mean=bound=Fraction(0)
                    for selected,cost in enumerate(costs):
                        weight=prod(p if selected&(1<<i) else 1-p for i,p in enumerate(ps))
                        mean+=weight*cost;bound+=weight*envelopes[selected]
                    indicator=Fraction(initial)
                    for v in range(3):
                        if not a0&(1<<v):indicator+=1-prod(1-ps[i] for i,g in enumerate(groups) if g&(1<<v))
                    if not a0:indicator+=-1+prod(1-p for p in ps)
                    assert indicator==mean<=bound
                    expected.append([str(mean),str(mean-initial),str(bound)]);control_count+=1
                assert row['means']==expected
    assert domain==set(actual) and subset_count==2899 and control_count==3688
    summary=next(r for r in rows if r['kind']=='singleton_summary')
    assert summary['rejections_by_preload']==[[list(d),2187-per_preload[d]] for d in product(range(3),repeat=3)]
    assert (summary['candidate_pairs'],summary['accepted'],summary['rejected'])==(59049,461,58588)
    assert {int(k):v for k,v in summary['sponsor_histogram'].items()}==sponsor_counts
    assert (summary['subset_costs'],summary['probability_controls'])==(2899,3688)
    report(kind='verified_singletons',patterns=461,candidates=59049,rejected=58588,
        subset_covers=subset_count,rational_probability_controls=control_count,
        independent_domain='1716 nondecreasing multisets followed by residual deterministic capacities')

@lru_cache(None)
def minimum_transversal(edge_masks):
    if not edge_masks:return 0
    assert 0 not in edge_masks
    first=min(edge_masks,key=int.bit_count)
    return 1+min(minimum_transversal(tuple(e for e in edge_masks if not e&(1<<v)))
                 for v in range(first.bit_length()) if first&(1<<v))

def forced_cost(edge_masks,take,ban=0):
    remaining=tuple(sorted({e&~ban for e in edge_masks if not e&take}))
    assert 0 not in remaining
    return take.bit_count()+minimum_transversal(remaining)

def defects(triples,hb,hq):
    eligible=[i for i in range(len(triples)) if not hq&(1<<i)]
    values=[]
    for size in range(len(eligible)+1):
        for chosen in combinations(eligible,size):
            neighbors=set().union(*(set(triples[i]) for i in chosen))
            value=size-sum(not hb&(1<<v) for v in neighbors)
            unseen=set(chosen);short=True
            while unseen:
                connected={unseen.pop()};before=set()
                while connected!=before:
                    before=connected.copy()
                    connected|={i for i in unseen if any(set(triples[i])&set(triples[j]) for j in connected)}
                    unseen-=connected
                short &= len(connected)<=2
            values.append((value,short))
    return max(v for v,_ in values),max(v for v,q in values if q)

def check_trees(rows):
    templates=(
       ((0,1,2),(0,3,4),(0,5,6)),((0,1,2),(0,3,4),(1,5,6)),
       ((0,1,2),(2,3,4),(4,5,6)),((0,1,2),(0,3,4),(0,5,6),(1,7,8)),
       ((0,1,2),(0,3,4),(1,5,6),(3,7,8)),((0,1,2),(0,3,4),(1,5,6),(2,7,8)))
    supplied=[r for r in rows if r['kind']=='tree'];assert len(supplied)==6
    total=0
    for index,(triples,row) in enumerate(zip(templates,supplied)):
        blocks=[list(range(3*b,3*b+3)) for b in range(2*len(triples)+1)]
        used=[0]*len(blocks);connectors=[]
        for triple in triples:
            edge=[]
            for b in triple:edge.append(blocks[b][used[b]]);used[b]+=1
            connectors.append(edge)
        assert (row['index'],row['triples'],row['blocks'],row['connectors'])==(index,list(map(list,triples)),blocks,connectors)
        # Visit vertices separately, retaining one explicit realizing load for
        # each state. Producer instead forms eight local subsets per block.
        states={(0,0):0}
        for v in range(3*len(blocks)):
            newly_hit=bits(i for i,e in enumerate(connectors) if v in e)
            after=states.copy()
            for (hb,hq),a in states.items():
                key=(hb|(1<<(v//3)),hq|newly_hit)
                candidate=a|(1<<v)
                if key not in after or candidate<after[key]:after[key]=candidate
            states=after
        table=[];edges=tuple(sorted(map(bits,blocks+connectors)))
        assert minimum_transversal(edges)==len(blocks)
        leaf=bits(b for b,d in enumerate(used) if d==1)
        assert row['leaf_blocks']==leaf
        for (hb,hq),a in sorted(states.items()):
            full,short=defects(triples,hb,hq)
            actual=forced_cost(edges,a)-len(blocks)
            assert actual==a.bit_count()-hb.bit_count()+full
            assert 0<=full-short<=1
            if len(triples)==3:
                if hq:assert full==short
                if full>short:assert hb&leaf==leaf and hq==0
            table.append([hb,hq,full,short])
        assert table==row['states']
        counts=Counter(full-short for _,_,full,short in table)
        assert {int(k):v for k,v in row['gap_counts'].items()}==counts
        total+=len(states)
        report(kind='verified_tree',index=index,states=len(states),gap_counts=dict(counts),
            method='vertex-state enumeration and exact forced minimum-cover oracle')
    assert total==21266
    report(kind='tree_summary',templates=6,reachable_states=total,
        empty_preload_cap='57/64',empty_preload_credit=str(Fraction(556)-600*Fraction(57,64)),
        connector_preload_gap=0,rank4_any_preload_credit=130)

def check_host(rows):
    r=next(row for row in rows if row['kind']=='actual_host')
    roots=(2,5,11,17,20)
    chain=[(3*b,3*b+1,3*b+2) for b in range(7)]+[(0,3,6),(7,9,12),(13,15,18)]
    seed=[(0,1,8),(2,3,4),(2,5,9),(0,3,6),(1,4,7)]
    gadget=seed.copy();terminal=[]
    for arm in range(6):
        u=10+6*arm;v=u+1;c=5+arm//2
        gadget.extend(((c,u,v),(u,u+2,u+3),(v,u+4,u+5)));terminal.extend((u,v))
    expected=list(chain);maps=[];centers=set();routes={}
    for i,root in enumerate(roots):
        m={v:(root if v==9 else 21+45*i+v-(v>9)) for v in range(46)};maps.append(m)
        expected.extend(tuple(m[v] for v in e) for e in gadget)
        for c,target in ((5,9),(6,0),(7,4)):
            centers.add(m[c]);routes[str(m[c])]=[m[target if e in seed[2:] else min(set(e)-{c})] for e in gadget if c in e]
    expected_set={tuple(sorted(e)) for e in expected}
    edges=[tuple(e) for e in r['edges']];edge_set={tuple(sorted(e)) for e in edges}
    assert len(edges)==len(edge_set)==125 and edge_set==expected_set
    assert r['routes']==routes and r['roots']==list(roots) and set(r['centers'])==centers
    values=r['values'];assert len(values)==len(set(values))==246 and all(type(x) is int for x in values)
    lookup={x:i for i,x in enumerate(values)};pair_sums=set();aps={}
    for a,b in combinations(range(246),2):
        total=values[a]+values[b];assert total not in pair_sums;pair_sums.add(total)
        if total%2==0 and total//2 in lookup:
            middle=lookup[total//2];assert middle not in aps
            aps[middle]=tuple(sorted((a,b,middle)))
    assert len(pair_sums)==30135 and len(aps)==125 and set(aps.values())==edge_set
    for a,b in combinations(edge_set,2):assert len(set(a)&set(b))<=1
    degree=Counter(v for e in edges for v in e)
    assert set(degree)==set(range(246)) and max(degree.values())==3
    assert {v for v,d in degree.items() if d==3}==centers
    assert all(len(set(e)&centers)<=1 for e in edges)
    reached={0}
    while True:
        more=set().union(reached,*(set(e) for e in edges if set(e)&reached))
        if more==reached:break
        reached=more
    assert len(reached)==246
    for c in centers:
        pairs=[tuple(v for v in e if v!=c) for e in edges if c in e]
        assert len(pairs)==3 and len(set().union(*map(set,pairs)))==6
        for chosen in product(*pairs):
            other=set().union(*map(set,pairs))-set(chosen)
            assert not (tuple(sorted(chosen)) in edge_set and tuple(sorted(other)) in edge_set)
    residual=[e for e in edges if not set(e)&centers]
    singles=[e for e in residual if set(e).isdisjoint(range(21))]
    assert len(residual)==80 and len(singles)==70
    assert len(set().union(*map(set,singles)))==210
    assert all(set(a).isdisjoint(b) for a,b in combinations(singles,2))
    # Each arm has disjoint terminal triples and costs exactly two outside
    # seed vertices, attained by the two spoke endpoints, for any seed state.
    assert len(terminal)==12 and len(set(terminal))==12
    full_profiles=[];residual_profiles=[]
    seed_masks=list(map(bits,seed));center_mask=bits((5,6,7))
    for root_present in (0,1):
        valid=[s for s in range(1024) if bool(s&(1<<9))==bool(root_present)]
        full_profiles.append(min(s.bit_count()-root_present+12 for s in valid if all(s&e for e in seed_masks)))
        residual_profiles.append(min(s.bit_count()-root_present+12 for s in valid
            if not s&center_mask and all(s&e for e in seed_masks[:2])))
    assert full_profiles==[15,14] and residual_profiles==[14,14]
    chain_masks=tuple(sorted(map(bits,chain)));root_mask=bits(roots)
    profiles=[]
    for s in range(32):
        take=bits(v for i,v in enumerate(roots) if s&(1<<i))
        profiles.append(forced_cost(chain_masks,take,root_mask^take))
    assert r['chain_exact_root_costs']==profiles
    tauR=min(profiles)+70
    tauH=min(c+sum(full_profiles[(s>>i)&1] for i in range(5)) for s,c in enumerate(profiles))
    assert (tauR,tauH)==(77,78)
    for name,wanted,es in (('cover_R',77,residual),('cover_H',78,edges)):
        cover=set(r[name]);assert len(cover)==len(r[name])==wanted and all(cover&set(e) for e in es)
        if name=='cover_R':assert cover.isdisjoint(centers)
    assert [r[k] for k in ('n','m','t','tau_R','tau_H','k','W')]==[246,125,15,77,78,14,4873]
    d0=sorted(m[5] for m in maps);random=sorted(centers-set(d0))
    assert r['deterministic']==d0 and r['random']==random
    outcomes=[];triples=((0,1,2),(2,3,4),(4,5,6))
    for selected in range(1024):
        present=d0+[c for i,c in enumerate(random) if selected&(1<<i)]
        request=set(v for c in present for v in routes[str(c)])
        a=bits(request&set(range(21)));assert a==root_mask
        hb=bits(v//3 for v in request if v<21)
        hq=bits(i for i,e in enumerate(chain[7:]) if request&set(e))
        full,short=defects(triples,hb,hq)
        exact_main=forced_cost(chain_masks,a)-7
        extra=0
        for e in singles:
            local=bits(i for i,v in enumerate(e) if v in request);extra+=singleton_cost(local)
        assert extra==0 and exact_main==1 and full-short==1
        short_cost=a.bit_count()-hb.bit_count()+short+extra
        assert short_cost==0
        outcomes.append([selected,exact_main+extra,short_cost,len(present)-exact_main-extra])
    assert r['outcomes']==outcomes
    means=[]
    for p in map(Fraction,('0','1/8','1/3','1/2','1')):
        saving=sum(Fraction(row[3])*prod(p if s&(1<<i) else 1-p for i in range(10)) for s,row in enumerate(outcomes))
        assert saving==4+10*p
        means.append([str(p),str(saving),str(1346+600*saving)])
    assert r['uniform_mean_saving_ledger']==means
    empty_active=0
    for s in range(32):
        a=bits(v for i,v in enumerate(roots) if s&(1<<i));hb=bits(v//3 for v in roots if a&(1<<v))
        f,c=defects(triples,hb,0);empty_active+=f-c
    assert empty_active==1 and r['no_preload_half_gap']=='1/32' and r['preloaded_gap']=='1'
    gamma=2*(88*21+53*10-300*7)+70*2*(88*3+53-300)
    true_ledger=gamma-106*15+600*(15-1);wrong_ledger=gamma-106*15+600*15
    assert true_ledger==r['all_deterministic_true_ledger']==2*r['W']==9746
    assert wrong_ledger==r['incorrect_initial_gap_dropped_ledger']==10346>2*r['W']
    assert r['residual_singletons']==70 and r['rank3_credit_after_long']=='-44'
    report(kind='verified_actual_host',n=246,m=125,t=15,tauR=77,tauH=78,W=4873,
        exact_pair_sums=30135,AP_edges_unique_middles=125,F7_center_stars=15,
        separator_patterns=32,seed_subsets=1024,hybrid_outcomes=1024,preloaded_gap='1',
        no_preload_half_gap='1/32',true_all_deterministic_ledger=true_ledger,
        false_initial_gap_dropped_ledger=wrong_ledger,
        geometry='pair-sum injection plus linearity imply (4,5); distinct AP middles imply hereditary edge bound')

def emit():
    rows=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()]
    assert len(rows)==471 and Counter(r['kind'] for r in rows)=={
       'singleton':461,'singleton_summary':1,'tree':6,'actual_host':1,'negative_controls':1,'summary':1}
    check_singletons(rows);check_trees(rows);check_host(rows)
    singleton_mean=Fraction(singleton_cost(3)+singleton_cost(7),2)
    assert singleton_mean==Fraction(3,2) and singleton_cost(3)==1
    nonpositive=tuple(sorted(map(bits,((0,1,2),(0,3,4)))))
    tau=minimum_transversal(nonpositive);initial=forced_cost(nonpositive,1<<1)-tau
    mean=Fraction(initial+forced_cost(nonpositive,(1<<1)|(1<<3))-tau,2)
    assert (tau,initial,mean,600*tau-123*5-159*2)==(1,1,1,-333)
    controls=next(r for r in rows if r['kind']=='negative_controls')
    assert controls=={'kind':'negative_controls','singleton':{'initial':'1','full_mean':'3/2','incremental_mean':'1/2'},
        'nonpositive':{'edges':[[0,1,2],[0,3,4]],'L':-333,'initial':'1','full_mean':'1','incremental_mean':'0'},
        'rank3_empty_cap':'57/64','rank3_empty_credit':'173/8','rank4_any_preload_credit':'130'}
    summary=rows[-1]
    for k,v in {'singleton_patterns':461,'singleton_subsets':2899,'probability_controls':3688,
                'tree_templates':6,'actual_host_outcomes':1024}.items():assert summary[k]==v
    report(kind='summary',local_patterns=461,subset_costs=2899,rational_controls=3688,
        tree_states=21266,host_outcomes=1024,initial_cost_controls=2,
        scope='independent AI computational checks of scoped supplied proof; no universal bound or human/formal certification')

if __name__=='__main__':
    runpy.run_path(str(ROOT/'scripts/rs0003_hybrid_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
