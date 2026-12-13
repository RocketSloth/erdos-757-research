"""Exact common-precedence tests and exhaustive ternary readiness implicants."""
from pathlib import Path
from itertools import permutations,product
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_readiness_guards_io import run
R=Path(__file__).resolve().parents[1]
def emit(x):print(json.dumps(x,sort_keys=True,separators=(',',':')))
def main():
    inp=json.loads((R/'audits/phase28-rs0003-prefix-orders/next-readiness-guard-inputs.json').read_bytes());pc=[json.loads(s) for s in (R/'audits/phase28-rs0003-prefix-orders/certificates.jsonl').read_bytes().splitlines()]
    permlen=falsepos=fit=functions=truths=candidates=checks=primes=negative=nonup=reachable_nonup=0;outcomes=[]
    for spec in inp['targets']:
        t=next(r for r in pc if r.get('kind')=='target_cube' and r['target_number']==spec['target_number']);B=t['changed_components'];r=len(B);F=t['valid_monotone_orders'];assert F and len(F)==spec['valid_order_count'];family={tuple(x) for x in F}
        P=[[a,b] for a in B for b in B if a!=b and all(o.index(a)<o.index(b) for o in F)]
        false=[];extensions=[]
        for o in permutations(B):
            permlen+=1;assert permlen<=10000
            if not all(o.index(a)<o.index(b) for a,b in P):continue
            extensions.append(list(o))
            if o in family:continue
            original=next(x for x in t['orders'] if x['order']==list(o));step=original['first_decline_step'];assert step is not None
            edge=next(x for x in t['cube_edges'] if x['before_mask']==original['prefix_masks'][step-1] and x['component']==o[step-1])
            false.append(dict(order=list(o),first_decline_step=step,scores=original['scores'],physical_failure=edge))
        isfit=not false;fit+=isfit;falsepos+=len(false)
        emit(dict(kind='precedence',target_number=t['target_number'],tid=t['tid'],seed=t['seed'],target_index=t['target_index'],components=B,valid_orders=F,common_precedence=P,linear_extensions=extensions,false_positive_orders=false,exact_poset_fit=isfit))
        table=t['states'];reachable={0}
        for X in range(1,1<<r):
            if any(X>>i&1 and (X&~(1<<i)) in reachable and table[X]['score']>=table[X&~(1<<i)]['score'] for i in range(r)):reachable.add(X)
        target_primes=target_negative=target_nonup=target_reachable_nonup=0
        for i,j in enumerate(B):
            others=[k for k in range(r) if k!=i];labels=[B[k] for k in others];n=len(others);N=1<<n
            full=lambda a:sum(1<<k for z,k in enumerate(others) if a>>z&1)
            data=[]
            for a in range(N):
                X=full(a);Y=X|1<<i;edge=next(x for x in t['cube_edges'] if x['before_mask']==X and x['component']==j);enabled=table[Y]['score']>=table[X]['score']
                data.append(dict(assignment=a,prefix_components=[labels[z] for z in range(n) if a>>z&1],before_mask=X,after_mask=Y,before_score=table[X]['score'],after_score=table[Y]['score'],enabled=enabled,prefix_reachable=X in reachable,physical_edge=edge));truths+=1
            enabled={x['assignment'] for x in data if x['enabled']}
            info={}
            for pattern in product([-1,0,1],repeat=n):
                pos=sum(1<<k for k,v in enumerate(pattern) if v==1);neg=sum(1<<k for k,v in enumerate(pattern) if v==0)
                covered=[a for a in range(N) if a&pos==pos and not a&neg]
                checks+=len(covered);assert checks<=100000
                info[pos,neg]=dict(covered=covered,implicant=all(a in enabled for a in covered));candidates+=1;assert candidates<=10000
            prime=[]
            for (pos,neg),v in sorted(info.items()):
                isp=v['implicant'] and all(not info[pos&~bit,neg]['implicant'] for bit in [1<<z for z in range(n) if pos>>z&1]) and all(not info[pos,neg&~bit]['implicant'] for bit in [1<<z for z in range(n) if neg>>z&1])
                v['prime']=isp
                if isp:prime.append(dict(positive=[labels[z] for z in range(n) if pos>>z&1],negative=[labels[z] for z in range(n) if neg>>z&1],positive_mask=pos,negative_mask=neg,covered_assignments=v['covered']))
            assert {a for p in prime for a in p['covered_assignments']}==enabled
            violations=[[a,b] for a in sorted(enabled) for b in range(N) if a!=b and a&b==a and b not in enabled]
            rv=[[a,b] for a,b in violations if data[a]['prefix_reachable'] and data[b]['prefix_reachable']]
            np=sum(bool(p['negative']) for p in prime);primes+=len(prime);negative+=np;nonup+=bool(violations);reachable_nonup+=bool(rv);functions+=1
            target_primes+=len(prime);target_negative+=np;target_nonup+=bool(violations);target_reachable_nonup+=bool(rv)
            emit(dict(kind='readiness',target_number=t['target_number'],tid=t['tid'],component=j,other_components=labels,truth=data,enabled_assignments=sorted(enabled),guard_candidates=[dict(positive_mask=p,negative_mask=q,**v) for (p,q),v in sorted(info.items())],prime_implicants=prime,upward_closed=not violations,upward_violations=violations,reachable_prefix_upward_violations=rv))
        outcomes.append(dict(target_number=t['target_number'],exact_poset_fit=isfit,common_precedence_count=len(P),valid_orders=len(F),linear_extensions=len(extensions),false_positive_orders=len(false),prime_implicants=target_primes,prime_implicants_with_negative_literals=target_negative,non_upward_readiness_functions=target_nonup,non_upward_on_reachable_prefixes=target_reachable_nonup))
    assert permlen==inp['expected_full_permutations']==408 and truths==inp['expected_readiness_truth_points']==384 and candidates==inp['expected_ternary_guard_candidates']==1566 and functions==38
    emit(dict(kind='summary',targets=9,permutations=permlen,exact_poset_fits=fit,false_positive_orders=falsepos,readiness_functions=functions,truth_points=truths,ternary_candidates=candidates,truth_completion_checks=checks,prime_implicants=primes,prime_implicants_with_negative_literals=negative,non_upward_functions=nonup,non_upward_on_reachable_prefixes=reachable_nonup,outcomes=outcomes,geometry='Inherited;not rerun',fresh_full_host_minima=False,universal_readiness_rule=False,assignments_complete=False))
if __name__=='__main__':run('scripts/construct_rs0003_readiness_guards.py',main,{},'certificates')
