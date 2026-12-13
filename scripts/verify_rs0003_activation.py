"""Independent upward closure, literal cover binding, pivot-position counts and prefix DP."""
from pathlib import Path
from functools import lru_cache
from fractions import Fraction
import json,sys,math
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_activation_io import run
R=Path(__file__).resolve().parents[1]
def read(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
def emit(x):print(json.dumps(x,sort_keys=True,separators=(',',':')))
def main():
    inp=json.loads((R/'audits/phase28-rs0003-readiness-guards/next-activation-inputs.json').read_bytes());submitted=read('audits/phase28-rs0003-activation/certificates.jsonl');ps=read('audits/phase28-rs0003-paid-support/certificates.jsonl');pc=read('audits/phase28-rs0003-prefix-orders/certificates.jsonl')
    records={tuple(r['tag']):r for r in submitted if isinstance(r,dict) and r.get('kind')=='protocol'};raw=[r for r in submitted if isinstance(r,list)]
    subsets=perms=rterms=accepted=candidates=literal_invalid=literal_states=dpstates=0;counts={};literal_counts=[]
    def all_orders(labels):
        if not labels:return [[]]
        return [[j]+o for j in sorted(labels) for o in all_orders(set(labels)-{j})]
    def verify(n,truth,labels,tag):
        nonlocal subsets,perms,rterms,dpstates
        result=records[tuple(tag)];N=1<<n;free=N-1;pivot=N;full=(N<<1)-1
        on={X for X in range(N) if truth&(1<<X)};groups=sorted(X for X in on if not any(Y!=X and Y&X==Y for Y in on))
        assert result['free_actions']==n and result['guard_truth']==truth and result['labels']==labels and result['minimal_group_masks']==groups
        prefixset={0};census=[];valid=[];position={j:i for i,j in enumerate(labels)}
        for order in all_orders(set(labels)):
            S=0;bad=None
            for step,j in enumerate(order,1):
                i=position[j]
                if i==n and S&free not in on and bad is None:bad=step
                S|=1<<i
                if bad is None:prefixset.add(S)
            census.append([order,bad]);perms+=1;assert perms<=100000
            if bad is None:valid.append(order)
        expected_family=sorted(list(range(N))+[X|pivot for X in sorted(on)])
        assert result['permutations']==census and result['valid_orders']==valid and result['feasible_prefix_masks']==sorted(prefixset)==expected_family
        @lru_cache(None)
        def ways(S):
            if not S:return 1
            return sum(ways(S&~(1<<j)) for j in range(n+1) if S&(1<<j) and (j!=n or (S&~pivot)&free in on))
        dp=[ways(S) for S in range(1<<(n+1))];dpstates+=len(dp);assert result['dp_counts']==dp
        for S in prefixset:
            subsets+=1
            assert not S or any(S&(1<<j) and S&~(1<<j) in prefixset for j in range(n+1))
        for X in prefixset:
            for Y in prefixset:subsets+=1;assert X|Y in prefixset
        sinks=[]
        for S in sorted(prefixset):
            available=[j for j in range(n+1) if not S&(1<<j) and (j!=n or S&free in on)]
            if not available:sinks.append(S)
        full_feasible=free in on;assert result['sinks']==sinks==([full] if full_feasible else [free]) and result['full_feasible']==full_feasible
        by_position=sum(math.factorial(X.bit_count())*math.factorial(n-X.bit_count()) for X in on)
        expected_terms=[];qsum=Fraction(0)
        for J in range(1,1<<len(groups)):
            union=0
            for k,G in enumerate(groups):
                if J&(1<<k):union|=G
            value=Fraction((-1)**(J.bit_count()+1),union.bit_count()+1);expected_terms.append([J,union,str(value)]);qsum+=value;rterms+=1;assert rterms<=100000
        assert result['ie_terms']==expected_terms and qsum*math.factorial(n+1)==by_position==dp[-1]==len(valid)==result['formula_count']
        assert subsets<=10000000
        emit(dict(kind='checked_protocol',tag=tag,free_actions=n,truth=truth,minimal_group_masks=groups,feasible_prefixes=len(prefixset),full_feasible=full_feasible,formula_dp_position_permutation_count=by_position))
        return result
    for protocol in inp['protocols']:
        t=next(r for r in pc if r.get('kind')=='target_cube' and r['target_number']==protocol['target_number']);tid=t['tid'];B=t['changed_components'];domain=14 if tid==14 else 391
        m=next(x for x in ps if x.get('kind')=='model' and x['tid']==tid);C=sorted([x for x in ps if x.get('kind')=='component_profiles' and x['tid']==tid],key=lambda c:c['index']);A=[a for i,a in enumerate(m['T']) if domain&(1<<i)]
        pairs={a['center']:[set(z['pair']) for z in a['incident']] for a in m['attachment_maps'] if a['center'] in A};E=[set(e) for e in m['residual_edges']]+[set(z['pair'])|{a['center']} for a in m['attachment_maps'] for z in a['incident']]
        values=[]
        for state in t['states']:
            q=state['choices'];D=set().union(*(set(c['profiles'][q[j]]['cover']) for j,c in enumerate(C)));paid=sum(c['profiles'][q[j]]['cost'] for j,c in enumerate(C));S={a for a in A if all(D&p for p in pairs[a])};H=D|(set(m['T'])-S);score=len(S)-paid
            assert all(H&e for e in E) and len(D)==m['baseline']+paid and state['score']==score and state['cost']==paid and state['selected']==sorted(S) and state['residual_cover']==sorted(D) and state['full_cover']==sorted(H)
            values.append(score);literal_states+=1
        labels=protocol['free_components']+[protocol['paid_pivot']];n=len(labels)-1;pivot_index=B.index(labels[-1]);truth=0
        for X in range(1<<n):
            mask=sum(1<<B.index(j) for i,j in enumerate(labels[:-1]) if X&(1<<i))
            actual=values[mask|1<<pivot_index]>=values[mask]
            expected=any(set(G)<={labels[i] for i in range(n) if X&(1<<i)} for G in protocol['preparation_groups']);assert actual==expected
            if actual:truth|=1<<X
        for i,j in enumerate(B):
            if j==labels[-1]:continue
            assert all(values[X|1<<i]>=values[X] for X in range(1<<len(B)) if not X&(1<<i))
        result=verify(n,truth,labels,['literal',protocol['target_number']]);assert result['valid_orders']==protocol['verified_valid_orders']
        for order,bad in result['permutations']:
            old=next(x for x in t['orders'] if x['order']==order);assert bad==old['first_decline_step'];literal_invalid+=bad is not None
        literal_counts.append(result['formula_count'])
    index=0
    for n in inp['abstract_control_free_actions']:
        N=1<<n;upsets=[sum(1<<Y for Y in range(N) if X&Y==X) for X in range(N)]
        for truth in range(1<<N):
            row=raw[index];index+=1;candidates+=1;assert candidates<=100000
            closure=0
            for X in range(N):
                if truth&(1<<X):closure|=upsets[X];subsets+=1
            upward=closure==truth;assert row[:3]==[n,truth,upward]
            if not upward:
                X,Y=row[3];assert X&Y==X and (X^Y).bit_count()==1 and truth&(1<<X) and not truth&(1<<Y)
                continue
            assert row[3] is None;accepted+=1;counts[str(n)]=counts.get(str(n),0)+1
            verify(n,truth,list(range(n+1)),['abstract',n,truth])
    summary=next(r for r in submitted if isinstance(r,dict) and r.get('kind')=='summary')
    assert index==len(raw)==candidates==65814 and literal_states==176 and literal_invalid==198 and len(records)==9+accepted
    for key,value in dict(literal_protocols=9,literal_order_counts=literal_counts,literal_invalid_orders=literal_invalid,candidate_boolean_tables=candidates,accepted_upward_guards=accepted,accepted_by_free_actions=counts,rejected_non_upward_tables=candidates-accepted,permutations_checked=perms,rational_terms=rterms).items():assert summary[key]==value,key
    assert summary['subset_checks']<=10000000 and subsets<=10000000
    emit(dict(kind='summary',literal_protocols=9,literal_states_checked=literal_states,literal_order_counts=literal_counts,literal_invalid_orders=literal_invalid,candidate_boolean_tables=candidates,accepted_upward_guards=accepted,accepted_by_free_actions=counts,rejected_non_upward_tables=candidates-accepted,independent_subset_checks=subsets,dp_action_states=dpstates,permutations_checked=perms,rational_terms=rterms,method='Independent upset closure/literal covers/recursive orders/backward DP/pivot-position counts',geometry='Inherited;not rerun',fresh_full_host_minima=False,arbitrary_host_protocol_existence=False,universal_weighted_bound=False,assignments_complete=False))
if __name__=='__main__':run('scripts/verify_rs0003_activation.py',main,{'scripts/construct_rs0003_activation.py':'f8db5f6c65af5940d9b965540415e7c56c3bea5a9f3742670a5febc9e794d0e1','audits/phase28-rs0003-activation/certificates.jsonl':'df48001f19979b9b9644f2316a2658d7b37cb394e8b4765aba49b6c27459d9bd'},'independent')
