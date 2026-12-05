#!/usr/bin/env python3
"""Four explicit integer hosts, all routed outcomes and exact cover factors."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations,product
from math import prod
from pathlib import Path
import json
import runpy

ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/construct_rs0003_gap_attainment.py'
def mask(vs):return sum(1<<v for v in set(vs))
def emit_row(**r):print(json.dumps(r,sort_keys=True))

def build(kind,completed,repeat=False):
    triples=((0,1,2),(0,3,4),(0,5,6)) if kind=='star' else ((0,1,2),(2,3,4),(4,5,6))
    blocks=[tuple(range(3*b,3*b+3)) for b in range(7)];used=Counter();cs=[]
    for t in triples:cs.append(tuple(blocks[b][used[b]] for b in t));used.update(t)
    pending=list(blocks[1:])+cs;assigned={0:0,1:1,2:2}
    while pending:
        e=next(e for e in pending if len(set(e)&assigned.keys())==1);pending.remove(e)
        old=next(v for v in e if v in assigned);u,v=sorted(set(e)-assigned.keys())
        assigned[u]=10*(max(assigned.values())+1);assigned[v]=2*assigned[u]-assigned[old]
    values=[2*assigned[v] for v in range(21)];edges=list(blocks)+cs
    leaves=[b for b,d in sorted(used.items()) if d==1];connector_vertices=set(v for e in cs for v in e)
    private={b:sorted(set(blocks[b])-connector_vertices) for b in leaves}
    B=100*(max(values)+1);values.extend(2*B**(a+1) for a in range(8));routes={};spokes=[]
    matchings=({0,1},{0,1} if repeat else {0,2},{0,3})
    for a in range(8):
        c=21+a;group=leaves[:3] if a<4 else leaves[3:];picks=[]
        for j,b in enumerate(group):
            v=private[b][0 if a%4 in matchings[j] else 1];f=len(values)
            assert (values[c]+values[v])%2==0
            values.append((values[c]+values[v])//2);edges.append((c,v,f));spokes.append((c,v,f));picks.append(v)
        if len(group)==2:
            u=len(values);new=10*(max(values)+1);values.extend((new,2*new-values[c]))
            edges.append((c,u,u+1));spokes.append((c,u,u+1));picks.append(u)
        routes[c]=picks
    bare_n=len(values);fresh=list(range(29,bare_n));attachments=[]
    if completed:
        for f in fresh:
            u=len(values);new=10*(max(values)+1);values.extend((new,2*new-values[f]))
            edges.append((f,u,u+1));attachments.append((f,u,u+1))
    return dict(template=kind,completed=completed,values=[v+1 for v in values],edges=edges,centers=list(range(21,29)),
        routes=routes,triples=triples,blocks=blocks,connectors=cs,leaves=leaves,private=private,
        bare_n=bare_n,fresh=fresh,spokes=spokes,attachments=attachments)

@cache
def cover(edges):
    if not edges:return (0,0)
    e=min(edges,key=int.bit_count);options=[]
    for v in range(e.bit_length()):
        if e>>v&1:
            n,a=cover(tuple(f for f in edges if not f&(1<<v)));options.append((n+1,a|(1<<v)))
    return min(options)

def exact_core(edges,a):
    n,chosen=cover(tuple(sorted(e for e in edges if not e&a)))
    return n+a.bit_count(),a|chosen

def hall(triples,hb,hq):
    values=[]
    for s in range(8):
        if s&hq:continue
        selected=[i for i in range(3) if s>>i&1];neighbors=set(v for i in selected for v in triples[i])
        d=len(selected)-sum(not hb>>v&1 for v in neighbors)
        short=len(selected)<3
        values.append((d,short))
    return max(d for d,_ in values),max(d for d,q in values if q)

def geometry(r):
    x=r['values'];edges={tuple(sorted(e)) for e in r['edges']};sums=set();aps={};where={v:i for i,v in enumerate(x)}
    assert len(x)==len(where) and min(x)>0 and len(edges)==len(r['edges'])
    for i,j in combinations(range(len(x)),2):
        s=x[i]+x[j];assert s not in sums;sums.add(s)
        if s%2==0 and s//2 in where:
            middle=where[s//2];assert middle not in aps;aps[middle]=tuple(sorted((i,j,middle)))
    assert set(aps.values())==edges
    assert all(len(set(a)&set(b))<=1 for a,b in combinations(edges,2))
    degree=Counter(v for e in edges for v in e);assert set(degree)==set(range(len(x))) and max(degree.values())==3
    T=set(r['centers']);assert all(degree[v]==3 for v in T) and all(len(set(e)&T)<=1 for e in edges)
    reached={0}
    while True:
        more=set().union(reached,*(set(e) for e in edges if reached&set(e)))
        if more==reached:break
        reached=more
    assert len(reached)==len(x)
    degree3=sorted(v for v,d in degree.items() if d==3)
    for c in degree3:
        pairs=[tuple(v for v in e if v!=c) for e in edges if c in e]
        for choice in product(*pairs):
            other=set().union(*map(set,pairs))-set(choice)
            assert not (tuple(sorted(choice)) in edges and tuple(sorted(other)) in edges)
    adjacency=[]
    for v in degree3:adjacency.append(mask(i for i,w in enumerate(degree3) if w!=v and any(v in e and w in e for e in edges)))
    @cache
    def alpha(s):
        if not s:return 0
        v=(s&-s).bit_length()-1;rest=s&~(1<<v)
        return max(alpha(rest),1+alpha(rest&~adjacency[v]))
    assert alpha((1<<len(degree3))-1)==8
    assert all(any(v in e and set(e)&T for e in edges) for v in set(degree3)-T)
    return dict(pair_sums=len(sums),AP_edges=len(aps),degree3_vertices=degree3,maximum_selected_degree3=8,
        largest_coordinate_digits=max(len(str(v)) for v in x))

def analyze(r):
    stats=geometry(r);core=tuple(sorted(map(mask,r['blocks']+r['connectors'])));core_tau,core_cover=cover(core)
    assert core_tau==7
    completed=r['completed'];T=set(r['centers']);residual=[e for e in r['edges'] if not set(e)&T]
    expected_residual=r['blocks']+r['connectors']+r['attachments'];assert set(map(mask,residual))==set(map(mask,expected_residual))
    tau_R=7+(len(r['fresh']) if completed else 0);outcomes=[]
    for d in range(256):
        requested=set(v for i,c in enumerate(r['centers']) if d>>i&1 for v in r['routes'][c])
        a=mask(v for v in requested if v<21);forced,witness=exact_core(core,a);e_core=forced-7
        hb=mask(v//3 for v in requested if v<21);hq=mask(i for i,e in enumerate(r['connectors']) if set(e)&requested)
        full,short=hall(r['triples'],hb,hq);assert e_core==a.bit_count()-hb.bit_count()+full
        other=sum(max(0,len(requested&set(e))-1) for e in r['attachments']) if completed else len(requested-set(range(21)))
        e=e_core+other;c=a.bit_count()-hb.bit_count()+short+other
        gap=e-c;assert gap==bool(d&15 and d&240)
        outcomes.append([d,a,e,c,gap,d.bit_count()-e,witness,other])
    best=max(row[5] for row in outcomes);best_masks=[row[0] for row in outcomes if row[5]==best]
    tau_H=tau_R if completed else 15-best
    rcover={v for v in range(21) if core_cover>>v&1}|(set(r['fresh']) if completed else set())
    if completed:hcover=rcover.copy()
    else:
        chosen=outcomes[best_masks[0]];d=chosen[0]
        hcover={v for v in range(21) if chosen[6]>>v&1}|{c for i,c in enumerate(r['centers']) if not d>>i&1}
        hcover|={v for i,c in enumerate(r['centers']) if d>>i&1 for v in r['routes'][c] if v>=21}
    assert len(rcover)==tau_R and all(set(e)&rcover for e in residual)
    assert len(hcover)==tau_H and all(set(e)&hcover for e in r['edges'])
    n,m=len(r['values']),len(r['edges']);k=8-(tau_H-tau_R);W=88*n+53*m-300*tau_H
    wanted={('star',False):(53,34,7,14,1,2266),('star',True):(101,58,31,31,8,2662),
            ('path',False):(57,34,7,14,1,2618),('path',True):(113,62,35,35,8,2730)}
    assert (n,m,tau_R,tau_H,k,W)==wanted[r['template'],completed]
    gamma=556+len(r['fresh'])*(34 if completed else 176);base=gamma-106*8
    efull=F(sum(row[2] for row in outcomes),256);eshort=F(sum(row[3] for row in outcomes),256)
    pi=efull-eshort;assert pi==F(225,256) and 556-600*pi==F(917,32)
    ledger=base+600*(4-efull);assert 2*W==base+600*k and ledger<=2*W
    alternative={c:[min(v for v in e if v!=c and v>=21) for e in r['spokes'] if c in e] for c in r['centers']}
    alt_requests={v for ps in alternative.values() for v in ps}
    alt_extra=sum(max(0,len(alt_requests&set(e))-1) for e in r['attachments']) if completed else len(alt_requests)
    alt_ledger=base+600*(8-alt_extra)
    if completed:assert alt_extra==0 and alt_ledger==2*W
    probes=[[p]*8 for p in (F(0),F(1,8),F(1,3),F(1,2),F(1))]+[
        [F(i+1,18) for i in range(8)],[F(1,2) if i%2 else F(1,3) for i in range(8)],
        [F(0) if i<4 else F(1,2) for i in range(8)]]
    controls=[]
    for ps in probes:
        weights=[prod(ps[i] if d>>i&1 else 1-ps[i] for i in range(8)) for d in range(256)]
        full_mean=sum(w*row[2] for w,row in zip(weights,outcomes));short_mean=sum(w*row[3] for w,row in zip(weights,outcomes))
        gap=(1-prod(1-p for p in ps[:4]))*(1-prod(1-p for p in ps[4:]))
        assert full_mean-short_mean==gap
        bound=base+600*(sum(ps)-full_mean);assert bound<=2*W
        controls.append({'probabilities':list(map(str,ps)),'full':str(full_mean),'short':str(short_mean),'gap':str(gap),'ledger':str(bound)})
    r.update(kind='host',n=n,m=m,t=8,tau_R=tau_R,tau_H=tau_H,k=k,W=W,geometry=stats,
       outcomes=outcomes,cover_R=sorted(rcover),cover_H=sorted(hcover),fixed_route_best_saving=best,
       fixed_route_best_masks=best_masks,gamma_R=gamma,ledger_base=base,
       half_full_cost=str(efull),half_short_cost=str(eshort),half_gap=str(pi),half_ledger=str(ledger),
       fixed_best_ledger=str(base+600*best),alternative_routes=alternative,
       alternative_all_center_extra=alt_extra,alternative_all_center_ledger=str(alt_ledger),probability_controls=controls)
    return r

def emit():
    for template in ('star','path'):
        for completed in (False,True):emit_row(**analyze(build(template,completed)))
    bad=build('star',False,True);x=bad['values'];pairs={};collision=None
    for i,j in combinations(range(len(x)),2):
        s=x[i]+x[j]
        if s in pairs:collision=(pairs[s],(i,j));break
        pairs[s]=(i,j)
    assert collision is not None
    four=sorted(set(v for p in collision for v in p));assert len(four)==4
    distances=sorted({abs(x[i]-x[j]) for i,j in combinations(four,2)});assert len(distances)<5
    path=build('path',False);extra=[e for e in path['spokes'] if e[1]>=21]
    remaining=[e for e in path['edges'] if e not in extra];removed=set(v for e in extra for v in e[1:])
    degree=Counter(v for e in remaining for v in e)
    assert len(removed)==8 and len(degree)==49 and len(remaining)==30
    assert [degree[c] for c in path['centers']]==[3]*4+[2]*4
    emit_row(kind='negative_controls',repeated_matching_values=x,repeated_matching_edges=bad['edges'],
       equal_sum_pairs=collision,bad_four_labels=four,bad_four_distances=distances,
       missing_third_spokes={'removed_edges':extra,'n':49,'m':30,'selected_degrees':[3]*4+[2]*4})
    emit_row(kind='summary',hosts=4,star_sizes=[53,101],path_sizes=[57,113],actual_gap='225/256',
        all_positive_residual_hosts=2,center_subsets=1024,
        scope='actual integer-host conditional sharp-gap attainment; positive W and alternative pool certificates, no universal density')

if __name__=='__main__':
    runpy.run_path(str(ROOT/'scripts/rs0003_attainment_io.py'))['run'](SELF,emit,{},'certificates')
