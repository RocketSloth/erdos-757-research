"""Eight-term conditional expectations and literal deterministic cover witnesses."""
from pathlib import Path
from fractions import Fraction as F
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_conditional_expectation_io import run
R=Path(__file__).resolve().parents[1]
def emit(x):print(json.dumps(x,sort_keys=True,separators=(',',':')))
def rows(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
def main():
    ps=rows('audits/phase28-rs0003-paid-support/certificates.jsonl')
    ag=rows('audits/phase28-rs0003-arithmetic-gluing/certificates.jsonl')
    domains=[(0,319),(10,383),(14,14),(35,447),(39,391)];models=[]
    for tid,B in domains:
        m=next(x for x in ps if x.get('kind')=='model' and x['tid']==tid)
        C=[x for x in ps if x.get('kind')=='component_profiles' and x['tid']==tid]
        A=[x['center'] for i,x in enumerate(m['attachment_maps']) if B>>i&1]
        E=m['residual_edges']+[q['pair']+[a['center']] for a in m['attachment_maps'] for q in a['incident']]
        opt=next(x['unrestricted_Q'] for x in ps if x.get('kind')=='availability' and x['tid']==tid and x['mask']==B)
        models.append(dict(name='type'+str(tid),components=C,T=m['T'],A=A,pairs={a['center']:[q['pair'] for q in a['incident']] for a in m['attachment_maps'] if a['center'] in A},edges=E,baseline=m['baseline'],optimum=opt,vertices=sorted(m['vertices']+m['T'])))
    g=ag[0];binding=next(x for x in ag if isinstance(x,dict) and x.get('kind')=='budget_binding')
    base=models[1];C=[];T=[];pairs={};E=[]
    for copy in range(2):
        shift=101*copy
        for c in base['components']:
            C.append(dict(index=len(C),vertices=[v+shift for v in c['vertices']],edges=[[v+shift for v in e] for e in c['edges']],boundary=[v+shift for v in c['boundary']],tau=c['tau'],packing=[[v+shift for v in e] for e in c['packing']],profiles=[dict(cost=p['cost'],cover=[v+shift for v in p['cover']],support=[v+shift for v in p['support']]) for p in c['profiles']]))
        T += [v+shift for v in base['A']]
        pairs.update({t+shift:[[v+shift for v in e] for e in base['pairs'][t]] for t in base['A']})
    E=[e for cp in g['copies'] for e in cp['edges']]
    assert set(T)==set(v for cp in g['copies'] for v in cp['named_centers'])
    assert {tuple(sorted(e)) for e in E}=={tuple(sorted(e)) for c in C for e in c['edges']}|{tuple(sorted(q+[t])) for t,qs in pairs.items() for q in qs}
    models.append(dict(name='two-copy',components=C,T=T,A=T,pairs=pairs,edges=E,baseline=52,optimum=6,vertices=sorted(v for cp in g['copies'] for v in cp['vertices'])))
    evaluations=steps=runs=shortfalls=0;hist={};initial_shortfalls=0
    for m in models:
        C=m['components'];A=m['A'];k=len(C);assert sum(c['tau'] for c in C)==m['baseline'] and k<=64 and sum(len(c['profiles']) for c in C)<=1000
        emit(dict(kind='model',name=m['name'],components=k,profiles=sum(len(c['profiles']) for c in C),baseline=m['baseline'],optimum=m['optimum'],named=A,off_domain=sorted(set(m['T'])-set(A)),vertices=m['vertices'],edges=m['edges']))
        masks=[[[sum(1<<i for i,q in enumerate(m['pairs'][t]) if set(p['cover'])&set(q)) for p in c['profiles']] for t in A] for c in C]
        incidence=[sum(any(set(c['vertices'])&set(q) for q in m['pairs'][t]) for t in A) for c in C]
        for lam in map(F,['0','1/64','1/16','1/4','1']):
            weights=[[lam**p['cost'] for p in c['profiles']] for c in C]
            mu=[[w/sum(ws) for w in ws] for ws in weights];assert all(sum(v)==1 for v in mu)
            avoid=[[[sum(mu[j][p] for p,z in enumerate(masks[j][a]) if not z&u) for u in range(8)] for a in range(len(A))] for j in range(k)]
            ecost=[sum(mu[j][p]*v['cost'] for p,v in enumerate(c['profiles'])) for j,c in enumerate(C)]
            for ordername in ['component_index','decreasing_incident_center_count_then_index']:
                order=list(range(k)) if ordername=='component_index' else sorted(range(k),key=lambda j:(-incidence[j],j))
                fixed={}
                def objective():
                    nonlocal evaluations
                    evaluations+=1;assert evaluations<=100000
                    total=F(0)
                    for a in range(len(A)):
                        prob=F(0)
                        for u in range(8):
                            val=F(1)
                            for j in range(k):
                                val*=int(not masks[j][a][fixed[j]]&u) if j in fixed else avoid[j][a][u]
                            prob+=(-1 if u.bit_count()%2 else 1)*val
                        assert 0<=prob<=1;total+=prob
                    return total-sum(C[j]['profiles'][fixed[j]]['cost'] if j in fixed else ecost[j] for j in range(k))
                initial=before=objective();trace=[]
                for j in order:
                    cand=[]
                    for p,prob in enumerate(mu[j]):
                        if prob:
                            fixed[j]=p;cand.append((p,objective()))
                    del fixed[j]
                    assert sum(mu[j][p]*value for p,value in cand)==before
                    best=max(v for p,v in cand);chosen=min(p for p,v in cand if v==best);assert best>=before
                    fixed[j]=chosen;trace.append(dict(component=j,before=str(before),candidates=[[p,str(v)] for p,v in cand],chosen=chosen,after=str(best)));before=best;steps+=1;assert steps<=4000
                D=set().union(*(set(c['profiles'][fixed[j]]['cover']) for j,c in enumerate(C)))
                S=[t for t in A if all(D&set(q) for q in m['pairs'][t])]
                costs=[c['profiles'][fixed[j]]['cost'] for j,c in enumerate(C)];score=len(S)-sum(costs);full=D|(set(m['T'])-set(S))
                assert before==score and score>=initial and len(D)==m['baseline']+sum(costs)
                assert len(full)==m['baseline']+len(m['T'])-score and all(full&set(e) for e in m['edges']) and score<=m['optimum']
                gap=m['optimum']-score;shortfalls+=int(gap>0);initial_shortfalls+=int(initial<m['optimum']);hist[str(gap)]=hist.get(str(gap),0)+1;runs+=1
                emit(dict(kind='run',model=m['name'],tilt=str(lam),order=ordername,component_order=order,initial=str(initial),trace=trace,choices=[fixed[j] for j in range(k)],residual_cover=sorted(D),full_cover=sorted(full),selected=sorted(S),costs=costs,total_cost=sum(costs),score=score,optimum=m['optimum'],gap=gap))
    assert runs==60
    emit(dict(kind='summary',runs=runs,models=6,steps=steps,objective_evaluations=evaluations,initial_expectation_below_optimum=initial_shortfalls,final_optimum_shortfalls=shortfalls,gap_histogram=hist,probability_method='eight-term inclusion-exclusion',geometry='Inherited PR99;not rerun',new_universal_bound=False,assignments_complete=False))
if __name__=='__main__':run('scripts/construct_rs0003_conditional_expectation.py',main,{},'certificates')
