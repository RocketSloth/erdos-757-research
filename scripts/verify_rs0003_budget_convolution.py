"""Separate binary minima for both copies and complete exact direct-sum pair audit."""
from pathlib import Path
from functools import lru_cache
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_budget_convolution_io import run
R=Path(__file__).resolve().parents[1];D='audits/phase28-rs0003-budget-convolution';INF=10**9
def emit(r):print(json.dumps(r,sort_keys=True,separators=(',',':')))
def main():
    def read(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
    data=read(D+'/certificates.jsonl');src=read('audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl');parent=read('audits/phase28-rs0003-paid-support/independent.jsonl');m=next(r for r in src if r['kind']=='maximum_T' and r['tid']==10);setup=data[0];assert setup['tid']==10 and setup['domain_mask']==383 and setup['source_T']==m['T'];copies=setup['copies'];assert len(copies)==2;named0=[v for i,v in enumerate(m['T']) if 383>>i&1];G0=[e for e in src[0]['full_edges'] if 28 not in e];V0=set(range(101))-{28}
    for j,c in enumerate(copies):
        off=101*j;assert c['index']==j and c['offset']==off and c['vertices']==sorted(v+off for v in V0) and c['residual_vertices']==[v+off for v in m['vertices']] and c['named_centers']==[v+off for v in named0]
        assert len(c['edges'])==58 and {tuple(sorted(e)) for e in c['edges']}=={tuple(sorted(v+off for v in e)) for e in G0} and c['residual_edges']==[[v+off for v in e] for e in m['residual_edges']]
        maps=[dict(coordinate=i,center=a['center']+off,pairs=[[v+off for v in q['pair']] for q in a['incident']]) for i,a in enumerate(m['attachment_maps']) if 383>>i&1];assert c['attachment_maps']==maps
        assert set(c['vertices'])==set(c['residual_vertices'])|set(c['named_centers']) and not set(c['residual_vertices'])&set(c['named_centers'])
        rebuilt=c['residual_edges']+[[a['center'],*p] for a in maps for p in a['pairs']];assert {frozenset(e) for e in rebuilt}=={frozenset(e) for e in c['edges']}
    assert not set(copies[0]['vertices'])&set(copies[1]['vertices']);V=[v for c in copies for v in c['vertices']];E=[e for c in copies for e in c['edges']];T=[v for c in copies for v in c['named_centers']];assert len(V)==len(set(V))==200 and len(E)==116 and len(T)==16 and max(sum(v in e for e in E) for v in V)==3 and all(sum(v in e for e in E)==3 for v in T) and all(len(set(e)&set(T))<=1 for e in E)
    assert len({frozenset(e) for e in E})==116 and all(len(set(e)&set(f))<=1 for i,e in enumerate(E) for f in E[i+1:])
    def canon(es):
        ss=set(es)
        if 0 in ss:return (0,)
        return tuple(sorted(e for e in ss if not any(d!=e and d&e==d for d in ss)))
    @lru_cache(None)
    def binary(es):
        assert binary.cache_info().currsize<500000
        if not es:return 0
        if es[0]==0:return INF
        single=[e for e in es if e.bit_count()==1]
        if single:
            F=0
            for e in single:F|=e
            return F.bit_count()+binary(canon(e for e in es if not e&F))
        pending=set(es);parts=[]
        while pending:
            part={pending.pop()};vs=next(iter(part))
            while True:
                add={e for e in pending if e&vs}
                if not add:break
                pending-=add;part|=add
                for e in add:vs|=e
            parts.append(tuple(sorted(part)))
        if len(parts)>1:return sum(binary(p) for p in parts)
        counts={}
        for e in es:
            bits=e
            while bits:v=bits&-bits;counts[v]=counts.get(v,0)+1;bits-=v
        bit=max(counts,key=lambda v:(counts[v],-v));return min(1+binary(canon(e for e in es if not e&bit)),binary(canon(e&~bit for e in es)))
    def minimum(es):return binary(canon(sum(1<<v for v in e) for e in es))
    saved={r['mask']:r for r in data if isinstance(r,dict) and r['kind']=='one_copy_minimum'};domain=sorted(s for s in range(512) if not s&~383);assert len(saved)==len(domain)==256 and set(saved)==set(domain);old={r['mask']:r['cost'] for r in parent if r['kind']=='fresh_minimum' and r['tid']==10};cost=[{},{}];fresh_count=0
    for j,c in enumerate(copies):
        assert minimum(c['residual_edges'])==26
        for s in domain:
            pairs=[p for a in c['attachment_maps'] if s>>a['coordinate']&1 for p in a['pairs']];tau=minimum(c['residual_edges']+pairs);r=saved[s];cost[j][s]=tau-26;assert r['tau']==tau and r['cost']==cost[j][s]==old[s] and r['credit']==s.bit_count()-cost[j][s]
            C=[v+c['offset'] for v in r['residual_cover']];FC=[v+c['offset'] for v in r['full_cover']];selected={a['center'] for a in c['attachment_maps'] if s>>a['coordinate']&1};assert len(C)==len(set(C))==tau and set(C)<=set(c['residual_vertices']) and all(set(e)&set(C) for e in c['residual_edges']+pairs) and set(FC)==set(C)|(set(c['named_centers'])-selected) and len(FC)==34-r['credit'] and all(set(e)&set(FC) for e in c['edges'])
            emit(dict(kind='copy_minimum',copy=j,mask=s,tau=tau,cost=cost[j][s]));fresh_count+=1
    layerrow=next(r for r in data if isinstance(r,dict) and r['kind']=='exact_cost_layers');layers=layerrow['layers'];assert len(layers)==6
    for r in layers:
        ss=[s for s in domain if cost[0][s]==r['cost']];q=max(s.bit_count()-cost[0][s] for s in ss);assert r['Q_exact']==q and r['attainers']==[s for s in ss if s.bit_count()-cost[0][s]==q]
    assert layerrow['budget_values']==[2,3,3,3,3,3]
    table=[r for r in data if isinstance(r,list)];assert len(table)==65536 and len({(r[0],r[1]) for r in table})==65536;checked=[];count=0
    for r,(a,b) in zip(table,((a,b) for a in domain for b in domain),strict=True):
        count+=1;assert count<=2000000;c=cost[0][a]+cost[1][b];q=a.bit_count()+b.bit_count()-c;assert r==[a,b,c,q];checked.append([a,b,c,q]);emit([a,b,c,q])
    budgets=[r for r in data if isinstance(r,dict) and r['kind']=='budget'];assert [r['budget'] for r in budgets]==[0,1,2]
    for r in budgets:
        b=r['budget'];ok=[p for p in checked if p[2]<=b];q=max(p[3] for p in ok);rank=max(p[0].bit_count()+p[1].bit_count() for p in ok);att=[[a,c] for a,c,w,v in ok if v==q];ra=[[a,c] for a,c,w,v in ok if a.bit_count()+c.bit_count()==rank]
        assert r['Q']==q==4+b and r['rank']==rank and r['Q_attainers']==att and r['rank_attainers']==ra and r['minimum_lifted_full_cover']==68-q
    for b in range(11):
        expected=max(r[3] for r in checked if r[2]<=b);convolution=max(x['Q_exact']+y['Q_exact'] for x in layers for y in layers if x['cost']+y['cost']<=b);assert expected==convolution==4+min(b,2)
    u=next(r for r in data if isinstance(r,dict) and r['kind']=='unrestricted');q=max(r[3] for r in checked);att=[[a,b] for a,b,c,v in checked if v==q];higher=[[a,b] for a,b,c,v in checked if v==q and c>2];assert u['Q']==q==6 and u['attainers']==att and u['higher_than_budget2_attainers']==higher and len(att)==2304 and len(higher)==2108 and u['full_graph_tau']==68-q==62
    w=next(r for r in data if isinstance(r,dict) and r['kind']=='joint_witness');a=w['left'];b=w['right'];C=sorted(saved[a]['residual_cover']+[v+101 for v in saved[b]['residual_cover']]);FC=sorted(saved[a]['full_cover']+[v+101 for v in saved[b]['full_cover']]);assert w['residual_cover']==C and w['full_cover']==FC and w['total_cost']==cost[0][a]+cost[1][b]==2 and w['credit']==6 and len(C)==54 and len(FC)==62 and all(set(e)&set(FC) for e in E)
    ps=read('audits/phase28-rs0003-paid-support/certificates.jsonl');alloc=[]
    for j,s in enumerate([a,b]):
        for comp in [r for r in ps if r['kind']=='component_profiles' and r['tid']==10]:
            part=sorted(set(saved[s]['residual_cover'])&set(comp['vertices']));P=sorted(set(part)&set(comp['boundary']));excess=len(part)-comp['tau'];assert excess in [0,1]
            if excess:
                ban=set(comp['boundary'])-set(P);es=[list(set(e)-ban) for e in comp['edges']]+[[v] for v in P];assert minimum(es)==len(part);alloc.append(dict(copy=j,component=comp['index'],excess=excess,projection=P,local_cover=part))
    assert w['paid_components']==alloc and len(alloc)==sum(r['excess'] for r in alloc)==2
    emit(dict(kind='independent_summary',fresh_copy_minima=fresh_count,paid_profile_lower_queries=2,exact_pair_evaluations=count,binary_cached_states=binary.cache_info().currsize,budget_credits=[4,5,6],all_budget_levels_checked=11,residual_tau=52,full_graph_tau=62,unrestricted_attainers=len(att),higher_cost_unrestricted_attainers=len(higher),arithmetic_union_verified=False,universal_recovery=False))
if __name__=='__main__':run('scripts/verify_rs0003_budget_convolution.py',main,{'audits/phase28-rs0003-budget-convolution/certificates.jsonl':'d78e3b90050196f1af80f2eebd668225801bef98c4ed6f72d32cf39e8fbeca1e'},'independent')
