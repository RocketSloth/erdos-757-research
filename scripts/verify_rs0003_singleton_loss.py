#!/usr/bin/env python3
"""Independent multiset domain, all covers/subsets and probability polynomials."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import combinations,combinations_with_replacement
import json
from math import prod
from pathlib import Path
import runpy
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/verify_rs0003_singleton_loss.py'
INPUT='audits/phase28-rs0003-singleton-loss/atlas.jsonl'
INPUT_PIN='81bfbc86d46c27550bae19eb8ae3ba7bb6adccacefd29c814a9578610211c21d'
def vertices(mask):return frozenset(v for v in range(3) if mask&(1<<v))
def oracle_costs(n,edges):
    # Every vertex cover, not the producer's closed singleton cost.
    covers=[frozenset(v for v in range(n) if mask>>v&1) for mask in range(1<<n)
            if all(any(mask>>v&1 for v in e) for e in edges)]
    tau=min(map(len,covers))
    def cost(requested):return min(len(c) for c in covers if requested<=c)-tau
    return tau,cost
def convolution(a,b):
    result=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):result[i+j]+=x*y
    return result
def expectation(states,probabilities):
    answer=F(0)
    for selected,_,cost in states:
        weight=prod(probabilities[i] if selected>>i&1 else 1-probabilities[i] for i in range(len(probabilities)))
        answer+=cost*weight
    return answer
def formula(groups,probabilities):
    return sum(1-prod(1-p for g,p in zip(groups,probabilities,strict=True) if v in g) for v in range(3))-1+prod(1-p for p in probabilities)
def emit():
    # Imports no original/producer mathematical code or earlier audit helpers.
    rows=[json.loads(s) for s in (ROOT/INPUT).read_bytes().splitlines()]
    assert len(rows)==2207 and rows[-1]['kind']=='summary'
    base=rows[:2187]
    frontier=rows[2187:-1]
    assert len(frontier)==19 and all(r['kind']=='sharp_local_envelope' for r in frontier)
    independent=set()
    independent_candidates=0
    for s in range(7):
        for masks in combinations_with_replacement(range(1,8),s):
            independent_candidates+=1
            if all(sum(v in vertices(mask) for mask in masks)<=2 for v in range(3)):independent.add(masks)
    assert independent_candidates==1716 and len(independent)==100
    tau,cost=oracle_costs(3,((0,1,2),))
    assert tau==1
    counts=Counter()
    found=set()
    summaries=[]
    by_class=defaultdict(list)
    by_groups={}
    total_probability_cases=0
    max_half_gap=F(-1)
    max_indices=[]
    for index,row in enumerate(base):
        assert row['index']==index
        # Decode the base-three index without the producer's product iterator.
        value=index
        mult=[0]*7
        for j in reversed(range(7)):
            value,mult[j]=divmod(value,3)
        assert value==0 and row['multiplicities']==mult
        masks=tuple(mask for mask,m in enumerate(mult,1) for _ in range(m))
        groups=tuple(map(vertices,masks))
        d=[sum(v in g for g in groups) for v in range(3)]
        assert row['vertex_loads']==d
        counts['candidate_vectors']+=1
        if any(degree>2 for degree in d):
            assert row['kind']=='capacity_rejected'
            counts['capacity_rejected']+=1
            continue
        assert row['kind']=='pattern' and row['groups']==list(masks)
        found.add(masks)
        s,L,n2=len(groups),sum(map(len,groups)),sum(v==2 for v in d)
        I=sum(cost(g) for g in groups)
        savings=[len(g)-cost(g) for g in groups]
        J=sum(max(0,min(savings[i],savings[j])-len(groups[i]&groups[j])) for i,j in combinations(range(s),2))
        alpha=sum(max(0,len(a&b)-1) for a,b in combinations(groups,2))
        assert (s,L,n2,I,J,alpha)==tuple(row[k] for k in ('s','L','n2','I','J','alpha'))
        states=[]
        poly=[0]*7
        for selected in range(1<<s):
            union=frozenset(v for i,g in enumerate(groups) if selected>>i&1 for v in g)
            c=cost(union)
            mask=sum(1<<v for v in union)
            states.append([selected,mask,c])
            # Full independent expansion of each Bernoulli subset's weight.
            weight=[1]
            for i in range(s):weight=convolution(weight,[0,1] if selected>>i&1 else [1,-1])
            for k,w in enumerate(weight):poly[k]+=c*w
        assert row['subset_costs']==states and row['exact_polynomial']==poly
        quadratic=[0,I,J,0,0,0,0]
        gap=[a-b for a,b in zip(quadratic,poly,strict=True)]
        assert row['quadratic_polynomial']==quadratic and row['gap_polynomial']==gap
        # Also check the closed capacity form symbolically, separately from
        # both the producer's formula and the complete subset expansion.
        absent=[1]
        for _ in range(s):absent=convolution(absent,[1,-1])
        closed=(absent+[0]*7)[:7]
        closed[0]-=1;closed[1]+=L;closed[2]-=n2
        assert closed==poly
        probabilities=[[p]*s for p in (F(0),F(1,8),F(1,3),F(1,2),F(1))]
        probabilities.extend([[F(i+1,s+1) for i in range(s)],
                              [F(0) if i%3==0 else F(1) if i%3==1 else F(1,3) for i in range(s)],
                              [F(s-i,s+1) for i in range(s)]])
        expected_values=[]
        for ps in probabilities:
            exact=expectation(states,ps)
            assert exact==formula(groups,ps)
            coarse=sum(p*cost(g) for p,g in zip(ps,groups,strict=True))
            coarse+=sum(ps[i]*ps[j]*max(0,min(savings[i],savings[j])-len(groups[i]&groups[j])) for i,j in combinations(range(s),2))
            overlap=sum(ps[i]*ps[j]*max(0,len(groups[i]&groups[j])-1) for i,j in combinations(range(s),2))
            tail=F(0)
            for selected,_,_ in states:
                N=selected.bit_count()
                weight=prod(ps[i] if selected>>i&1 else 1-ps[i] for i in range(s))
                tail+=(N*(N-1)//2-N+int(N>0))*weight
            assert coarse-exact==overlap+tail>=0
            expected_values.append(str(exact))
            total_probability_cases+=1
        half=expectation(states,[F(1,2)]*s)
        half_coarse=F(I,2)+F(J,4)
        assert row['half_exact']==str(half) and row['half_quadratic']==str(half_coarse)
        half_gap=half_coarse-half
        if half_gap>max_half_gap:max_half_gap,max_indices=half_gap,[index]
        elif half_gap==max_half_gap:max_indices.append(index)
        counts['patterns']+=1
        counts['sponsor_subsets']+=len(states)
        by_class[s,L].append(row)
        by_groups[masks]=row
        summaries.append({'kind':'verified_pattern','index':index,'groups':masks,'s':s,'L':L,'n2':n2,'I':I,'J':J,
                          'alpha':alpha,'subset_count':len(states),'exact_polynomial':poly,'expected_values':expected_values,
                          'probability_vectors':'uniform0,1/8,1/3,1/2,1; increasing; mixed0/1/third; decreasing'})
    assert found==independent and dict(counts)==rows[-1]['counts']
    assert set(by_class)=={(0,0)}|{(s,L) for s in range(1,7) for L in range(s,min(3*s,6)+1)}
    assert {(entry['s'],entry['L']) for entry in frontier}==set(by_class)
    assert rows[-1]['sharp_parameter_classes']==len(by_class)==19
    for entry in frontier:
        s,L=entry['s'],entry['L']
        patterns=by_class[s,L]
        minimum=min(p['n2'] for p in patterns)
        witnesses=[p['index'] for p in patterns if p['n2']==minimum]
        assert entry['minimum_n2']==minimum==max(0,L-3)
        assert entry['pattern_count']==len(patterns) and entry['witness_indices']==witnesses
        best=next(p['exact_polynomial'] for p in patterns if p['index']==witnesses[0])
        assert entry['maximum_expected_cost_polynomial']==best
        for p in patterns:
            delta=[a-b for a,b in zip(best,p['exact_polynomial'],strict=True)]
            assert delta==[0,0,p['n2']-minimum,0,0,0,0]
    assert max_half_gap==F(111,64) and max_indices==[1998]
    assert rows[-1]['maximum_half_quadratic_gap']==str(max_half_gap) and rows[-1]['max_gap_indices']==max_indices
    for summary in summaries:print(json.dumps(summary,sort_keys=True))
    # Preserve the exact higher-order, duplicate, dependence and capacity controls.
    cubic=by_groups[(1,2,4)]
    assert cubic['exact_polynomial']==[0,0,3,-1,0,0,0]
    assert cubic['half_exact']=='5/8' and cubic['half_quadratic']=='3/4'
    assert by_groups[(1,1)]['exact_polynomial']==[0]*7
    assert by_groups[(1,2)]['exact_polynomial']==[0,0,1,0,0,0,0]
    assert by_groups[(3,3)]['exact_polynomial']==[0,2,-1,0,0,0,0]
    correlated=F(1,2)*cost(frozenset((0,1)))+F(1,2)*cost(frozenset())
    independent_mean=formula((frozenset((0,)),frozenset((1,))),(F(1,2),F(1,2)))
    assert correlated==F(1,2)!=independent_mean==F(1,4)
    # Three identical singleton requests violate vertex capacity. Their true
    # cost/gap0 differs from the capacity-two decomposition's tail1/8.
    badgroups=(frozenset((0,)),)*3
    badexact=formula(badgroups,[F(1,2)]*3)
    assert badexact==0
    putative_tail=F(1,8)
    assert putative_tail!=badexact
    nt,nc=oracle_costs(5,((0,1,2),(0,3,4)))
    assert nt==1 and nc(frozenset((1,)))==nc(frozenset((3,)))==nc(frozenset((1,3)))==1
    nonpositive_mean=F(1,4)*(nc(frozenset())+nc(frozenset((1,)))+nc(frozenset((3,)))+nc(frozenset((1,3))))
    assert nonpositive_mean==F(3,4)<1
    print(json.dumps({'kind':'controls','cubic_exact':'3p^2-p^3','duplicate_same_vertex':'0','distinct_vertex_pair':'p^2',
                      'repeated_two_vertex_group':'2p-p^2','dependent_actual':'1/2','independence_formula':'1/4',
                      'out_of_capacity_true_gap':'0','out_of_capacity_putative_tail':str(putative_tail),
                      'nonpositive_two_edge_exact':str(nonpositive_mean),'nonpositive_envelope':'1','nonpositive_L':-333},sort_keys=True))
    print(json.dumps({'kind':'summary','counts':dict(counts),'independent_multiset_candidates':independent_candidates,
                      'sharp_parameter_classes':len(by_class),'probability_evaluations':total_probability_cases,
                      'maximum_half_quadratic_gap':str(max_half_gap),'max_gap_indices':max_indices,
                      'review':'scoped proof supplied/AI checks; distinct review pending; no full-host/pool/universal conclusion'},sort_keys=True))
if __name__=='__main__':
    runpy.run_path(str(ROOT/'scripts/rs0003_singleton_io.py'))['run'](SELF,emit,{INPUT:INPUT_PIN},'independent')
