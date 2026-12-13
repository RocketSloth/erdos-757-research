"""Independent literal-cover order families and merged-minterm prime guards."""
from pathlib import Path
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_readiness_guards_io import run
R=Path(__file__).resolve().parents[1]
def emit(x):print(json.dumps(x,sort_keys=True,separators=(',',':')))
def read(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
def main():
    inp=json.loads((R/'audits/phase28-rs0003-prefix-orders/next-readiness-guard-inputs.json').read_bytes());pc=read('audits/phase28-rs0003-prefix-orders/certificates.jsonl');source=read('audits/phase28-rs0003-paid-support/certificates.jsonl');submitted=read('audits/phase28-rs0003-readiness-guards/certificates.jsonl')
    permlen=falsepos=fit=functions=truths=candidates=checks=primes=negative=nonup=reachable_nonup=merges=states_checked=0;outcomes=[]
    for spec in inp['targets']:
        t=next(x for x in pc if x.get('kind')=='target_cube' and x['target_number']==spec['target_number']);B=t['changed_components'];r=len(B);tid=t['tid'];domain=14 if tid==14 else 391
        m=next(x for x in source if x.get('kind')=='model' and x['tid']==tid);C=sorted([x for x in source if x.get('kind')=='component_profiles' and x['tid']==tid],key=lambda c:c['index'])
        A=[a for i,a in enumerate(m['T']) if domain&(1<<i)];demands=[dict(center=a['center'],pair_index=i,pair=z['pair']) for a in m['attachment_maps'] if a['center'] in A for i,z in enumerate(a['incident'])];pairmasks=[sum(1<<v for v in d['pair']) for d in demands]
        fullE=[set(e) for e in m['residual_edges']]+[set(z['pair'])|{a['center']} for a in m['attachment_maps'] for z in a['incident']]
        initial=t['states'][0]['choices'];target=t['states'][-1]['choices'];table=[]
        for X in range(1<<r):
            q=list(initial)
            for i,j in enumerate(B):
                if X&(1<<i):q[j]=target[j]
            cover=set().union(*(set(c['profiles'][q[j]]['cover']) for j,c in enumerate(C)));paid=sum(c['profiles'][q[j]]['cost'] for j,c in enumerate(C));recovered=[a for z,a in enumerate(A) if all(cover&set(demands[3*z+i]['pair']) for i in range(3))];score=len(recovered)-paid
            full=cover|(set(m['T'])-set(recovered));assert all(full&e for e in fullE) and len(cover)==m['baseline']+paid and len(full)==m['baseline']+len(m['T'])-score
            assert t['states'][X]['score']==score and t['states'][X]['cost']==paid and t['states'][X]['selected']==sorted(recovered) and t['states'][X]['residual_cover']==sorted(cover) and t['states'][X]['full_cover']==sorted(full)
            table.append(dict(score=score,cost=paid,selected=set(recovered),hits=[bool(cover&set(d['pair'])) for d in demands]));states_checked+=1
        fresh_edges={}
        for X in range(1<<r):
            for i,j in enumerate(B):
                if X&(1<<i):continue
                Y=X|1<<i;a=table[X];b=table[Y]
                fresh_edges[X,j]=dict(before_mask=X,after_mask=Y,component=j,cost_delta=b['cost']-a['cost'],lost_centers=sorted(a['selected']-b['selected']),gained_centers=sorted(b['selected']-a['selected']),lost_global_pairs=[z for z,(x,y) in enumerate(zip(a['hits'],b['hits'])) if x and not y],gained_global_pairs=[z for z,(x,y) in enumerate(zip(a['hits'],b['hits'])) if y and not x],score_delta=b['score']-a['score'])
        def enumerate_orders(prefix,left):
            if not left:return [prefix]
            return [o for j in sorted(left) for o in enumerate_orders(prefix+[j],left-{j})]
        allorders=enumerate_orders([],set(B));F=[]
        def trace(order):
            path=[0];X=0
            for j in order:X|=1<<B.index(j);path.append(X)
            values=[table[X]['score'] for X in path];bad=next((z for z in range(1,len(path)) if values[z]<values[z-1]),None)
            return path,values,bad
        for o in allorders:
            permlen+=1;assert permlen<=10000
            if trace(o)[2] is None:F.append(o)
        assert F==t['valid_monotone_orders'] and len(F)==spec['valid_order_count']
        P=[[a,b] for a in B for b in B if a!=b and not any(o.index(b)<o.index(a) for o in F)];extensions=[o for o in allorders if all(o.index(a)<o.index(b) for a,b in P)];false=[]
        for o in extensions:
            if o in F:continue
            path,values,bad=trace(o);assert bad is not None
            false.append(dict(order=o,first_decline_step=bad,scores=values,physical_failure=fresh_edges[path[bad-1],o[bad-1]]))
        isfit=not false;fit+=isfit;falsepos+=len(false)
        expected=dict(kind='precedence',target_number=t['target_number'],tid=tid,seed=t['seed'],target_index=t['target_index'],components=B,valid_orders=F,common_precedence=P,linear_extensions=extensions,false_positive_orders=false,exact_poset_fit=isfit)
        assert next(x for x in submitted if x.get('kind')=='precedence' and x['target_number']==t['target_number'])==expected
        reachable={0}
        for X in range(1,1<<r):
            if any(X&(1<<i) and X&~(1<<i) in reachable and table[X]['score']>=table[X&~(1<<i)]['score'] for i in range(r)):reachable.add(X)
        tp=tn=tu=tr=0
        for i,j in enumerate(B):
            other=[z for z in range(r) if z!=i];labels=[B[z] for z in other];n=len(other);N=1<<n;fullmask=N-1
            truth=[]
            for a in range(N):
                X=sum(1<<z for k,z in enumerate(other) if a&(1<<k));Y=X|1<<i
                truth.append(dict(assignment=a,prefix_components=[labels[z] for z in range(n) if a&(1<<z)],before_mask=X,after_mask=Y,before_score=table[X]['score'],after_score=table[Y]['score'],enabled=table[Y]['score']>=table[X]['score'],prefix_reachable=X in reachable,physical_edge=fresh_edges[X,j]));truths+=1
            on={x['assignment'] for x in truth if x['enabled']}
            terms={(x,fullmask) for x in on};prime_terms=set()
            while terms:
                used=set();nxt=set();ordered=sorted(terms)
                for a in range(len(ordered)):
                    for b in range(a+1,len(ordered)):
                        merges+=1;assert merges<=100000
                        p,c=ordered[a];q,d=ordered[b];diff=p^q
                        if c==d and diff and diff&(diff-1)==0 and diff&c:
                            used.update([ordered[a],ordered[b]]);care=c&~diff;nxt.add((p&care,care))
                prime_terms.update(terms-used);terms=nxt
            primes_here=[]
            for pos,neg in sorted((p,c&~p) for p,c in prime_terms):
                covered=[a for a in range(N) if a&pos==pos and not a&neg]
                primes_here.append(dict(positive=[labels[z] for z in range(n) if pos&(1<<z)],negative=[labels[z] for z in range(n) if neg&(1<<z)],positive_mask=pos,negative_mask=neg,covered_assignments=covered))
            expected_candidates=[]
            for care in range(N):
                pos=care
                while True:
                    neg=care&~pos;covered=[a for a in range(N) if a&care==pos];checks+=len(covered);assert checks<=100000
                    valid=all(a in on for a in covered);isp=(pos,care) in prime_terms
                    assert not isp or valid
                    expected_candidates.append(dict(positive_mask=pos,negative_mask=neg,covered=covered,implicant=valid,prime=isp));candidates+=1;assert candidates<=10000
                    if pos==0:break
                    pos=(pos-1)&care
            expected_candidates.sort(key=lambda x:(x['positive_mask'],x['negative_mask']))
            assert {a for p in primes_here for a in p['covered_assignments']}==on
            violations=[[a,b] for a in sorted(on) for b in range(N) if a!=b and a&b==a and b not in on];rv=[[a,b] for a,b in violations if truth[a]['prefix_reachable'] and truth[b]['prefix_reachable']]
            expected=dict(kind='readiness',target_number=t['target_number'],tid=tid,component=j,other_components=labels,truth=truth,enabled_assignments=sorted(on),guard_candidates=expected_candidates,prime_implicants=primes_here,upward_closed=not violations,upward_violations=violations,reachable_prefix_upward_violations=rv)
            actual=next(x for x in submitted if x.get('kind')=='readiness' and x['target_number']==t['target_number'] and x['component']==j);assert actual==expected
            np=sum(bool(p['negative']) for p in primes_here);primes+=len(primes_here);negative+=np;nonup+=bool(violations);reachable_nonup+=bool(rv);functions+=1;tp+=len(primes_here);tn+=np;tu+=bool(violations);tr+=bool(rv)
        outcomes.append(dict(target_number=t['target_number'],exact_poset_fit=isfit,common_precedence_count=len(P),valid_orders=len(F),linear_extensions=len(extensions),false_positive_orders=len(false),prime_implicants=tp,prime_implicants_with_negative_literals=tn,non_upward_readiness_functions=tu,non_upward_on_reachable_prefixes=tr))
        emit(dict(kind='checked_target',**outcomes[-1]))
    summary=next(x for x in submitted if x.get('kind')=='summary')
    for key,value in dict(permutations=permlen,exact_poset_fits=fit,false_positive_orders=falsepos,readiness_functions=functions,truth_points=truths,ternary_candidates=candidates,truth_completion_checks=checks,prime_implicants=primes,prime_implicants_with_negative_literals=negative,non_upward_functions=nonup,non_upward_on_reachable_prefixes=reachable_nonup,outcomes=outcomes).items():assert summary[key]==value,key
    assert permlen==408 and truths==384 and candidates==1566 and functions==38 and states_checked==176
    emit(dict(kind='summary',targets=9,literal_states_checked=states_checked,permutations=permlen,exact_poset_fits=fit,false_positive_orders=falsepos,readiness_functions=functions,truth_points=truths,ternary_candidates=candidates,truth_completion_checks=checks,merged_cube_pair_checks=merges,prime_implicants=primes,prime_implicants_with_negative_literals=negative,non_upward_functions=nonup,non_upward_on_reachable_prefixes=reachable_nonup,outcomes=outcomes,method='Independent whole covers/recursive orders/adjacent minterm-cube merging',geometry='Inherited;not rerun',fresh_full_host_minima=False,universal_readiness_rule=False,assignments_complete=False))
if __name__=='__main__':run('scripts/verify_rs0003_readiness_guards.py',main,{'scripts/construct_rs0003_readiness_guards.py':'0da577a1a957c92c5bf93a8874cb1e750ce40ad03e155f543ec7becc68a4ccad','audits/phase28-rs0003-readiness-guards/certificates.jsonl':'3c7687348ea6b9f21241128a2fe02148c5de9908c3e6c379d7c903e1f0169995'},'independent')
