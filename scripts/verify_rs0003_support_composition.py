"""Separate forced/banned support completeness,domain CSP and exact grouped-minimum audit."""
from pathlib import Path
from functools import lru_cache
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_support_composition_io import run
R=Path(__file__).resolve().parents[1];D='audits/phase28-rs0003-support-composition';INF=10**9
def emit(r):print(json.dumps(r,sort_keys=True,separators=(',',':')))
def main():
    def read(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
    data=read(D+'/certificates.jsonl');src=read('audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl');prior=read('audits/phase28-rs0003-extension-minima/certificates.jsonl');inp=json.loads((R/'audits/phase28-rs0003-type35-core/next-support-composition-inputs.json').read_bytes());tot=dict(components=0,profile_queries=0,profiles=0,fresh_minima=0,availability_states=0,zero_choices=0,augmentation_pairs=0,augmentation_failures=0,csp_states=0,relaxation_false_positives=0)
    assert data[0]['domains']==inp['domains']
    def components(es):
        parent={v:v for e in es for v in e}
        def find(v):
            while parent[v]!=v:parent[v]=parent[parent[v]];v=parent[v]
            return v
        for e in es:
            for v in e:parent[find(v)]=find(e[0])
        g={}
        for e in es:g.setdefault(find(e[0]),[]).append(e)
        return [tuple(sorted(a)) for a in g.values()]
    @lru_cache(None)
    def solve(es):
        assert solve.cache_info().currsize<500000
        if not es:return 0
        if not es[0]:return INF
        gs=components(es)
        if len(gs)>1:return sum(solve(g) for g in gs)
        e=min(es,key=lambda e:(len(e),e));return 1+min(solve(tuple(x for x in es if v not in x)) for v in e)
    def minimum(es,F=(),banned=()):
        f=set(F);ban=set(banned);assert not f&ban
        edges={frozenset(set(e)-ban) for e in es if not f&set(e)}
        if frozenset() in edges:return INF
        small={e for e in edges if not any(d<e for d in edges)};return len(f)+solve(tuple(sorted(tuple(sorted(e)) for e in small)))
    for dom in inp['domains']:
        tid=dom['tid'];B=dom['domain_mask'];m=next(r for r in src if r['kind']=='maximum_T' and r['tid']==tid);E=m['residual_edges'];V=set(m['vertices']);T=m['T'];saved=next(r for r in data if r['kind']=='model' and r['tid']==tid)
        for k in ['T','vertices','residual_edges','attachment_maps']:assert saved[k]==m[k]
        assert saved['domain_mask']==B and saved['baseline']==m['base_tau'];assert V==set(range(101))-set(T) and all(len(set(e)&set(T))<=1 for e in src[0]['full_edges'])
        for a in m['attachment_maps']:
            assert len(a['incident'])==3
            for q in a['incident']:assert q['edge']==src[0]['full_edges'][q['edge_index']] and a['center'] in q['edge'] and q['pair']==sorted(set(q['edge'])-{a['center']})
        demands=[dict(coordinate=i,center=a['center'],pair=q['pair']) for i,a in enumerate(m['attachment_maps']) if B>>i&1 for q in a['incident']];assert saved['demands']==demands;U={v for d in demands for v in d['pair']}
        comps=[r for r in data if r['kind']=='component_profiles' and r['tid']==tid];vs=[v for c in comps for v in c['vertices']];assert len(vs)==len(set(vs)) and set(vs)==V and all(any(set(e)<=set(c['vertices']) for c in comps) for e in E) and sum(c['tau'] for c in comps)==m['base_tau']
        has={};where={}
        for ci,c in enumerate(comps):
            assert c['index']==ci and c['edges']==[e for e in E if set(e)<=set(c['vertices'])] and c['boundary']==sorted(set(c['vertices'])&U)
            tau=c['tau'];pack=c['packing'];flat=[v for e in pack for v in e];assert len(pack)==tau and len(flat)==len(set(flat)) and all(any(set(e)==set(src_edge) for src_edge in c['edges']) for e in pack) and minimum(c['edges'])==tau
            profiles=c['profiles'];assert len({tuple(p['support']) for p in profiles})==len(profiles)
            for p in profiles:
                C=p['cover'];assert len(C)==len(set(C))==tau and set(C)<=set(c['vertices']) and all(set(e)&set(C) for e in c['edges']) and p['support']==sorted(set(C)&set(c['boundary']))
            boundary=c['boundary'];assert 2**len(boundary)<=4096;wanted={tuple(p['support']) for p in profiles}
            for s in range(2**len(boundary)):
                F=[v for i,v in enumerate(boundary) if s>>i&1];ban=set(boundary)-set(F);value=minimum(c['edges'],F,ban);assert (value==tau)==(tuple(F) in wanted)
                emit(dict(kind='profile_check',tid=tid,component=ci,support=F,minimum=None if value>=INF else value,baseline=tau,achievable=value==tau));tot['profile_queries']+=1
            for v in c['vertices']:where[v]=ci;has[v]=sum(1<<i for i,p in enumerate(profiles) if v in p['support'])
            tot['profiles']+=len(profiles)
        initial=tuple((1<<len(c['profiles']))-1 for c in comps)
        @lru_cache(None)
        def feasible(req,domains):
            assert feasible.cache_info().currsize<500000
            choice=None
            for k in req:
                options={}
                for v in demands[k]['pair']:options[where[v]]=options.get(where[v],0)|has[v]
                if any(domains[j]&~allowed==0 for j,allowed in options.items()):continue
                branches=[(j,domains[j]&allowed) for j,allowed in options.items() if domains[j]&allowed]
                if not branches:return False
                if choice is None or (len(branches),sum(x.bit_count() for _,x in branches))<(len(choice),sum(x.bit_count() for _,x in choice)):choice=branches
            if choice is None:return True
            for j,allowed in choice:
                assert allowed!=domains[j];new=list(domains);new[j]=allowed
                if feasible(req,tuple(new)):return True
            return False
        covers=next(r for r in data if r['kind']=='coverage_antichain' and r['tid']==tid)['coverage'];assert len(covers)<=8192
        for r in covers:
            C=r['residual_cover'];assert len(C)==len(set(C))==m['base_tau'] and set(C)<=V and all(set(e)&set(C) for e in E)
            coverage=sum(1<<k for k,d in enumerate(demands) if set(C)&set(d['pair']));assert coverage==r['mask']
            for c in comps:assert sorted(set(C)&set(c['boundary'])) in [p['support'] for p in c['profiles']]
        domain={s for s in range(512) if not s&~B};old={r['mask']:r['cost'] for r in prior if r['kind']=='minimum' and r['tid']==tid};selections=[r for r in data if r['kind']=='selection' and r['tid']==tid];assert len(domain)==dom['states']==len(selections) and {r['mask'] for r in selections}==set(old)==domain;zero=[];cost={}
        relaxed=sum(1<<k for k,d in enumerate(demands) if any(has[v] for v in d['pair']));false=[]
        for r in selections:
            s=r['mask'];req=tuple(k for k,d in enumerate(demands) if s>>d['coordinate']&1);z=feasible(req,initial);tau=minimum(E+[demands[k]['pair'] for k in req]);cost[s]=tau-m['base_tau'];assert r['zero']==z==(tau==m['base_tau']) and cost[s]==old[s]
            need=sum(1<<k for k in req);assert z==any(need&c['mask']==need for c in covers)
            if z:
                zero.append(s);C=r['residual_cover'];assert len(C)==len(set(C))==tau and set(C)<=V and all(set(e)&set(C) for e in E+[demands[k]['pair'] for k in req]);full=sorted(set(C)|(set(T)-{v for i,v in enumerate(T) if s>>i&1}));assert r['full_cover']==full and all(set(e)&set(full) for e in src[0]['full_edges'])
            else:assert r['residual_cover'] is None and r['full_cover'] is None
            if need&relaxed==need and not z:false.append(s)
            emit(dict(kind='fresh_minimum',tid=tid,mask=s,tau=tau,cost=cost[s],profile_csp_zero=z))
        av=[r for r in data if r['kind']=='availability' and r['tid']==tid];assert len(av)==len(domain) and {r['mask'] for r in av}==domain
        for r in av:
            choices=[s for s in zero if s&r['mask']==s];rank=max(s.bit_count() for s in choices);assert r['rank']==rank and r['attainers']==sorted(s for s in choices if s.bit_count()==rank)
        bad=[];pairs=0
        for a in zero:
            assert all(a&~(1<<i) in zero for i in range(9) if a>>i&1)
            for b in zero:
                if a.bit_count()>=b.bit_count():continue
                pairs+=1
                if not any((a|(1<<i)) in zero for i in range(9) if b>>i&1 and not a>>i&1):bad.append(dict(smaller=a,larger=b))
        fam=next(r for r in data if r['kind']=='family_summary' and r['tid']==tid);assert fam['zero_masks']==sorted(zero) and fam['augmentation_pairs']==pairs and fam['augmentation_failures']==bad and fam['relaxed_union_coverage']==relaxed and fam['relaxation_false_positives']==false
        if tid==35:assert 10 in false and cost[10]==1 and cost[2]==cost[8]==0
        for k,v in [('components',len(comps)),('fresh_minima',len(domain)),('availability_states',len(domain)),('zero_choices',len(zero)),('augmentation_pairs',pairs),('augmentation_failures',len(bad)),('csp_states',feasible.cache_info().currsize),('relaxation_false_positives',len(false))]:tot[k]+=v
    controls=[r for r in data if r['kind']=='original_nonmatroid_control'];assert len(controls)==4 and {r['mask'] for r in controls}=={2,5,3,6};m=next(r for r in src if r['kind']=='maximum_T' and r['tid']==8);assert m['T']==[5,7,10,14,17,20,22,25,29]
    for r in controls:
        ps=[q['pair'] for i,a in enumerate(m['attachment_maps']) if r['mask']>>i&1 for q in a['incident']];tau=minimum(m['residual_edges']+ps);assert tau==r['tau']==len(r['residual_cover']) and r['cost']==tau-m['base_tau']==(0 if r['mask'] in [2,5] else 1) and all(set(e)&set(r['residual_cover']) for e in m['residual_edges']+ps)
    assert tot['fresh_minima']==tot['availability_states']==680 and tot['zero_choices']==40 and tot['augmentation_pairs']==147 and not tot['augmentation_failures']
    emit(dict(kind='independent_summary',**tot,original_nonmatroid_minima=4,exact_recurrence_cached_states=solve.cache_info().currsize,general_matroid_claim=False,geometry='Inherited,not rerun',universal_recovery=False))
if __name__=='__main__':run('scripts/verify_rs0003_support_composition.py',main,{'audits/phase28-rs0003-support-composition/certificates.jsonl':'40fc3b8381b1d38583b23be7516d8ed922efeccef721ecc83b150b15cf24b67d'},'independent')
