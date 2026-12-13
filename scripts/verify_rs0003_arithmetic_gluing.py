"""Independent full-triple/gap-quad geometry and exhaustive maximum/matching-certificate check."""
from pathlib import Path
from itertools import combinations
from math import comb
from hashlib import sha256
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_arithmetic_gluing_io import run
R=Path(__file__).resolve().parents[1];D='audits/phase28-rs0003-arithmetic-gluing'
def emit(r):print(json.dumps(r,sort_keys=True,separators=(',',':')))
def main():
    def read(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
    data=read(D+'/certificates.jsonl');setup=data[0];parent=read('audits/phase28-rs0003-budget-convolution/certificates.jsonl');graph=parent[0];assert setup['copies']==graph['copies'];source=next(r for r in read('audits/phase28-rs0003-all-private-edges/certificates.jsonl') if r['kind']=='arithmetic_witness');original=list(map(int,source['coordinates']));V0=graph['copies'][0]['vertices'];low=min(original[v] for v in V0);high=max(original[v] for v in V0);diameter=high-low;scale=diameter+1;translation=2*scale*diameter+2*diameter+1
    X={v:original[v]-low+1 for v in V0};X.update({v+101:translation+scale*(original[v]-low)+1 for v in V0});assert setup['coordinates']==[dict(label=v,value=str(X[v])) for v in sorted(X)] and len(X)==len(set(X.values()))==200 and min(X.values())>0 and setup['D']==str(diameter) and setup['M']==str(scale) and setup['L']==str(translation)
    assert setup['coordinate_values_sha256_lf']==sha256((json.dumps([str(X[v]) for v in sorted(X)],separators=(',',':'))+'\n').encode()).hexdigest();candidate=json.loads((R/'audits/phase28-rs0003-budget-convolution/arithmetic-gluing-candidate.json').read_bytes());assert setup['coordinates']==candidate['candidate_coordinates_by_label']
    ordered=sorted(X,key=X.get);AP=set();triples=0
    for a,b,c in combinations(ordered,3):
        triples+=1;assert triples<=2000000
        if X[a]+X[c]==2*X[b]:AP.add(tuple(sorted([a,b,c])))
    expected={tuple(sorted(e)) for cp in graph['copies'] for e in cp['edges']};assert triples==comb(200,3)==1313400 and AP==expected and len(AP)==116 and all(all(v<101 for v in e) or all(v>=101 for v in e) for e in AP)
    geo=next(r for r in data if isinstance(r,dict) and r['kind']=='complete_geometry');assert geo['AP_edges']==[list(e) for e in sorted(AP)] and geo['pair_lookup_checks']==19900
    vals=sorted(X[v]-1 for v in V0);hist={5:0,6:0};quads=0
    for a,b,c,d in combinations(vals,4):
        quads+=1;assert quads<=4000000;u=b-a;v=c-b;w=d-c;short=sorted([u,v,w,u+v,v+w]);distinct=2+sum(short[i]!=short[i-1] for i in range(1,5));assert distinct>=5;hist[distinct]+=1
    assert quads==3921225 and geo['base_quadruples_enumerated']==quads and geo['base_distance_histogram']=={str(k):v for k,v in hist.items()}
    first={abs(X[a]-X[b]) for a,b in combinations(V0,2)};V1=graph['copies'][1]['vertices'];second={abs(X[a]-X[b]) for a,b in combinations(V1,2)};cross=[X[b]-X[a] for a in V0 for b in V1];assert len(cross)==len(set(cross))==10000 and min(cross)>max(first|second) and not first&second and geo['min_cross']==str(min(cross)) and geo['max_internal']==str(max(first|second))
    ap0=sum(all(v<101 for v in e) for e in AP);ap1=sum(all(v>=101 for v in e) for e in AP);assert ap0==ap1==58
    splits={'4+0':comb(100,4),'0+4':comb(100,4),'3+1':comb(100,3)*100,'1+3':comb(100,3)*100,'2+2':comb(100,2)**2};fullhist={'5':2*hist[5]+(ap0+ap1)*100,'6':2*hist[6]+2*comb(100,3)*100-(ap0+ap1)*100+comb(100,2)**2};assert geo['quadruple_split_counts']==splits and geo['full_distance_histogram']==fullhist and geo['full_quadruples_covered']==sum(splits.values())==sum(fullhist.values())==64684950 and geo['full_quadruples_individually_enumerated'] is False
    controls=[r for r in data if isinstance(r,dict) and r['kind']=='small_control'];wanted={(d,tuple([0]+[i+1 for i in range(d-1) if s>>i&1]+[d])) for d in range(1,9) for s in range(1<<(d-1))};assert len(controls)==255 and {(r['D'],tuple(r['A'])) for r in controls}==wanted
    for r in controls:
        A=r['A'];d=r['D'];m=d+1;l=2*m*d+2*d+1;B=[l+m*a for a in A];diffs=[b-a for a in A for b in B];assert r['M']==m and r['L']==l and len(diffs)==len(set(diffs))==len(A)**2 and min(diffs)>m*d and l>2*d and l-m*d>d and r['mixed_triples_checked']==comb(2*len(A),3)-2*comb(len(A),3) and r['mixed_quadruples_checked']==comb(2*len(A),4)-2*comb(len(A),4) and not r['failures']
    named=[v for cp in graph['copies'] for v in cp['named_centers']];assert len(named)==16 and all(sum(v in e for e in AP)==3 for v in named) and max(sum(v in e for e in AP) for v in X)==3 and all(len(set(e)&set(named))<=1 for e in AP) and all(len(set(e)&set(f))<=1 for i,e in enumerate(sorted(AP)) for f in sorted(AP)[i+1:])
    eligible=sorted(v for v in V0 if sum(v in e for e in AP)==3);assert len(eligible)==19;adj=[sum(1<<j for j,u in enumerate(eligible) if u!=v and any(u in e and v in e for e in AP)) for v in eligible];flags=bytearray(1<<len(eligible));flags[0]=1;maximum=0;max_count=0
    for mask in range(1,1<<len(eligible)):
        bit=mask&-mask;i=bit.bit_length()-1;rest=mask^bit
        if flags[rest] and not adj[i]&rest:
            flags[mask]=1;n=mask.bit_count()
            if n>maximum:maximum=n;max_count=0
            if n==maximum:max_count+=1
    maxrow=next(r for r in data if isinstance(r,dict) and r['kind']=='maximum_centers');assert maximum==maxrow['one_copy_maximum']==8 and maxrow['eligible']==eligible and maxrow['full_maximum']==16 and maxrow['named_centers']==named
    E0=graph['copies'][0]['edges'];matchrows=[r for r in data if isinstance(r,list)];assert len(matchrows)==4950 and {(r[0],r[1]) for r in matchrows}==set(combinations(V0,2));lookup={}
    for u,v,assignment in matchrows:
        assert len(assignment)==len(set(assignment))==58 and not {u,v}&set(assignment) and all(w in e for w,e in zip(assignment,E0,strict=True));lookup[u,v]=assignment
    global_cases=0;membership_checks=0;actual_edges=[e for cp in graph['copies'] for e in cp['edges']]
    for u,v in combinations(sorted(X),2):
        merged=[]
        for j,cp in enumerate(graph['copies']):
            off=101*j;blocked=[w-off for w in [u,v] if w in cp['vertices']]
            if not blocked:pair=tuple(V0[:2])
            elif len(blocked)==1:pair=tuple(sorted(blocked+[next(w for w in V0 if w!=blocked[0])]))
            else:pair=tuple(sorted(blocked))
            merged.extend(w+off for w in lookup[pair])
        assert len(merged)==len(set(merged))==116 and not {u,v}&set(merged) and all(w in e for w,e in zip(merged,actual_edges,strict=True));global_cases+=1;membership_checks+=116;assert membership_checks<=3000000
    assert global_cases==19900
    bind=next(r for r in data if isinstance(r,dict) and r['kind']=='budget_binding');assert bind['AP_graph_equals_parent'] and bind['pair_states_bound']==65536 and bind['residual_tau']==52 and bind['full_tau']==62 and bind['budget_credits']==[4,5,6] and len(bind['full_cover'])==len(set(bind['full_cover']))==62 and all(set(e)&set(bind['full_cover']) for e in AP)
    pairs=[r for r in parent if isinstance(r,list)];assert len(pairs)==65536
    for b,q in [(0,4),(1,5),(2,6)]:assert max(r[3] for r in pairs if r[2]<=b)==q
    assert max(r[3] for r in pairs)==6 and 52+16-6==62 and bind['weighted_slack']==88*200+53*116-300*62==5148 and bind['full_ledger']==10296
    gs=[{v} for v in X]
    for e in AP:
        hits=[g for g in gs if g&set(e)];gs=[g for g in gs if g not in hits]+[set().union(*hits)]
    assert bind['components']==[sorted(g) for g in sorted(gs,key=min)] and len(gs)>1 and bind['connected'] is False
    emit(dict(kind='independent_summary',points=200,AP_edges=116,all_triples_enumerated=triples,base_quadruples_enumerated=quads,full_quadruples_covered=64684950,full_quadruples_individually_enumerated=False,base_distance_histogram=hist,full_distance_histogram=fullhist,small_models=255,maximum_subset_candidates=1<<len(eligible),maximum_one_copy=maximum,maximum_one_copy_attaining_sets=max_count,maximum_named_centers=16,hereditary_copy_matching_certificates=4950,hereditary_union_removed_pairs=global_cases,matching_membership_checks=membership_checks,graph_components=len(gs),residual_tau=52,full_tau=62,budget_credits=[4,5,6],weighted_slack=5148,arithmetic_realization=True,connected=False,universal_weighted_bound=False))
if __name__=='__main__':run('scripts/verify_rs0003_arithmetic_gluing.py',main,{'audits/phase28-rs0003-arithmetic-gluing/certificates.jsonl':'91c01e922d13eab85ca4ed0b206519a29cc3370cdcdd26c3ee3a3581b2c28568'},'independent')
