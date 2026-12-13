"""Conditional activation: complete Boolean-table controls and exact IE/DP/orders."""
from pathlib import Path
from itertools import permutations
from fractions import Fraction
import json,sys,math
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_activation_io import run
R=Path(__file__).resolve().parents[1]
def emit(x):print(json.dumps(x,sort_keys=True,separators=(',',':')))
def main():
    inp=json.loads((R/'audits/phase28-rs0003-readiness-guards/next-activation-inputs.json').read_bytes());rg=[json.loads(s) for s in (R/'audits/phase28-rs0003-readiness-guards/certificates.jsonl').read_bytes().splitlines()];pc=[json.loads(s) for s in (R/'audits/phase28-rs0003-prefix-orders/certificates.jsonl').read_bytes().splitlines()]
    candidates=accepted=subsets=perms=rterms=literal_invalid=0;counts={};literal_counts=[]
    def test(n,truth,labels,tag):
        nonlocal subsets,perms,rterms
        N=1<<n;free=N-1;pivot=N;full=(N<<1)-1
        groups=[]
        for X in range(N):
            if not truth>>X&1:continue
            smaller=[Y for Y in range(N) if Y!=X and Y&X==Y];subsets+=len(smaller)
            if not any(truth>>Y&1 for Y in smaller):groups.append(X)
        family=[X for X in range(N)]+[X|pivot for X in range(N) if truth>>X&1];family.sort()
        dp=[0]*(1<<(n+1));dp[0]=1
        def enabled(S):
            return [j for j in range(n) if not S>>j&1]+([n] if not S&pivot and truth>>(S&free)&1 else [])
        for S in range(len(dp)):
            for j in enabled(S):dp[S|1<<j]+=dp[S];subsets+=1
        reachable=[S for S,v in enumerate(dp) if v];assert reachable==family
        for S in family:
            subsets+=1
            assert not S or any(S>>j&1 and (S&~(1<<j)) in family for j in range(n+1))
        for X in family:
            for Y in family:subsets+=1;assert X|Y in family
        sinks=[S for S in family if not enabled(S)];full_feasible=bool(truth>>(N-1)&1)
        assert sinks==([full] if full_feasible else [free])
        terms=[];total=Fraction(0)
        for J in range(1,1<<len(groups)):
            union=0
            for i,G in enumerate(groups):
                if J>>i&1:union|=G
            q=Fraction(1 if J.bit_count()%2 else -1,union.bit_count()+1);total+=q;terms.append([J,union,str(q)]);rterms+=1;assert rterms<=100000
        exact=total*math.factorial(n+1);assert exact.denominator==1
        census=[];valid=[]
        for order in permutations(range(n+1)):
            S=0;bad=None
            for step,j in enumerate(order,1):
                if j==n and not truth>>(S&free)&1 and bad is None:bad=step
                S|=1<<j
            mapped=[labels[j] for j in order];census.append([mapped,bad]);perms+=1;assert perms<=100000
            if bad is None:valid.append(mapped)
        census.sort(key=lambda x:x[0]);valid.sort();assert exact==dp[-1]==len(valid)
        assert subsets<=10000000
        return dict(kind='protocol',tag=tag,free_actions=n,guard_truth=truth,labels=labels,minimal_group_masks=groups,feasible_prefix_masks=family,dp_counts=dp,sinks=sinks,full_feasible=full_feasible,ie_terms=terms,formula_count=int(exact),permutations=census,valid_orders=valid)
    for protocol in inp['protocols']:
        target=protocol['target_number'];labels=protocol['free_components']+[protocol['paid_pivot']];n=len(labels)-1
        groups=[sum(1<<labels.index(j) for j in G) for G in protocol['preparation_groups']]
        truth=sum(1<<X for X in range(1<<n) if any(X&G==G for G in groups))
        pivot_guard=next(x for x in rg if x.get('kind')=='readiness' and x['target_number']==target and x['component']==protocol['paid_pivot'])
        assert labels[:-1]==pivot_guard['other_components'] and [X for X in range(1<<n) if truth>>X&1]==pivot_guard['enabled_assignments']
        for guard in [x for x in rg if x.get('kind')=='readiness' and x['target_number']==target and x['component']!=protocol['paid_pivot']]:assert all(x['enabled'] for x in guard['truth'])
        result=test(n,truth,labels,['literal',target]);assert result['valid_orders']==protocol['verified_valid_orders']
        cube=next(x for x in pc if x.get('kind')=='target_cube' and x['target_number']==target)
        for order,bad in result['permutations']:
            old=next(x for x in cube['orders'] if x['order']==order);assert bad==old['first_decline_step']
            literal_invalid+=bad is not None
        emit(result);literal_counts.append(result['formula_count'])
    for n in inp['abstract_control_free_actions']:
        N=1<<n
        for truth in range(1<<N):
            candidates+=1;assert candidates<=100000;witness=None
            for X in range(N):
                if not truth>>X&1:continue
                for j in range(n):
                    if X>>j&1:continue
                    subsets+=1
                    if not truth>>(X|1<<j)&1:witness=[X,X|1<<j];break
                if witness is not None:break
            emit([n,truth,witness is None,witness])
            if witness is not None:continue
            accepted+=1;counts[str(n)]=counts.get(str(n),0)+1;emit(test(n,truth,list(range(n+1)),['abstract',n,truth]))
    assert candidates==inp['expected_candidate_boolean_tables']==65814 and literal_invalid==198
    emit(dict(kind='summary',literal_protocols=9,literal_order_counts=literal_counts,literal_invalid_orders=literal_invalid,candidate_boolean_tables=candidates,accepted_upward_guards=accepted,accepted_by_free_actions=counts,rejected_non_upward_tables=candidates-accepted,subset_checks=subsets,permutations_checked=perms,rational_terms=rterms,geometry='Inherited;not rerun',fresh_full_host_minima=False,arbitrary_host_protocol_existence=False,universal_weighted_bound=False,assignments_complete=False))
if __name__=='__main__':run('scripts/construct_rs0003_activation.py',main,{},'certificates')
