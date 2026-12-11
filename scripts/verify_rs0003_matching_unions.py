#!/usr/bin/env python3
"""Independent graph-edge matching recursion and optimal-family vertex covers."""
from pathlib import Path
from functools import cache
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_matching_unions.py';SOURCE='audits/phase28-rs0003-minimum-cover-unions/certificates.jsonl';CERT='audits/phase28-rs0003-matching-unions/certificates.jsonl';CERT_PIN='69000722ee2b13a2202ca407a84ff1a35eb2aa9b0ae7d6ea29346eab1b4371b4'
def say(**r):print(json.dumps(r,sort_keys=True))
@cache
def match_edges(es):
    if not es:return ()
    degree=Counter(v for e in es for v in e);e=min(es,key=lambda e:(-sum(degree[v] for v in e),e));without=match_edges(tuple(f for f in es if f!=e));with_e=tuple(sorted((*match_edges(tuple(f for f in es if not set(f)&set(e))),e)));return min([without,with_e],key=lambda M:(-len(M),M))
def simplify(es):
    ss={tuple(sorted(set(e))) for e in es};return tuple(sorted(e for e in ss if not any(set(f)<set(e) for f in ss)))
@cache
def optimum(es):
    if not es:return 0,(),()
    if () in es:return None
    F={e[0] for e in es if len(e)==1}
    if F:
        r=optimum(simplify(e for e in es if not set(e)&F));return None if r is None else (len(F)+r[0],tuple(sorted(F|set(r[1]))),tuple(sorted(F|set(r[2]))))
    degree=Counter(v for e in es for v in e);v=min(degree,key=lambda v:(-degree[v],v));a=optimum(simplify(e for e in es if v not in e));b=optimum(simplify(set(e)-{v} for e in es));choices=[]
    if a is not None:choices.append((1+a[0],tuple(sorted((*a[1],v))),tuple(sorted((*a[2],v)))))
    if b is not None:choices.append(b)
    if not choices:return None
    cost=min(r[0] for r in choices);best=[r for r in choices if r[0]==cost];return cost,min(r[1] for r in best),tuple(sorted(set().union(*(set(r[2]) for r in best))))
def check_matching(M,J,deleted=()):
    pairs=list(map(tuple,M));flat=[v for p in pairs for v in p];assert len(flat)==len(set(flat)) and all(p in J and not set(p)&set(deleted) for p in pairs)
