#!/usr/bin/env python3
"""Graph-vertex subset matchings and generic edge-cover counterchecks."""
from pathlib import Path
from functools import cache
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_matching_unions.py';SOURCE='audits/phase28-rs0003-minimum-cover-unions/certificates.jsonl'
def say(**r):print(json.dumps(r,sort_keys=True))
@cache
def matching(adj,mask):
    if not mask:return ()
    vs=[v for v in range(len(adj)) if mask>>v&1];v=min(vs,key=lambda v:(-(adj[v]&mask).bit_count(),v));rest=mask^(1<<v);choices=[matching(adj,rest)];neighbors=adj[v]&rest
    while neighbors:
        b=neighbors&-neighbors;neighbors^=b;w=b.bit_length()-1;choices.append(tuple(sorted((*matching(adj,rest^b),tuple(sorted((v,w)))))))
    return min(choices,key=lambda M:(-len(M),M))
def clean(es):return tuple(sorted(set(tuple(sorted(e)) for e in es)))
@cache
def cover(es):
    if not es:return ()
    if () in es:return None
    e=min(es,key=lambda e:(len(e),e));choices=[]
    for v in e:
        C=cover(tuple(f for f in es if v not in f))
        if C is not None:choices.append(tuple(sorted((*C,v))))
    return min(choices,key=lambda C:(len(C),C)) if choices else None
def pair_cover(es,M,deleted=()):
    C=set();hit=set(deleted)
    for i,j in M:C.add(min(set(es[i])&set(es[j])));hit|={i,j}
    for i,e in enumerate(es):
        if i not in hit:C.add(min(e))
    return sorted(C)
def emit():
    source=[json.loads(s) for s in (ROOT/SOURCE).read_bytes().splitlines()];components=[r for r in source if r['kind']=='component'];eligible=high=eq=hq=0;basebad=pointbad=unionbad=epsilonbad=forcebad=negative=0;gap_hist=Counter();examples=[];maxm=0
    for c in components:
        V=set(c['vertices'])-{c['boundary']};support=c['support'];tag=[(d['center'],tuple(d['edge'])) for d in c['constraints']]
        for a,row in enumerate(c['profiles']):
            S={t for j,t in enumerate(support) if a>>j&1};es=clean(e for k,e in tag if c['boundary'] not in e and (k is None or k in S));assert [list(e) for e in es]==row['E0'];degree=Counter(v for e in es for v in e);d=max(degree.values(),default=0);low=d<=2;eligible+=low;high+=not low;m=len(es);maxm=max(maxm,m);J=[(i,j) for i in range(m) for j in range(i+1,m) if set(es[i])&set(es[j])];adj=tuple(sum(1<<j for j in range(m) if j!=i and set(es[i])&set(es[j])) for i in range(m));allmask=(1<<m)-1;M=matching(adj,allmask);nu=len(M);pred_tau=m-nu;C=pair_cover(es,M);assert all(set(e)&set(C) for e in es) and len(C)<=pred_tau
            actual=row['tau_E0'];U=set(row['minimum_cover_union']);actualcover=row['minimum_cover'];assert len(actualcover)==actual and all(set(e)&set(actualcover) for e in es)
            if low:assert pred_tau==actual==len(C)
            else:generic=cover(es);assert generic is not None and len(generic)==actual
            gap=pred_tau-actual;assert gap>=0;gap_hist[gap]+=1;basebad+=not low and bool(gap);points=[];claimed=set();pbad=ubad=fbad=neg=0
            for q in row['forced_points']:
                v=q['point'];B=[i for i,e in enumerate(es) if v in e];deleted=sum(1<<i for i in B);Md=matching(adj,allmask^deleted);nud=len(Md);pred_excess=1-len(B)+nu-nud;pred_force=1+m-len(B)-nud;actual_force=q['tau_forced'];actual_excess=actual_force-actual;claim=pred_excess==0
                if claim:claimed.add(v)
                forcedcover=sorted(set(pair_cover(es,Md,B))|{v});assert v in forcedcover and all(set(e)&set(forcedcover) for e in es) and len(forcedcover)<=pred_force
                if low:assert pred_excess==actual_excess and pred_force==actual_force==len(forcedcover) and claim==(v in U);eq+=1
                else:
                    generic=cover(tuple(e for e in es if v not in e));assert generic is not None and 1+len(generic)==actual_force;hq+=1;pbad+=pred_excess!=actual_excess;ubad+=claim!=(v in U);fbad+=pred_force!=actual_force;neg+=pred_excess<0
                points.append(dict(point=v,B=B,nu_deleted=nud,matching_deleted=Md,predicted_excess=pred_excess,actual_excess=actual_excess,predicted_forced_tau=pred_force,actual_forced_tau=actual_force,matching_union_claim=claim,actual_union_member=v in U,forced_pair_cover=forcedcover))
            unsafe_epsilon=int(row['active_incident'] and not claimed&set(row['D']));ebad=unsafe_epsilon!=row['epsilon']
            if low:assert claimed==U and not ebad
            else:pointbad+=pbad;unionbad+=ubad;forcebad+=fbad;negative+=neg;epsilonbad+=ebad
            r=dict(kind='state',tid=c['tid'],boundary=c['boundary'],cid=c['cid'],activation=a,vertices=sorted(V),E0=[list(e) for e in es],maximum_point_degree=d,matching_eligible=low,J_edges=J,nu=nu,matching=M,pair_cover=C,predicted_tau=pred_tau,actual_tau=actual,actual_cover=actualcover,actual_U=sorted(U),matching_claimed_U=sorted(claimed),active_incident=row['active_incident'],D=row['D'],actual_epsilon=row['epsilon'],unsafe_epsilon=unsafe_epsilon,point_certificates=points,unsafe_excess_mismatches=pbad,unsafe_membership_mismatches=ubad,unsafe_forced_tau_mismatches=fbad,unsafe_negative_excesses=neg);say(**r)
            if not low and (gap or pbad or ebad) and len(examples)<10:examples.append([c['tid'],c['boundary'],c['cid'],a])
    assert eligible==1921 and high==589 and eq+hq==38780
    control=clean([[0,1],[0,2],[0,3]]);adj=(6,5,3);M=matching(adj,7);generic=cover(control);assert len(M)==1 and generic==(0,);say(kind='control',E0=control,nu=1,matching=M,actual_tau=1,predicted_tau=2,queried_point=0,B=[0,1,2],predicted_excess=-1,actual_excess=0,scope='auxiliary degree3 constraints,not source arithmetic realization')
    say(kind='unsafe_example_keys',keys=examples)
    say(kind='summary',local_states=eligible+high,eligible_states=eligible,higher_degree_states=high,eligible_point_queries=eq,higher_degree_point_queries=hq,higher_degree_base_tau_mismatches=basebad,higher_degree_forced_tau_mismatches=forcebad,higher_degree_excess_mismatches=pointbad,higher_degree_union_membership_mismatches=unionbad,higher_degree_epsilon_mismatches=epsilonbad,higher_degree_negative_predicted_excesses=negative,pair_upper_gap_histogram={str(k):v for k,v in gap_hist.items()},maximum_constraints=maxm,matching_vertex_subset_states=matching.cache_info().currsize,generic_edge_cover_states=cover.cache_info().currsize,full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='conditional degree-two matching certificates;degree3 rows generic-rechecked and unsafe extrapolations classified,not whole-host lower bounds')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_matching_unions_io.py'))['run'](SELF,emit,{},'certificates')
