"""Literal disjoint-copy construction,exact one-copy minima and budget convolution."""
from pathlib import Path
from functools import lru_cache
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_budget_convolution_io import run
R=Path(__file__).resolve().parents[1]
def emit(r):print(json.dumps(r,sort_keys=True,separators=(',',':')))
def main():
    rows=[json.loads(s) for s in (R/'audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl').read_bytes().splitlines()];m=next(r for r in rows if r['kind']=='maximum_T' and r['tid']==10);T=m['T'];B=383;named=[v for i,v in enumerate(T) if B>>i&1];V=sorted(set(m['vertices'])|set(named));E=m['residual_edges'];G=E+[q['edge'] for i,a in enumerate(m['attachment_maps']) if B>>i&1 for q in a['incident']];assert V==[v for v in range(101) if v!=28] and len(G)==58 and {tuple(sorted(e)) for e in G}=={tuple(sorted(e)) for e in rows[0]['full_edges'] if 28 not in e}
    copies=[dict(index=j,offset=101*j,vertices=[v+101*j for v in V],residual_vertices=[v+101*j for v in m['vertices']],named_centers=[v+101*j for v in named],edges=[[v+101*j for v in e] for e in G],residual_edges=[[v+101*j for v in e] for e in E],attachment_maps=[dict(coordinate=i,center=a['center']+101*j,pairs=[[v+101*j for v in q['pair']] for q in a['incident']]) for i,a in enumerate(m['attachment_maps']) if B>>i&1]) for j in range(2)]
    vv=[v for c in copies for v in c['vertices']];ee=[e for c in copies for e in c['edges']];nn=[v for c in copies for v in c['named_centers']];assert len(vv)==len(set(vv))==200 and len(ee)==116 and len(nn)==len(set(nn))==16 and max(sum(v in e for e in ee) for v in vv)==3 and all(sum(v in e for e in ee)==3 for v in nn) and all(len(set(e)&set(nn))<=1 for e in ee)
    assert all(len(set(e)&set(f))<=1 for i,e in enumerate(ee) for f in ee[i+1:])
    emit(dict(kind='instance',source_base='884f55b6aacad5446b6f10131d73abd8a5307f52',tid=10,domain_mask=B,source_T=T,copies=copies,graph_vertices=200,graph_edges=116,residual_vertices=184,residual_edges=68,named_centers=16,scope='Graph/demand system;arithmetic union unverified'))
    def groups(es):
        pending=list(es);out=[]
        while pending:
            g=[pending.pop()];vs=set(g[0])
            while True:
                hit=[e for e in pending if vs&set(e)]
                if not hit:break
                for e in hit:pending.remove(e);g.append(e);vs.update(e)
            out.append(tuple(sorted(g)))
        return out
    @lru_cache(None)
    def solve(es):
        assert solve.cache_info().currsize<500000
        if not es:return 0
        gs=groups(es)
        if len(gs)>1:return sum(solve(g) for g in gs)
        e=min(es,key=lambda e:(len(e),e));return 1+min(solve(tuple(d for d in es if v not in d)) for v in e)
    def minimum(es):
        ss={frozenset(e) for e in es};ss={e for e in ss if not any(d<e for d in ss)};return solve(tuple(sorted(tuple(sorted(e)) for e in ss)))
    assert minimum(E)==26;domain=[s for s in range(512) if not s&~B];cases={r['bits']:r for r in rows if r['kind']=='case' and r['tid']==10};fresh={}
    for s in domain:
        ps=[q['pair'] for i,a in enumerate(m['attachment_maps']) if s>>i&1 for q in a['incident']];tau=minimum(E+ps);src=cases[s];C=src['residual_cover'];f=tau-26;assert tau==len(C)==src['tau'] and f==src['extra'] and set(C)<=set(m['vertices']) and all(set(e)&set(C) for e in E+ps);credit=s.bit_count()-f;full=sorted(set(C)|(set(named)-{v for i,v in enumerate(T) if s>>i&1}));assert len(full)==34-credit and all(set(e)&set(full) for e in G);fresh[s]=dict(cost=f,credit=credit,residual_cover=C,full_cover=full);emit(dict(kind='one_copy_minimum',mask=s,tau=tau,**fresh[s]))
    layers=[]
    for r in range(max(f['cost'] for f in fresh.values())+1):
        choices=[s for s in domain if fresh[s]['cost']==r];q=max(fresh[s]['credit'] for s in choices);layers.append(dict(cost=r,Q_exact=q,attainers=[s for s in choices if fresh[s]['credit']==q]))
    emit(dict(kind='exact_cost_layers',layers=layers,budget_values=[max(f['credit'] for f in fresh.values() if f['cost']<=b) for b in range(len(layers))]))
    table=[];candidate_count=0
    for a in domain:
        for b in domain:
            candidate_count+=1;assert candidate_count<=2000000;c=fresh[a]['cost']+fresh[b]['cost'];q=fresh[a]['credit']+fresh[b]['credit'];row=[a,b,c,q];table.append(row);emit(row)
    assert len(table)==65536
    for budget in [0,1,2]:
        ok=[r for r in table if r[2]<=budget];q=max(r[3] for r in ok);rank=max(r[0].bit_count()+r[1].bit_count() for r in ok);att=[[r[0],r[1]] for r in ok if r[3]==q];ratt=[[r[0],r[1]] for r in ok if r[0].bit_count()+r[1].bit_count()==rank];conv=max(x['Q_exact']+y['Q_exact'] for x in layers for y in layers if x['cost']+y['cost']<=budget);assert q==conv==4+budget;emit(dict(kind='budget',budget=budget,Q=q,rank=rank,Q_attainers=att,rank_attainers=ratt,minimum_lifted_full_cover=68-q))
    q=max(r[3] for r in table);att=[[a,b] for a,b,c,v in table if v==q];higher=[[a,b] for a,b,c,v in table if v==q and c>2];assert q==6 and len(att)==2304 and len(higher)==2108
    emit(dict(kind='unrestricted',Q=q,attainers=att,higher_than_budget2_attainers=higher,full_graph_tau=62))
    witness=next(r for r in table if r[2]==2 and r[3]==6);a,b,c,q=witness;res=sorted(fresh[a]['residual_cover']+[v+101 for v in fresh[b]['residual_cover']]);full=sorted(fresh[a]['full_cover']+[v+101 for v in fresh[b]['full_cover']]);assert len(res)==54 and len(full)==62 and all(set(e)&set(full) for e in ee)
    paid_source=[json.loads(s) for s in (R/'audits/phase28-rs0003-paid-support/certificates.jsonl').read_bytes().splitlines()];paid=[]
    for j,s in enumerate([a,b]):
        for comp in [r for r in paid_source if r['kind']=='component_profiles' and r['tid']==10]:
            part=sorted(set(fresh[s]['residual_cover'])&set(comp['vertices']));projection=sorted(set(part)&set(comp['boundary']));profile=next(p for p in comp['profiles'] if p['support']==projection);excess=len(part)-comp['tau'];assert excess==profile['cost']
            if excess:paid.append(dict(copy=j,component=comp['index'],excess=excess,projection=projection,local_cover=part))
    assert len(paid)==sum(p['excess'] for p in paid)==2;emit(dict(kind='joint_witness',left=a,right=b,total_cost=2,credit=6,residual_cover=res,full_cover=full,paid_components=paid))
    emit(dict(kind='summary',copies=2,graph_vertices=200,graph_edges=116,named_centers=16,one_copy_minima=256,pair_states=65536,pair_candidates=candidate_count,producer_exact_cached_states=solve.cache_info().currsize,residual_tau=52,full_graph_tau=62,budget_credits=[4,5,6],unrestricted_Q=6,unrestricted_attainers=len(att),unrestricted_attainers_beyond_budget2=len(higher),arithmetic_union_verified=False,universal_recovery=False,assignments_complete=False))
if __name__=='__main__':run('scripts/construct_rs0003_budget_convolution.py',main,{},'certificates')
