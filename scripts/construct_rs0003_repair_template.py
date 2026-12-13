"""All119 remaining saved one-point repairs: complete template candidates and physical checks."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_repair_template_io import run
R=Path(__file__).resolve().parents[1]
def emit(r):print(json.dumps(r,sort_keys=True,separators=(',',':')))
def load(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
def sub(m):return [s for s in range(512) if s&m==s]
def main():
    obligations=json.loads((R/'audits/phase28-rs0003-first-repair-kernel/next-repair-obligations.json').read_bytes())['remaining'];assert len(obligations)==119
    allrows=load('audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl');models={r['tid']:r for r in allrows if r['kind']=='maximum_T'};cases={(r['tid'],r['bits']):r for r in allrows if r['kind']=='case'};full=allrows[0]['full_edges']
    source=load('audits/phase28-rs0003-extension-minima/certificates.jsonl');cost={(r['tid'],r['mask']):r['cost'] for r in source if r['kind']=='minimum'}
    query_keys=sorted({(e['tid'],s) for e in obligations for s in sub(e['monotone_best_selection'])});components={}
    def labels(t,m):return [v for i,v in enumerate(models[t]['T']) if m>>i&1]
    def pairs(t,m):return [x['pair'] for i,a in enumerate(models[t]['attachment_maps']) if m>>i&1 for x in a['incident']]
    def state(t,A):
        choices=sub(A);q=max(s.bit_count()-cost[t,s] for s in choices);z=max(s.bit_count() for s in choices if cost[t,s]==0)
        return dict(mask=A,Q=q,rZ=z,Q_attainers=[s for s in choices if s.bit_count()-cost[t,s]==q],rZ_attainers=[s for s in choices if cost[t,s]==0 and s.bit_count()==z])
    emit(dict(kind='setup',entries=119,source_base='2ae5509a4eb6ff31e9d5d7df105db4e126cf8c2f',query_keys=query_keys,geometry='Inherited PR87,not rerun',ambient_minima='Inherited fully recertified PR89;selection-slice union freshly checked independently',models=[models[t] for t in sorted({e['tid'] for e in obligations})],full_edges=full))
    for t,s in query_keys:
        r=cases[t,s];m=models[t];assert r['extra']==cost[t,s] and r['tau']==m['base_tau']+cost[t,s] and r['credit']==s.bit_count()-cost[t,s]
        assert len(r['residual_cover'])==len(set(r['residual_cover']))==r['tau'] and set(r['residual_cover'])<=set(m['vertices']) and all(set(e)&set(r['residual_cover']) for e in m['residual_edges']+pairs(t,s))
        assert r['full_cover']==sorted(set(r['residual_cover'])|(set(m['T'])-set(labels(t,s)))) and all(set(e)&set(r['full_cover']) for e in full)
        masks=sorted(set(sum(1<<v for v in e) for e in m['residual_edges']+pairs(t,s)));minimal=[e for e in masks if not any(d!=e and d&e==d for d in masks)];assert sha256((json.dumps(minimal,separators=(',',':'))+'\n').encode()).hexdigest()==r['constraints_sha256_lf']
        emit(dict(kind='cost_query',tid=t,mask=s,center_labels=labels(t,s),cost=cost[t,s],tau=r['tau'],credit=r['credit'],residual_cover=r['residual_cover'],full_cover=r['full_cover'],constraints_sha256_lf=r['constraints_sha256_lf']))
    fits=Counter();dims=Counter();candidate_hist=Counter();physical=Counter();no_exchange=0;candidate_count=0;passing=0;exceptions=[]
    for e in obligations:
        t=e['tid'];M=e['minimal_mask'];A=e['mask'];S=e['monotone_best_selection'];w=e['added_selection'];r=source[e['record_index']]
        assert r['kind']=='extension' and (r['tid'],r['minimal_mask'],r['mask'])==(t,M,A) and r['monotone_best_selection']==S and S==M|w and not M&w and w.bit_count()==1 and S&A==S
        table=[dict(mask=s,center_labels=labels(t,s),cost=cost[t,s]) for s in sub(S)];assert cost[t,0]==0 and all(isinstance(a['cost'],int) and a['cost']>=0 for a in table) and all(cost[t,a]<=cost[t,b] for a in sub(S) for b in sub(S) if a&b==a)
        base=state(t,M);selected=state(t,S);ambient=state(t,A)
        assert ambient['Q']==e['Q']==selected['Q'] and ambient['rZ']==e['rZ']==selected['rZ'] and selected['Q']==base['Q']+1 and selected['rZ']==base['rZ']+1
        candidates=[]
        for i in range(9):
            if not M>>i&1:continue
            z=1<<i;X=M^z;queries=[dict(mask=Y|w,center_labels=labels(t,Y|w),cost=cost[t,Y|w]) for Y in sub(X) if Y!=X];fail=[]
            for q in queries:
                if q['cost']!=0:fail.append(dict(hypothesis='proper-free-block-with-w-zero',mask=q['mask'],actual=q['cost'],expected='0'))
            for name,mask,ok,expected in [('X-positive',X,cost[t,X]>=1,'>=1'),('z-positive',z,cost[t,z]>=1,'>=1'),('full-upper',S,cost[t,S]<=1,'<=1')]:
                if not ok:fail.append(dict(hypothesis=name,mask=mask,actual=cost[t,mask],expected=expected))
            passed=not fail;candidate_count+=1;passing+=passed;candidate_hist[str(passed)]+=1
            c=dict(z=z,z_labels=labels(t,z),X=X,X_labels=labels(t,X),m=X.bit_count(),proper_zero_queries=queries,X_cost=cost[t,X],z_cost=cost[t,z],full_cost=cost[t,S],passes=passed,failures=fail)
            if passed:
                assert all(cost[t,s]==int(bool(s&z) or s&X==X) for s in sub(S));m=X.bit_count();assert (base['Q'],base['rZ'],selected['Q'],selected['rZ'])==(m,m-1,m+1,m)
                assert base['Q_attainers']==[M] and selected['Q_attainers']==[S] and selected['rZ_attainers']==sorted((X^(1<<j))|w for j in range(9) if X>>j&1)
            candidates.append(c)
        fit_count=sum(c['passes'] for c in candidates);fits[str(fit_count)]+=1;dims[str(M.bit_count()-1)]+=1
        if not fit_count:exceptions.append(dict(tid=t,M=M,A=A,S=S))
        C=cases[t,M]['residual_cover'];N=cases[t,S]['residual_cover'];removed=sorted(set(C)-set(N));added=sorted(set(N)-set(C));assert removed==e['residual_remove'] and added==e['residual_add'] and len(removed)==len(added)==1 and len(C)==len(N)
        p=removed[0];q=added[0];critical_R=[a for a in models[t]['residual_edges'] if not set(a)&(set(C)-{p})];critical_old=[a for a in pairs(t,M) if not set(a)&(set(C)-{p})];new_pairs=pairs(t,w);missing=[a for a in new_pairs if not set(a)&set(C)]
        assert critical_R or critical_old;assert all(q in a for a in critical_R+critical_old) and all(set(a)&set(N) for a in new_pairs)
        if missing:no_exchange+=1
        if t not in components:
            gs=[{v} for v in models[t]['vertices']]
            for edge in models[t]['residual_edges']:
                hit=[g for g in gs if g&set(edge)];g=set().union(*hit);gs=[a for a in gs if not a&set(edge)]+[g]
            components[t]=gs
        cp=next(g for g in components[t] if p in g);cq=next(g for g in components[t] if q in g);same=cp==cq;physical[str(same)]+=1
        hitmap=[dict(pair=a,hit=min(set(a)&set(N))) for a in pairs(t,S)];assert all(h['hit'] in h['pair'] and h['hit'] in N for h in hitmap)
        emit(dict(kind='repair_audit',tid=t,minimal_mask=M,availability_mask=A,selected_mask=S,added_selection=w,selected_center=labels(t,w),source_record=e['record_index'],slice=table,base=base,selected=selected,ambient=ambient,candidates=candidates,passing_candidates=fit_count,old_cover=C,new_cover=N,removed_point=p,added_point=q,critical_residual_edges=critical_R,critical_old_demand_pairs=critical_old,new_pairs=new_pairs,new_pairs_missing_in_old=missing,pair_hits=hitmap,same_original_component=same,removed_component=sorted(cp),added_component=sorted(cq),old_full_cover=cases[t,M]['full_cover'],new_full_cover=cases[t,S]['full_cover']))
    assert candidate_count==297 and passing==179 and candidate_hist=={'True':179,'False':118} and fits=={'1':59,'2':60} and not exceptions
    rank=next(r for r in source if r['kind']=='rank_hypothesis_countercontrol');assert (rank['old_Q'],rank['new_Q'],rank['old_rZ'],rank['new_rZ'])==(2,2,1,2);emit(dict(kind='inherited_rank_countercontrol',record=rank))
    emit(dict(kind='summary',remaining_repairs_audited=119,candidate_splits=297,passing_splits=179,failed_splits=118,repair_fit_histogram=dict(fits),m_histogram=dict(dims),physical_same_component_histogram=dict(physical),no_exchange_failures=no_exchange,selection_slice_union_minima=len(query_keys),template_exceptions=exceptions,ambient_minima='Inherited PR89,not freshly recomputed',geometry='Inherited,not rerun',universal_recovery=False,assignments_complete=False))
if __name__=='__main__':run('scripts/construct_rs0003_repair_template.py',main,{},'certificates')