def valid(C,es,V):return len(C)==len(set(C)) and set(C)<=set(V) and all(set(e)&set(C) for e in es)
def emit():
    source=[json.loads(s) for s in (ROOT/SOURCE).read_bytes().splitlines()];data=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];states={(r['tid'],r['boundary'],r['cid'],r['activation']):r for r in data if r['kind']=='state'};summary=data[-1];eligible=high=eq=hq=0;basebad=forcebad=excessbad=unionbad=epsbad=negative=0;gaps=Counter();examples=[];total=0
    for c in (r for r in source if r['kind']=='component'):
        V=set(c['vertices'])-{c['boundary']};tag=[(d['center'],tuple(d['edge'])) for d in c['constraints']]
        for a,p in enumerate(c['profiles']):
            key=(c['tid'],c['boundary'],c['cid'],a);r=states[key];S={t for j,t in enumerate(c['support']) if a>>j&1};es=tuple(sorted({tuple(sorted(e)) for center,e in tag if c['boundary'] not in e and (center is None or center in S)}));assert r['E0']==[list(e) for e in es]==p['E0'] and r['vertices']==sorted(V);degree=Counter(v for e in es for v in e);maximum=max(degree.values(),default=0);low=maximum<=2;assert r['matching_eligible']==low and r['maximum_point_degree']==maximum;eligible+=low;high+=not low;m=len(es);J=tuple((i,j) for i in range(m) for j in range(i+1,m) if set(es[i])&set(es[j]));M=match_edges(J);nu=len(M);assert r['J_edges']==[list(e) for e in J] and r['nu']==nu;check_matching(r['matching'],J);assert len(r['matching'])==nu and r['predicted_tau']==m-nu
            actual=p['tau_E0'];U=set(p['minimum_cover_union']);assert r['actual_tau']==actual and r['actual_U']==sorted(U) and valid(r['actual_cover'],es,V) and len(r['actual_cover'])==actual and valid(r['pair_cover'],es,V) and len(r['pair_cover'])<=m-nu
            if low:assert m-nu==actual==len(r['pair_cover'])
            else:
                generic=optimum(simplify(es));assert generic is not None and generic[0]==actual and set(generic[2])==U
            gap=m-nu-actual;assert gap>=0;gaps[gap]+=1;basebad+=not low and bool(gap);pointbad=memberbad=forcedbad=neg=0;claim=set();assert [q['point'] for q in r['point_certificates']]==sorted(V)
            source_points={q['point']:q for q in p['forced_points']}
            for q in r['point_certificates']:
                v=q['point'];B=[i for i,e in enumerate(es) if v in e];Jd=tuple(e for e in J if not set(e)&set(B));Md=match_edges(Jd);nud=len(Md);check_matching(q['matching_deleted'],J,B);assert len(q['matching_deleted'])==nud==q['nu_deleted'] and q['B']==B
                pred=1-len(B)+nu-nud;forced=1+m-len(B)-nud;expected=source_points[v]['tau_forced'];actual_excess=expected-actual;membership=pred==0
                assert q['predicted_excess']==pred and q['predicted_forced_tau']==forced and q['actual_excess']==actual_excess and q['actual_forced_tau']==expected and q['matching_union_claim']==membership and q['actual_union_member']==(v in U) and v in q['forced_pair_cover'] and valid(q['forced_pair_cover'],es,V) and len(q['forced_pair_cover'])<=forced
                assert v in source_points[v]['cover'] and valid(source_points[v]['cover'],es,V) and len(source_points[v]['cover'])==expected
                if membership:claim.add(v)
                if low:assert pred==actual_excess and forced==expected==len(q['forced_pair_cover']) and membership==(v in U);eq+=1
                else:
                    generic=optimum(simplify(e for e in es if v not in e));assert generic is not None and 1+generic[0]==expected;hq+=1;pointbad+=pred!=actual_excess;memberbad+=membership!=(v in U);forcedbad+=forced!=expected;neg+=pred<0
            unsafe=int(p['active_incident'] and not claim&set(p['D']));assert r['matching_claimed_U']==sorted(claim) and r['active_incident']==p['active_incident'] and r['D']==p['D'] and r['actual_epsilon']==p['epsilon'] and r['unsafe_epsilon']==unsafe and r['unsafe_excess_mismatches']==pointbad and r['unsafe_membership_mismatches']==memberbad and r['unsafe_forced_tau_mismatches']==forcedbad and r['unsafe_negative_excesses']==neg
            if low:assert claim==U and unsafe==p['epsilon']
            else:forcebad+=forcedbad;excessbad+=pointbad;unionbad+=memberbad;epsbad+=unsafe!=p['epsilon'];negative+=neg
            if not low and (gap or pointbad or unsafe!=p['epsilon']) and len(examples)<10:examples.append(list(key))
            total+=1;say(kind='state_checked',tid=c['tid'],boundary=c['boundary'],cid=c['cid'],activation=a,eligible=low,nu=nu,actual_tau=actual,pair_upper_gap=gap,unsafe_membership_mismatches=memberbad)
    assert total==len(states)==2510 and eligible==1921 and high==589 and eq+hq==38780
    control=next(r for r in data if r['kind']=='control');es=tuple(map(tuple,control['E0']));J=tuple((i,j) for i in range(len(es)) for j in range(i+1,len(es)) if set(es[i])&set(es[j]));generic=optimum(simplify(es));assert len(match_edges(J))==control['nu']==1 and generic[0]==control['actual_tau']==1 and len(es)-len(match_edges(J))==control['predicted_tau']==2 and control['predicted_excess']==-1 and control['actual_excess']==0;check_matching(control['matching'],J)
    assert next(r for r in data if r['kind']=='unsafe_example_keys')['keys']==examples
    for name,value in [('eligible_states',eligible),('higher_degree_states',high),('eligible_point_queries',eq),('higher_degree_point_queries',hq),('higher_degree_base_tau_mismatches',basebad),('higher_degree_forced_tau_mismatches',forcebad),('higher_degree_excess_mismatches',excessbad),('higher_degree_union_membership_mismatches',unionbad),('higher_degree_epsilon_mismatches',epsbad),('higher_degree_negative_predicted_excesses',negative)]:assert summary[name]==value,name
    assert summary['pair_upper_gap_histogram']=={str(k):v for k,v in gaps.items()}
    say(kind='summary',local_states=total,eligible_states=eligible,higher_degree_states=high,eligible_point_queries=eq,higher_degree_point_queries=hq,higher_degree_base_tau_mismatches=basebad,higher_degree_forced_tau_mismatches=forcebad,higher_degree_excess_mismatches=excessbad,higher_degree_union_membership_mismatches=unionbad,higher_degree_epsilon_mismatches=epsbad,higher_degree_negative_predicted_excesses=negative,pair_upper_gap_histogram={str(k):v for k,v in gaps.items()},matching_edge_branch_states=match_edges.cache_info().currsize,generic_optimal_family_states=optimum.cache_info().currsize,full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='independent graph-edge matching certificates and degree3 generic optimal-family counterchecks;not whole-host lower bounds/human/formal approval')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_matching_unions_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
