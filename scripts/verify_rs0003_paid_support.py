"""Separate edge-branch minima,weighted profile-domain search and complete budget-one audit."""
from pathlib import Path
from functools import lru_cache
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_paid_support_io import run
R=Path(__file__).resolve().parents[1];D='audits/phase28-rs0003-paid-support';INF=10**9
def emit(r):print(json.dumps(r,sort_keys=True,separators=(',',':')))
def main():
    def read(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
    data=read(D+'/certificates.jsonl');src=read('audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl');old=read('audits/phase28-rs0003-support-composition/certificates.jsonl');prior=read('audits/phase28-rs0003-extension-minima/certificates.jsonl');inp=json.loads((R/'audits/phase28-rs0003-support-composition/next-paid-support-inputs.json').read_bytes());tot=dict(components=0,profile_queries=0,zero_profiles=0,paid_profiles=0,fresh_minima=0,cost0=0,cost1=0,cost_gt1=0,availability_states=0,csp_states=0,old_relaxation_false_positives=0,unrestricted_credit_gaps=0)
    assert data[0]['domains']==inp['domains'] and data[0]['budget']==1
    def split(es):
        parent={v:v for e in es for v in e}
        def find(v):
            while parent[v]!=v:parent[v]=parent[parent[v]];v=parent[v]
            return v
        for e in es:
            for v in e:parent[find(v)]=find(e[0])
        groups={}
        for e in es:groups.setdefault(find(e[0]),[]).append(e)
        return [tuple(sorted(g)) for g in groups.values()]
    @lru_cache(None)
    def exact(es):
        assert exact.cache_info().currsize<500000
        if not es:return 0
        if not es[0]:return INF
        groups=split(es)
        if len(groups)>1:return sum(exact(g) for g in groups)
        e=min(es,key=lambda e:(len(e),e));return 1+min(exact(tuple(d for d in es if v not in d)) for v in e)
    def minimum(es,F=(),ban=()):
        f=set(F);b=set(ban);assert not f&b;edges={frozenset(set(e)-b) for e in es if not f&set(e)}
        if frozenset() in edges:return INF
        small={e for e in edges if not any(d<e for d in edges)};return len(f)+exact(tuple(sorted(tuple(sorted(e)) for e in small)))
    for dom in inp['domains']:
        tid=dom['tid'];B=dom['domain_mask'];m=next(r for r in src if r['kind']=='maximum_T' and r['tid']==tid);E=m['residual_edges'];T=m['T'];V=set(m['vertices']);model=next(r for r in data if r['kind']=='model' and r['tid']==tid)
        for k in ['T','vertices','residual_edges','attachment_maps']:assert model[k]==m[k]
        assert model['baseline']==m['base_tau'] and model['domain_mask']==B and V==set(range(101))-set(T) and all(len(set(e)&set(T))<=1 for e in src[0]['full_edges'])
        for a in m['attachment_maps']:
            assert len(a['incident'])==3
            for q in a['incident']:assert q['edge']==src[0]['full_edges'][q['edge_index']] and q['pair']==sorted(set(q['edge'])-{a['center']})
        demands=[dict(coordinate=i,center=a['center'],pair=q['pair']) for i,a in enumerate(m['attachment_maps']) if B>>i&1 for q in a['incident']];assert model['demands']==demands;U={v for d in demands for v in d['pair']};comps=[r for r in data if r['kind']=='component_profiles' and r['tid']==tid];vertices=[v for c in comps for v in c['vertices']];assert len(vertices)==len(set(vertices)) and set(vertices)==V and all(any(set(e)<=set(c['vertices']) for c in comps) for e in E) and sum(c['tau'] for c in comps)==m['base_tau'];where={};has={};cost_masks=[]
        for j,c in enumerate(comps):
            assert c['index']==j and c['edges']==[e for e in E if set(e)<=set(c['vertices'])] and c['boundary']==sorted(U&set(c['vertices']));tau=c['tau'];assert minimum(c['edges'])==tau
            flat=[v for e in c['packing'] for v in e];assert len(c['packing'])==tau and len(flat)==len(set(flat)) and all(any(set(e)==set(x) for x in c['edges']) for e in c['packing'])
            boundary=c['boundary'];assert 2**len(boundary)<=4096;queries=c['profile_queries'];assert len(queries)==2**len(boundary) and {tuple(q['support']) for q in queries}=={tuple(v for i,v in enumerate(boundary) if s>>i&1) for s in range(2**len(boundary))};wanted={}
            for q in queries:
                F=q['support'];value=minimum(c['edges'],F,set(boundary)-set(F));cost=value-tau if value<INF else None;assert q['minimum']==(value if value<INF else None) and q['cost']==cost
                if cost is not None and cost<=1:wanted[tuple(F)]=cost
                emit(dict(kind='profile_check',tid=tid,component=j,support=F,minimum=q['minimum'],cost=cost));tot['profile_queries']+=1
            profiles=c['profiles'];assert len(profiles)<=4096 and len(profiles)==len(wanted)==len({tuple(p['support']) for p in profiles}) and {tuple(p['support']):p['cost'] for p in profiles}==wanted
            for p in profiles:
                C=p['cover'];assert p['cost'] in [0,1] and len(C)==len(set(C))==tau+p['cost'] and set(C)<=set(c['vertices']) and all(set(e)&set(C) for e in c['edges']) and p['support']==sorted(set(C)&set(boundary));tot['zero_profiles' if p['cost']==0 else 'paid_profiles']+=1
            before=next(r for r in old if r['kind']=='component_profiles' and r['tid']==tid and r['index']==j);assert before['vertices']==c['vertices'] and {tuple(p['support']) for p in profiles if p['cost']==0}=={tuple(p['support']) for p in before['profiles']}
            for v in c['vertices']:where[v]=j;has[v]=sum(1<<i for i,p in enumerate(profiles) if v in p['support'])
            cost_masks.append(sum(1<<i for i,p in enumerate(profiles) if p['cost']==0));tot['components']+=1
        initial=tuple((1<<len(c['profiles']))-1 for c in comps)
        @lru_cache(None)
        def feasible(req,budget,domains):
            assert feasible.cache_info().currsize<500000
            if sum(int(not(domains[j]&cost_masks[j])) for j in range(len(domains)))>budget:return False
            choice=None
            for k in req:
                allowed={}
                for v in demands[k]['pair']:allowed[where[v]]=allowed.get(where[v],0)|has[v]
                if any(domains[j]&~p==0 for j,p in allowed.items()):continue
                options=[(j,domains[j]&p) for j,p in allowed.items() if domains[j]&p]
                if not options:return False
                if choice is None or (len(options),sum(p.bit_count() for j,p in options))<(len(choice),sum(p.bit_count() for j,p in choice)):choice=options
            if choice is None:return True
            for j,p in choice:
                assert p!=domains[j];new=list(domains);new[j]=p
                if feasible(req,budget,tuple(new)):return True
            return False
        coverage=next(r for r in data if r['kind']=='cost_coverage_antichain' and r['tid']==tid)['coverage'];assert len(coverage)<=8192
        for r in coverage:
            C=r['residual_cover'];assert r['cost'] in [0,1] and len(C)==len(set(C))==m['base_tau']+r['cost'] and set(C)<=V and all(set(e)&set(C) for e in E);assert r['mask']==sum(1<<k for k,d in enumerate(demands) if set(C)&set(d['pair']))
            for c in comps:
                part=set(C)&set(c['vertices']);P=sorted(part&set(c['boundary']));p=next(p for p in c['profiles'] if p['support']==P);assert len(part)==c['tau']+p['cost']
        domain={s for s in range(512) if not s&~B};cases={r['bits']:r for r in src if r['kind']=='case' and r['tid']==tid};inherited={r['mask']:r['cost'] for r in prior if r['kind']=='minimum' and r['tid']==tid};selections=[r for r in data if r['kind']=='selection' and r['tid']==tid];assert len(selections)==dom['states']==len(domain) and {r['mask'] for r in selections}==set(inherited)==domain;costs={}
        for r in selections:
            s=r['mask'];req=tuple(k for k,d in enumerate(demands) if s>>d['coordinate']&1);b0=feasible(req,0,initial);b1=feasible(req,1,initial);clipped=0 if b0 else (1 if b1 else 2);tau=minimum(E+[demands[k]['pair'] for k in req]);costs[s]=tau-m['base_tau'];assert costs[s]==inherited[s] and r['clipped_cost']==clipped==min(2,costs[s]);tot[{0:'cost0',1:'cost1',2:'cost_gt1'}[clipped]]+=1;need=sum(1<<k for k in req);available=[p['cost'] for p in coverage if need&p['mask']==need];assert clipped==(min(available) if available else 2)
            if clipped<=1:
                C=r['residual_cover'];assert len(C)==len(set(C))==tau and set(C)<=V and all(set(e)&set(C) for e in E+[demands[k]['pair'] for k in req]);full=sorted(set(C)|(set(T)-{v for i,v in enumerate(T) if s>>i&1}));assert r['full_cover']==full and all(set(e)&set(full) for e in src[0]['full_edges'])
            else:assert r['residual_cover'] is None and r['full_cover'] is None
            assert len(cases[s]['residual_cover'])==tau and all(set(e)&set(cases[s]['residual_cover']) for e in E+[demands[k]['pair'] for k in req]);emit(dict(kind='fresh_minimum',tid=tid,mask=s,tau=tau,cost=costs[s],budget0=b0,budget1=b1));tot['fresh_minima']+=1
        av=[r for r in data if r['kind']=='availability' and r['tid']==tid];assert len(av)==len(domain) and {r['mask'] for r in av}==domain
        for r in av:
            ss=[s for s in domain if s&r['mask']==s];ok=[s for s in ss if costs[s]<=1];rank=max(s.bit_count() for s in ok);q=max(s.bit_count()-costs[s] for s in ok);rz=max(s.bit_count() for s in ok if costs[s]==0);fullq=max(s.bit_count()-costs[s] for s in ss);assert r['r1']==rank and r['Q1']==q==max(rz,rank-1) and r['rZ']==rz and r['r1_attainers']==sorted(s for s in ok if s.bit_count()==rank) and r['Q1_attainers']==sorted(s for s in ok if s.bit_count()-costs[s]==q) and r['unrestricted_Q']==fullq and r['unrestricted_Q_exceeds_Q1']==(fullq>q);tot['unrestricted_credit_gaps']+=int(fullq>q);tot['availability_states']+=1
        family=next(r for r in old if r['kind']=='family_summary' and r['tid']==tid)
        for s in family['relaxation_false_positives']:assert costs[s]>0;tot['old_relaxation_false_positives']+=1
        if tid==10:
            control=next(r for r in data if r['kind']=='minimal_cover_only_failure');assert control['isolated_point']==4 and control['paid_profile']==dict(support=[4],cost=1,cover=[4]) and costs[256]==2 and control['single_demand_cost']==1 and control['full_center_cost']==2 and control['failed_one_isolate_suffices_prediction']==1;assert minimum(E+[[4,22]])==m['base_tau']+1 and [4,22] in [d['pair'] for d in demands if d['coordinate']==8]
        tot['csp_states']+=feasible.cache_info().currsize
    m=next(r for r in src if r['kind']=='maximum_T' and r['tid']==8)
    for s,c in [(2,0),(5,0),(3,1),(6,1)]:
        ps=[q['pair'] for i,a in enumerate(m['attachment_maps']) if s>>i&1 for q in a['incident']];assert minimum(m['residual_edges']+ps)-m['base_tau']==c
    assert tot['components']==120 and tot['profile_queries']==1043 and tot['zero_profiles']==220 and tot['fresh_minima']==680 and tot['cost0']==40 and tot['cost1']==114 and tot['cost_gt1']==526 and tot['availability_states']==680 and tot['old_relaxation_false_positives']==156
    emit(dict(kind='independent_summary',**tot,original_nonmatroid_minima=4,exact_recurrence_cached_states=exact.cache_info().currsize,geometry='Inherited,not rerun',universal_one_payment=False,universal_recovery=False))
if __name__=='__main__':run('scripts/verify_rs0003_paid_support.py',main,{'audits/phase28-rs0003-paid-support/certificates.jsonl':'82de03a6562ba82596ca4e70a3882af850428aa2d2852daa6bc5adc6fe68aacd'},'independent')
