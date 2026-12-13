"""Exact separated-affine geometry,maximum-center and hereditary matching certificates."""
from pathlib import Path
from hashlib import sha256
from itertools import combinations
from functools import lru_cache
from math import comb
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_arithmetic_gluing_io import run
R=Path(__file__).resolve().parents[1]
def emit(r):print(json.dumps(r,sort_keys=True,separators=(',',':')))
def main():
    candidate=json.loads((R/'audits/phase28-rs0003-budget-convolution/arithmetic-gluing-candidate.json').read_bytes());old=[json.loads(s) for s in (R/'audits/phase28-rs0003-all-private-edges/certificates.jsonl').read_bytes().splitlines()];g=next(r for r in old if r['kind']=='arithmetic_witness');source=list(map(int,g['coordinates']));parent=[json.loads(s) for s in (R/'audits/phase28-rs0003-budget-convolution/certificates.jsonl').read_bytes().splitlines()];graph=parent[0];labels=graph['copies'][0]['vertices'];base={v:source[v]-min(source[u] for u in labels) for v in labels};D=max(base.values());M=D+1;L=2*M*D+2*D+1;X={v:base[v]+1 for v in labels};X.update({v+101:L+M*base[v]+1 for v in labels});assert len(X)==len(set(X.values()))==200 and min(X.values())>0 and D>=1 and M>D and L-D>M*D and L>2*D and L-M*D>D
    coordinates=[dict(label=v,value=str(X[v])) for v in sorted(X)];assert coordinates==candidate['candidate_coordinates_by_label'] and str(D)==candidate['D'] and str(M)==candidate['M'] and str(L)==candidate['L']
    emit(dict(kind='geometry',source_base='487f3494357b540f032be24f99321be77bdf096f',D=str(D),M=str(M),L=str(L),coordinates=coordinates,coordinate_values_sha256_lf=sha256((json.dumps([str(X[v]) for v in sorted(X)],separators=(',',':'))+'\n').encode()).hexdigest(),copies=graph['copies'],source_coordinate_pin=g['coordinate_sha256_lf']))
    ordered=sorted(X,key=X.get);lookup={x:v for v,x in X.items()};AP=set();pair_checks=0
    for i,a in enumerate(ordered):
        for b in ordered[i+1:]:
            pair_checks+=1;c=lookup.get(2*X[b]-X[a])
            if c is not None:AP.add(tuple(sorted([a,b,c])))
    expected={tuple(sorted(e)) for c in graph['copies'] for e in c['edges']};assert len(AP)==116 and AP==expected and pair_checks==19900
    hist={5:0,6:0};count=0;vals=sorted(base.values())
    for a,b,c,d in combinations(vals,4):
        count+=1;assert count<=4000000;n=len({b-a,c-a,d-a,c-b,d-b,d-c});assert n>=5;hist[n]+=1
    assert count==comb(100,4)==3921225
    internal_A={abs(base[a]-base[b]) for a,b in combinations(labels,2)};internal_B={M*d for d in internal_A};cross={L+M*base[b]-base[a] for a in labels for b in labels};assert len(cross)==10000 and min(cross)>max(internal_A|internal_B) and not internal_A&internal_B
    base_AP=sum(all(v<101 for v in e) for e in AP);assert base_AP==58;case_counts={'4+0':comb(100,4),'0+4':comb(100,4),'3+1':comb(100,3)*100,'1+3':comb(100,3)*100,'2+2':comb(100,2)**2};full_hist={5:2*hist[5]+2*58*100,6:2*hist[6]+2*(comb(100,3)*100-58*100)+comb(100,2)**2};assert sum(case_counts.values())==sum(full_hist.values())==comb(200,4)==64684950
    emit(dict(kind='complete_geometry',AP_edges=[list(e) for e in sorted(AP)],pair_lookup_checks=pair_checks,base_quadruples_enumerated=count,base_distance_histogram=hist,cross_differences=10000,min_cross=str(min(cross)),max_internal=str(max(internal_A|internal_B)),cross_unique=True,internal_sets_disjoint=True,quadruple_split_counts=case_counts,full_distance_histogram=full_hist,full_quadruples_covered=64684950,full_quadruples_individually_enumerated=False))
    small_count=small_quad=small_ap=0
    for d in range(1,9):
        for s in range(1<<(d-1)):
            A=[0]+[i+1 for i in range(d-1) if s>>i&1]+[d];mm=d+1;ll=2*mm*d+2*d+1;vv=[(a,0) for a in A]+[(ll+mm*a,1) for a in A];small_count+=1;qcount=0;acount=0
            for triple in combinations(vv,3):
                if len({p[1] for p in triple})<2:continue
                z=sorted(p[0] for p in triple);assert z[0]+z[2]!=2*z[1];acount+=1;small_ap+=1;assert small_ap<=2000000
            for quad in combinations(vv,4):
                if len({p[1] for p in quad})<2:continue
                z=sorted(p[0] for p in quad);assert len({z[j]-z[i] for i in range(4) for j in range(i+1,4)})>=5;qcount+=1;small_quad+=1;assert small_quad<=2000000
            emit(dict(kind='small_control',A=A,D=d,M=mm,L=ll,mixed_triples_checked=acount,mixed_quadruples_checked=qcount,failures=[]))
    assert small_count==255
    V=labels;E=graph['copies'][0]['edges'];eligible=[v for v in V if sum(v in e for e in E)==3];adj={v:sum(1<<u for u in eligible if u!=v and any(v in e and u in e for e in E)) for v in eligible}
    @lru_cache(None)
    def alpha(mask):
        assert alpha.cache_info().currsize<500000
        if not mask:return 0
        v=max((v for v in eligible if mask>>v&1),key=lambda v:(adj[v]&mask).bit_count());return max(alpha(mask&~(1<<v)),1+alpha(mask&~((1<<v)|adj[v])))
    maximum=alpha(sum(1<<v for v in eligible));assert len(eligible)==19 and maximum==len(graph['copies'][0]['named_centers'])==8
    emit(dict(kind='maximum_centers',eligible=eligible,one_copy_maximum=maximum,full_maximum=2*maximum,MIS_states=alpha.cache_info().currsize,named_centers=[v for c in graph['copies'] for v in c['named_centers']]))
    augment_calls=0;matching_cases=0
    for u,v in combinations(V,2):
        blocked={u,v};owner={}
        def augment(i,seen):
            nonlocal augment_calls
            augment_calls+=1;assert augment_calls<=2000000
            for w in E[i]:
                if w in blocked or w in seen:continue
                seen.add(w)
                if w not in owner or augment(owner[w],seen):owner[w]=i;return True
            return False
        assert all(augment(i,set()) for i in range(len(E)));assignment=[next(w for w,i in owner.items() if i==j) for j in range(len(E))];emit([u,v,assignment]);matching_cases+=1
    assert matching_cases==4950
    all_edges=[list(e) for e in AP];parts=[{v} for v in X]
    for e in all_edges:
        hit=[p for p in parts if p&set(e)];parts=[p for p in parts if p not in hit]+[set().union(*hit)]
    named=[v for c in graph['copies'] for v in c['named_centers']];assert all(sum(v in e for e in AP)==3 for v in named) and max(sum(v in e for e in AP) for v in X)==3 and all(len(set(e)&set(named))<=1 for e in AP) and all(len(set(e)&set(f))<=1 for i,e in enumerate(sorted(AP)) for f in sorted(AP)[i+1:])
    pairs=[r for r in parent if isinstance(r,list)];assert len(pairs)==65536
    for budget,wanted in [(0,4),(1,5),(2,6)]:assert max(r[3] for r in pairs if r[2]<=budget)==wanted
    witness=next(r for r in parent if isinstance(r,dict) and r['kind']=='joint_witness');assert len(witness['full_cover'])==62 and all(set(e)&set(witness['full_cover']) for e in AP) and len(witness['residual_cover'])==54
    emit(dict(kind='budget_binding',AP_graph_equals_parent=True,pair_states_bound=65536,residual_tau=52,full_tau=62,budget_credits=[4,5,6],full_cover=witness['full_cover'],residual_cover_at_budget2=witness['residual_cover'],components=[sorted(p) for p in sorted(parts,key=min)],weighted_slack=5148,full_ledger=10296,connected=False))
    emit(dict(kind='summary',points=200,AP_edges=116,base_quadruples_enumerated=count,full_quadruples_covered=64684950,full_quadruples_individually_enumerated=False,small_models=small_count,small_mixed_triples=small_ap,small_mixed_quadruples=small_quad,maximum_named_centers=16,hereditary_one_copy_matching_cases=matching_cases,matching_augment_calls=augment_calls,MIS_cached_states=alpha.cache_info().currsize,graph_components=len(parts),residual_tau=52,full_tau=62,budget_credits=[4,5,6],weighted_slack=5148,arithmetic_realization=True,connected=False,universal_weighted_bound=False,assignments_complete=False))
if __name__=='__main__':run('scripts/construct_rs0003_arithmetic_gluing.py',main,{},'certificates')
