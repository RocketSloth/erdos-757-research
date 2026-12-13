"""Exact forced/banned binary-cover profiles and budget-one cost/coverage composition."""
from pathlib import Path
from functools import lru_cache
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_paid_support_io import run
R=Path(__file__).resolve().parents[1];INF=10**9
def emit(r):print(json.dumps(r,sort_keys=True,separators=(',',':')))
def points(m):return [i for i in range(m.bit_length()) if m>>i&1]
def main():
    def read(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
    rows=read('audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl');old=read('audits/phase28-rs0003-support-composition/certificates.jsonl');prior=read('audits/phase28-rs0003-extension-minima/certificates.jsonl');inp=json.loads((R/'audits/phase28-rs0003-support-composition/next-paid-support-inputs.json').read_bytes());tot=dict(components=0,profile_queries=0,zero_profiles=0,paid_profiles=0,composition_candidates=0,coverage_states=0,cost0=0,cost1=0,cost_gt1=0,availability_states=0,unrestricted_credit_gaps=0)
    def norm(es):
        ss=set(es)
        if 0 in ss:return (0,)
        return tuple(sorted(e for e in ss if not any(d!=e and d&e==d for d in ss)))
    @lru_cache(None)
    def binary(es):
        assert binary.cache_info().currsize<500000
        if not es:return 0,0
        if es[0]==0:return INF,0
        singles=[e for e in es if e.bit_count()==1]
        if singles:
            f=0
            for e in singles:f|=e
            n,c=binary(norm(e for e in es if not e&f));return n+f.bit_count(),c|f
        unseen=list(es);groups=[]
        while unseen:
            group=[unseen.pop()];vs=group[0]
            while True:
                hit=[e for e in unseen if e&vs]
                if not hit:break
                for e in hit:unseen.remove(e);group.append(e);vs|=e
            groups.append(tuple(sorted(group)))
        if len(groups)>1:
            values=[binary(g) for g in groups];return sum(n for n,c in values),sum(c for n,c in values)
        vertices=points(sum(1<<v for v in {v for e in es for v in points(e)}));v=max(vertices,key=lambda v:(sum(bool(e>>v&1) for e in es),-v));bit=1<<v
        n,c=binary(norm(e for e in es if not e&bit));inc=(n+1,c|bit);exc=binary(norm(e&~bit for e in es));return min(inc,exc)
    def exact(es,F=0,ban=0):
        assert not F&ban;n,c=binary(norm(e&~ban for e in es if not e&F));return (INF,0) if n>=INF else (F.bit_count()+n,F|c)
    emit(dict(kind='input',source_base='bdcc5026909f22ebd6b1c0ed89336519d904c960',domains=inp['domains'],budget=1,geometry='Inherited,not rerun'))
    for dom in inp['domains']:
        tid=dom['tid'];B=dom['domain_mask'];m=next(r for r in rows if r['kind']=='maximum_T' and r['tid']==tid);E=m['residual_edges'];T=m['T'];comps=[r for r in old if r['kind']=='component_profiles' and r['tid']==tid];demands=[dict(coordinate=i,center=a['center'],pair=q['pair']) for i,a in enumerate(m['attachment_maps']) if B>>i&1 for q in a['incident']];profiles=[]
        emit(dict(kind='model',tid=tid,domain_mask=B,T=T,vertices=m['vertices'],residual_edges=E,attachment_maps=m['attachment_maps'],baseline=m['base_tau'],demands=demands))
        for c in comps:
            es=tuple(sorted(sum(1<<v for v in e) for e in c['edges']));tau,_=exact(es);assert tau==c['tau'];boundary=c['boundary'];ub=sum(1<<v for v in boundary);assert 2**len(boundary)<=4096;queries=[];ps=[]
            for s in range(2**len(boundary)):
                F=sum(1<<v for i,v in enumerate(boundary) if s>>i&1);value,cover=exact(es,F,ub&~F);cost=value-tau if value<INF else None;queries.append(dict(support=points(F),minimum=value if value<INF else None,cost=cost));tot['profile_queries']+=1
                if cost is not None and cost<=1:
                    assert cost>=0 and cover.bit_count()==value;ps.append(dict(support=points(F),cost=cost,cover=points(cover)));tot['zero_profiles' if cost==0 else 'paid_profiles']+=1
            assert {tuple(p['support']) for p in ps if p['cost']==0}=={tuple(p['support']) for p in c['profiles']}
            r=dict(kind='component_profiles',tid=tid,index=c['index'],vertices=c['vertices'],edges=c['edges'],boundary=boundary,tau=tau,packing=c['packing'],profile_queries=queries,profiles=ps);emit(r);profiles.append(r);tot['components']+=1
        cov={(0,0):0};partial_tau=0
        for c in profiles:
            pp=[]
            for p in c['profiles']:
                hits=sum(1<<k for k,d in enumerate(demands) if set(p['support'])&set(d['pair']));pp.append((p['cost'],hits,sum(1<<v for v in p['cover'])))
            new={}
            for (a,ma),ca in cov.items():
                for b,mb,cb in pp:
                    if a+b>1:continue
                    tot['composition_candidates']+=1;assert tot['composition_candidates']<=2000000;key=(a+b,ma|mb);cover=ca|cb
                    if key not in new or cover<new[key]:new[key]=cover
            keep=[]
            for w,k in sorted(new,key=lambda x:(x[0],-x[1].bit_count(),x[1])):
                if not any(v<=w and k&q==k for v,q in keep):keep.append((w,k))
            cov={k:new[k] for k in sorted(keep)};assert len(cov)<=8192;partial_tau+=c['tau'];assert all(C.bit_count()==partial_tau+w for (w,k),C in cov.items())
        tot['coverage_states']+=len(cov);emit(dict(kind='cost_coverage_antichain',tid=tid,coverage=[dict(cost=w,mask=k,residual_cover=points(C)) for (w,k),C in cov.items()]))
        domain=[s for s in range(512) if not s&~B];inherited={r['mask']:r['cost'] for r in prior if r['kind']=='minimum' and r['tid']==tid};costs={}
        for s in domain:
            need=sum(1<<k for k,d in enumerate(demands) if s>>d['coordinate']&1);options=[(w,C) for (w,k),C in cov.items() if need&k==need];value,C=min(options) if options else (2,None);assert value==min(2,inherited[s]);costs[s]=value;tot[{0:'cost0',1:'cost1',2:'cost_gt1'}[value]]+=1;cover=points(C) if C is not None else None;full=sorted(set(cover)|(set(T)-{v for i,v in enumerate(T) if s>>i&1})) if cover is not None else None
            emit(dict(kind='selection',tid=tid,mask=s,clipped_cost=value,residual_cover=cover,full_cover=full))
        for A in domain:
            ss=[s for s in domain if s&A==s];allowed=[s for s in ss if costs[s]<=1];r1=max(s.bit_count() for s in allowed);q1=max(s.bit_count()-costs[s] for s in allowed);rz=max(s.bit_count() for s in allowed if costs[s]==0);fullq=max(s.bit_count()-inherited[s] for s in ss);assert q1==max(rz,r1-1);tot['unrestricted_credit_gaps']+=int(fullq>q1);emit(dict(kind='availability',tid=tid,mask=A,r1=r1,Q1=q1,rZ=rz,r1_attainers=[s for s in allowed if s.bit_count()==r1],Q1_attainers=[s for s in allowed if s.bit_count()-costs[s]==q1],unrestricted_Q=fullq,unrestricted_Q_exceeds_Q1=fullq>q1));tot['availability_states']+=1
        if tid==10:
            isolate=next(c for c in profiles if c['vertices']==[4]);p=next(p for p in isolate['profiles'] if p['support']==[4]);assert p['cost']==1 and p['cover']==[4] and costs[256]==2
            partial_tau,_=exact(tuple(sorted(sum(1<<v for v in e) for e in E+[[4,22]])));full_tau,_=exact(tuple(sorted(sum(1<<v for v in e) for e in E+[d['pair'] for d in demands if d['coordinate']==8])));assert partial_tau==m['base_tau']+1 and full_tau==m['base_tau']+2
            emit(dict(kind='minimal_cover_only_failure',tid=10,isolated_point=4,component_edges=[],baseline=0,paid_profile=p,selection=256,center=32,required_pair=[4,22],single_demand_cost=1,full_center_cost=2,failed_one_isolate_suffices_prediction=1))
    assert tot['components']==120 and tot['profile_queries']==1043 and tot['zero_profiles']==220 and tot['cost0']==40 and tot['cost1']==114 and tot['cost_gt1']==526 and tot['availability_states']==680
    emit(dict(kind='summary',**tot,binary_recurrence_cached_states=binary.cache_info().currsize,geometry='Inherited,not rerun',universal_one_payment=False,universal_recovery=False,assignments_complete=False))
if __name__=='__main__':run('scripts/construct_rs0003_paid_support.py',main,{},'certificates')
