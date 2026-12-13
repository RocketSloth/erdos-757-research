"""Independent three-bit OR-distribution audit of every conditional choice."""
from pathlib import Path
from fractions import Fraction as Q
from collections import defaultdict
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_conditional_expectation_io import run
R=Path(__file__).resolve().parents[1]
def read(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
def emit(x):print(json.dumps(x,sort_keys=True,separators=(',',':')))
def main():
    ps=read('audits/phase28-rs0003-paid-support/certificates.jsonl');geometry=read('audits/phase28-rs0003-arithmetic-gluing/certificates.jsonl')[0]
    submitted=read('audits/phase28-rs0003-conditional-expectation/certificates.jsonl')
    data={}
    for tid,B in [(0,319),(10,383),(14,14),(35,447),(39,391)]:
        r=next(x for x in ps if x.get('kind')=='model' and x['tid']==tid);cs=sorted([x for x in ps if x.get('kind')=='component_profiles' and x['tid']==tid],key=lambda c:c['index'])
        named=[r['T'][i] for i in range(len(r['T'])) if B&(1<<i)]
        demands={a['center']:[set(z['pair']) for z in a['incident']] for a in r['attachment_maps'] if a['center'] in named}
        full_edges=[set(e) for e in r['residual_edges']]+[set(z['pair'])|{a['center']} for a in r['attachment_maps'] for z in a['incident']]
        optimum=next(x['unrestricted_Q'] for x in ps if x.get('kind')=='availability' and x['tid']==tid and x['mask']==B)
        data['type'+str(tid)]=dict(cs=cs,T=set(r['T']),A=named,pairs=demands,edges=full_edges,optimum=optimum,baseline=r['baseline'],vertices=set(r['vertices'])|set(r['T']))
    src=data['type10'];components=[];allT=set();demands={}
    for shift in [0,101]:
        for c in src['cs']:
            components.append(dict(index=len(components),vertices=[x+shift for x in c['vertices']],edges=[[x+shift for x in e] for e in c['edges']],boundary=[x+shift for x in c['boundary']],tau=c['tau'],packing=[[x+shift for x in e] for e in c['packing']],profiles=[dict(cost=p['cost'],support=[x+shift for x in p['support']],cover=[x+shift for x in p['cover']]) for p in c['profiles']]))
        allT.update(t+shift for t in src['A'])
        for t in src['A']:demands[t+shift]=[{x+shift for x in e} for e in src['pairs'][t]]
    edges=[set(e) for cp in geometry['copies'] for e in cp['edges']]
    data['two-copy']=dict(cs=components,T=allT,A=sorted(allT),pairs=demands,edges=edges,optimum=6,baseline=52,vertices={x for cp in geometry['copies'] for x in cp['vertices']})
    evaluations=steps=runs=profilechecks=0;gaps=defaultdict(int);initialgaps=0;candidatechecks=0;worst_states=0
    for name,m in data.items():
        cs=m['cs'];n=len(cs);V=set();residual=set()
        assert len(m['T'])==len(set(m['T'])) and len(m['A'])==len(set(m['A'])) and set(m['A'])<=m['T']
        assert all(len(q)==2 for qs in m['pairs'].values() for q in qs) and all(len(qs)==3 for qs in m['pairs'].values())
        for j,c in enumerate(cs):
            vs=set(c['vertices']);assert c['index']==j and not V&vs and not vs&m['T'];V|=vs
            assert all(len(e)==3 and set(e)<=vs for e in c['edges'])
            residual.update(tuple(sorted(e)) for e in c['edges'])
            pack=[set(e) for e in c['packing']];assert len(pack)==c['tau'] and all(tuple(sorted(e)) in residual for e in pack) and sum(map(len,pack))==len(set().union(set(),*pack))
            for p in c['profiles']:
                cover=set(p['cover']);assert len(cover)==len(p['cover'])==c['tau']+p['cost'] and p['cost'] in [0,1] and cover<=vs
                assert cover&set(c['boundary'])==set(p['support']) and all(cover&set(e) for e in c['edges']);profilechecks+=1
            assert any(p['cost']==0 for p in c['profiles'])
        assert V|m['T']==m['vertices'] and sum(c['tau'] for c in cs)==m['baseline']
        actual={tuple(sorted(e)) for e in m['edges']};assert len(actual)==len(m['edges'])
        assert all(len(e)==3 and len(e&m['T'])<=1 for e in m['edges'])
        assert {tuple(sorted(e)) for e in m['edges'] if not e&m['T']}==residual
        for t,qs in m['pairs'].items():assert {tuple(sorted(e-{t})) for e in m['edges'] if t in e}=={tuple(sorted(q)) for q in qs}
        modelrow=next(r for r in submitted if r.get('kind')=='model' and r['name']==name)
        assert modelrow['components']==n and modelrow['profiles']==sum(len(c['profiles']) for c in cs) and modelrow['baseline']==m['baseline'] and modelrow['optimum']==m['optimum']
        assert set(modelrow['vertices'])==m['vertices'] and {tuple(sorted(e)) for e in modelrow['edges']}==actual and set(modelrow['named'])==set(m['A']) and set(modelrow['off_domain'])==m['T']-set(m['A'])
        hit={}
        for j,c in enumerate(cs):
            for t in m['A']:
                hit[j,t]=[sum(1<<i for i,pair in enumerate(m['pairs'][t]) if set(p['cover'])&pair) for p in c['profiles']]
        incidence=[sum(any(set(c['vertices'])&pair for pair in m['pairs'][t]) for t in m['A']) for c in cs]
        for tilt in ['0','1/64','1/16','1/4','1']:
            lam=Q(tilt);prob=[];local={};mean=[]
            for j,c in enumerate(cs):
                w=[lam**p['cost'] for p in c['profiles']];total=sum(w);assert total>0
                prob.append([x/total for x in w]);mean.append(sum(prob[j][a]*p['cost'] for a,p in enumerate(c['profiles'])))
                for t in m['A']:
                    d=defaultdict(Q)
                    for a,z in enumerate(hit[j,t]):d[z]+=prob[j][a]
                    local[j,t]={z:q for z,q in d.items() if q}
            for ordername in ['component_index','decreasing_incident_center_count_then_index']:
                r=next(x for x in submitted if x.get('kind')=='run' and x['model']==name and x['tilt']==str(lam) and x['order']==ordername)
                order=list(range(n)) if ordername=='component_index' else sorted(range(n),key=lambda j:(-incidence[j],j))
                assert r['component_order']==order and len(r['trace'])==n
                fixed={}
                def objective():
                    nonlocal evaluations,worst_states
                    evaluations+=1;assert evaluations<=100000
                    value=Q(0)
                    for t in m['A']:
                        guaranteed=0
                        for j,a in fixed.items():guaranteed|=hit[j,t][a]
                        dist={guaranteed:Q(1)}
                        for j in range(n):
                            if j in fixed or local[j,t]=={0:Q(1)}:continue
                            nxt=defaultdict(Q)
                            for a,p in dist.items():
                                for b,q in local[j,t].items():nxt[a|b]+=p*q
                            dist=dict(nxt);worst_states=max(worst_states,len(dist));assert len(dist)<=8 and sum(dist.values())==1
                        value+=dist.get(7,0)
                    return value-sum(cs[j]['profiles'][fixed[j]]['cost'] if j in fixed else mean[j] for j in range(n))
                current=objective();assert str(current)==r['initial'];initialgaps+=int(current<m['optimum'])
                for j,tr in zip(order,r['trace']):
                    assert tr['component']==j and Q(tr['before'])==current
                    choices=[a for a,p in enumerate(prob[j]) if p];vals={}
                    assert [a for a,_ in tr['candidates']]==choices
                    for a,saved in tr['candidates']:
                        fixed[j]=a;v=objective();assert Q(saved)==v;vals[a]=v;candidatechecks+=1
                    del fixed[j]
                    assert sum(prob[j][a]*v for a,v in vals.items())==current
                    best=max(vals.values());chosen=min(a for a,v in vals.items() if v==best)
                    assert tr['chosen']==chosen and Q(tr['after'])==best and best>=current
                    fixed[j]=chosen;current=best;steps+=1
                D=set().union(*(set(c['profiles'][fixed[j]]['cover']) for j,c in enumerate(cs)))
                S={t for t in m['A'] if all(D&pair for pair in m['pairs'][t])}
                costs=[c['profiles'][fixed[j]]['cost'] for j,c in enumerate(cs)];F=len(S)-sum(costs);cover=D|(m['T']-S)
                assert r['choices']==[fixed[j] for j in range(n)] and r['costs']==costs and r['total_cost']==sum(costs)
                assert r['residual_cover']==sorted(D) and r['full_cover']==sorted(cover) and r['selected']==sorted(S)
                assert all(cover&e for e in m['edges']) and all(D&set(e) for c in cs for e in c['edges'])
                assert len(D)==m['baseline']+sum(costs) and len(cover)==m['baseline']+len(m['T'])-F
                assert current==r['score']==F<=m['optimum'] and r['optimum']==m['optimum'] and r['gap']==m['optimum']-F
                gap=m['optimum']-F;gaps[str(gap)]+=1;runs+=1
                emit(dict(kind='checked_run',model=name,tilt=str(lam),order=ordername,initial=str(Q(r['initial'])),score=F,gap=gap,full_cover_size=len(cover),steps=n))
    summary=next(x for x in submitted if x.get('kind')=='summary')
    assert runs==summary['runs']==60 and steps==summary['steps'] and evaluations==summary['objective_evaluations'] and initialgaps==summary['initial_expectation_below_optimum'] and dict(gaps)==summary['gap_histogram']
    emit(dict(kind='summary',runs=runs,steps=steps,candidates_checked=candidatechecks,objective_evaluations=evaluations,profiles_validated=profilechecks,max_OR_states=worst_states,gap_histogram=dict(gaps),initial_expectation_below_optimum=initialgaps,final_optimum_shortfalls=sum(v for k,v in gaps.items() if int(k)>0),probability_method='independent three-bit OR convolution',minimum_cover_values='Inherited pinned PS/BC/AG audits;literal cover and packing checks fresh',geometry='Inherited PR99;not rerun',new_universal_bound=False,assignments_complete=False))
if __name__=='__main__':run('scripts/verify_rs0003_conditional_expectation.py',main,{'scripts/construct_rs0003_conditional_expectation.py':'746750bce698f1016114d480d0c4cca090adbd9b30f591ae5e43089862377437','audits/phase28-rs0003-conditional-expectation/certificates.jsonl':'2ac2a9daa3ef0f86f4e54a121bf227adac6ca6f6103c01a7128a393093921074'},'independent')
