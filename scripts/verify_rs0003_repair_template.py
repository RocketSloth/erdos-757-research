"""Separate named-set hypothesis and physical-edge check with fresh exact minima."""
from pathlib import Path
from functools import lru_cache
from collections import Counter
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_repair_template_io import run
R=Path(__file__).resolve().parents[1];D='audits/phase28-rs0003-repair-template'
def out(r):print(json.dumps(r,sort_keys=True,separators=(',',':')))
def main():
    def read(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
    data=read(D+'/certificates.jsonl');original=read('audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl');source=read('audits/phase28-rs0003-extension-minima/certificates.jsonl');models={r['tid']:r for r in original if r['kind']=='maximum_T'};cases={(r['tid'],r['bits']):r for r in original if r['kind']=='case'};old_cost={(r['tid'],r['mask']):r['cost'] for r in source if r['kind']=='minimum'}
    obligations=json.loads((R/'audits/phase28-rs0003-first-repair-kernel/next-repair-obligations.json').read_bytes())['remaining'];expected={(r['tid'],r['minimal_mask'],r['mask']) for r in obligations};audit=[r for r in data if r['kind']=='repair_audit'];assert len(audit)==len(expected)==119 and {(r['tid'],r['minimal_mask'],r['availability_mask']) for r in audit}==expected
    def vertices(mask):return frozenset(i for i in range(9) if mask&(2**i))
    def pairs(t,mask):return [x['pair'] for i,a in enumerate(models[t]['attachment_maps']) if i in vertices(mask) for x in a['incident']]
    def groups(edges):
        parent={v:v for e in edges for v in e}
        def find(v):
            while parent[v]!=v:parent[v]=parent[parent[v]];v=parent[v]
            return v
        for e in edges:
            for v in e:parent[find(v)]=find(e[0])
        g={}
        for e in edges:g.setdefault(find(e[0]),[]).append(e)
        return [tuple(sorted(a)) for a in g.values()]
    @lru_cache(None)
    def solve(edges):
        assert solve.cache_info().currsize<500000
        if not edges:return 0
        parts=groups(edges)
        if len(parts)>1:return sum(solve(p) for p in parts)
        e=min(edges,key=lambda x:(len(x),x));return 1+min(solve(tuple(d for d in edges if v not in d)) for v in e)
    def exact(edges):
        es={frozenset(e) for e in edges};minimal={e for e in es if not any(d<e for d in es)};return solve(tuple(sorted(tuple(sorted(e)) for e in minimal)))
    query=[r for r in data if r['kind']=='cost_query'];needed={(r['tid'],s) for r in audit for s in range(512) if vertices(s)<=vertices(r['selected_mask'])};assert len(query)==len(needed) and {(r['tid'],r['mask']) for r in query}==needed;fresh={}
    for r in query:
        t=r['tid'];s=r['mask'];value=exact(models[t]['residual_edges']+pairs(t,s));src=cases[t,s];assert value==r['tau']==src['tau'] and r['cost']==value-models[t]['base_tau']==old_cost[t,s] and r['credit']==s.bit_count()-r['cost']
        assert r['center_labels']==[v for i,v in enumerate(models[t]['T']) if i in vertices(s)]
        assert r['residual_cover']==src['residual_cover'] and r['full_cover']==src['full_cover'] and len(r['residual_cover'])==value and all(set(e)&set(r['residual_cover']) for e in models[t]['residual_edges']+pairs(t,s)) and all(set(e)&set(r['full_cover']) for e in original[0]['full_edges'])
        fresh[t,s]=r['cost'];out(dict(kind='fresh_minimum',tid=t,mask=s,tau=value,cost=r['cost']))
    def state(t,A):
        choices=[s for tt,s in old_cost if tt==t and vertices(s)<=vertices(A)];q=max(s.bit_count()-old_cost[t,s] for s in choices);zero=[s for s in choices if old_cost[t,s]==0];z=max(s.bit_count() for s in zero)
        return dict(mask=A,Q=q,rZ=z,Q_attainers=sorted(s for s in choices if s.bit_count()-old_cost[t,s]==q),rZ_attainers=sorted(s for s in zero if s.bit_count()==z))
    passed=0;failed=0;fit=Counter();physical=Counter();misses=0
    for r in audit:
        t=r['tid'];M=r['minimal_mask'];A=r['availability_mask'];S=r['selected_mask'];w=r['added_selection'];mv=vertices(M);wv=vertices(w)
        assert len(wv)==1 and not mv&wv and vertices(S)==mv|wv and vertices(S)<=vertices(A)
        original_record=source[r['source_record']];assert (original_record['tid'],original_record['minimal_mask'],original_record['mask'])==(t,M,A) and original_record['monotone_best_selection']==S and r['selected_center']==[v for i,v in enumerate(models[t]['T']) if i in wv]
        assert r['base']==state(t,M) and r['selected']==state(t,S) and r['ambient']==state(t,A) and r['ambient']['Q']==r['selected']['Q'] and r['ambient']['rZ']==r['selected']['rZ']
        assert {c['z'] for c in r['candidates']}=={2**i for i in mv} and len(r['candidates'])==len(mv);passing=0
        for c in r['candidates']:
            zv=vertices(c['z']);xv=mv-zv;X=sum(2**i for i in xv);queries=[s for s in range(512) if vertices(s)<=xv and vertices(s)!=xv];zero=[sum(2**i for i in (vertices(s)|wv)) for s in queries]
            failures=[]
            for s in zero:
                if fresh[t,s]!=0:failures.append(dict(hypothesis='proper-free-block-with-w-zero',mask=s,actual=fresh[t,s],expected='0'))
            for name,mask,ok,expected_value in [('X-positive',X,fresh[t,X]>=1,'>=1'),('z-positive',c['z'],fresh[t,c['z']]>=1,'>=1'),('full-upper',S,fresh[t,S]<=1,'<=1')]:
                if not ok:failures.append(dict(hypothesis=name,mask=mask,actual=fresh[t,mask],expected=expected_value))
            assert c['X']==X and c['m']==len(xv) and [q['mask'] for q in c['proper_zero_queries']]==zero and [q['cost'] for q in c['proper_zero_queries']]==[fresh[t,s] for s in zero] and c['failures']==failures and c['passes']==(not failures)
            assert c['X_labels']==[v for i,v in enumerate(models[t]['T']) if i in xv] and c['z_labels']==[v for i,v in enumerate(models[t]['T']) if i in zv] and c['X_cost']==fresh[t,X] and c['z_cost']==fresh[t,c['z']] and c['full_cost']==fresh[t,S]
            if not failures:
                passing+=1;passed+=1
                for s in range(512):
                    if vertices(s)<=vertices(S):assert fresh[t,s]==int(bool(vertices(s)&zv) or xv<=vertices(s))
                m=len(xv);assert (r['base']['Q'],r['base']['rZ'],r['selected']['Q'],r['selected']['rZ'])==(m,m-1,m+1,m) and r['base']['Q_attainers']==[M] and r['selected']['Q_attainers']==[S]
            else:failed+=1
        assert r['passing_candidates']==passing and passing>0;fit[str(passing)]+=1
        C=cases[t,M]['residual_cover'];N=cases[t,S]['residual_cover'];p=r['removed_point'];q=r['added_point'];assert r['old_cover']==C and r['new_cover']==N and set(N)==(set(C)-{p})|{q} and p in C and q not in C and len(C)==len(N)
        cr=[e for e in models[t]['residual_edges'] if not set(e)&(set(C)-{p})];co=[e for e in pairs(t,M) if not set(e)&(set(C)-{p})];new=pairs(t,w);missing=[e for e in new if not set(e)&set(C)]
        assert r['critical_residual_edges']==cr and r['critical_old_demand_pairs']==co and (cr or co) and all(q in e for e in cr+co) and r['new_pairs']==new and r['new_pairs_missing_in_old']==missing
        assert all(set(e)&set(N) for e in models[t]['residual_edges']+pairs(t,S)) and r['old_full_cover']==cases[t,M]['full_cover'] and r['new_full_cover']==cases[t,S]['full_cover']
        assert [h['pair'] for h in r['pair_hits']]==pairs(t,S) and all(h['hit'] in h['pair'] and h['hit'] in N for h in r['pair_hits'])
        # Reachability in the original residual independently verifies physical component labels.
        def component(v):
            reach={v};changed=True
            while changed:
                before=len(reach)
                for edge in models[t]['residual_edges']:
                    if set(edge)&reach:reach.update(edge)
                changed=len(reach)!=before
            return reach
        cp=component(p);cq=component(q);assert r['removed_component']==sorted(cp) and r['added_component']==sorted(cq) and r['same_original_component']==(cp==cq);physical[str(cp==cq)]+=1;misses+=bool(missing)
    control=next(r for r in data if r['kind']=='inherited_rank_countercontrol')['record'];assert control==next(r for r in source if r['kind']=='rank_hypothesis_countercontrol')
    s=data[-1];assert passed==179 and failed==118 and fit=={'1':59,'2':60} and s['selection_slice_union_minima']==len(query) and s['physical_same_component_histogram']==dict(physical) and s['no_exchange_failures']==misses
    out(dict(kind='independent_summary',remaining_repairs=119,candidate_splits=297,passing_splits=179,failed_splits=118,fit_histogram=dict(fit),fresh_union_minima=len(query),exact_recurrence_cached_states=solve.cache_info().currsize,physical_same_component_histogram=dict(physical),no_exchange_failures=misses,ambient_minima='Inherited PR89',geometry='Inherited,not rerun',universal_recovery=False))
if __name__=='__main__':run('scripts/verify_rs0003_repair_template.py',main,{'audits/phase28-rs0003-repair-template/certificates.jsonl':'ee876785a2d1b05fde44bfb89a0095126db8a9f2043476081e08b97805748a2f'},'independent')
