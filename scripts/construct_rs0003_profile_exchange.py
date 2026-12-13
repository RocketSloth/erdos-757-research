"""Eight-term conditional expectations and literal deterministic cover witnesses."""
from pathlib import Path
import json,sys
from hashlib import sha256
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_profile_exchange_io import run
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
    starts=rows('audits/phase28-rs0003-conditional-expectation/certificates.jsonl')
    total=accepted=singles=pairs=traps=solved=0;hist={};scan_count=0;capped=False;remaining=[];processed_ids=[]
    for m in models:
        C=m['components'];A=m['A'];k=len(C)
        assert k<=64 and sum(len(c['profiles']) for c in C)<=1000
        hits=[[[int(bool(set(p['cover'])&set(q))) for t in A for q in m['pairs'][t]] for p in c['profiles']] for c in C]
        records=[r for r in starts if r.get('kind')=='run' and r['model']==m['name']]
        emit(dict(kind='model',name=m['name'],components=k,profile_counts=[len(c['profiles']) for c in C],single_domain=sum(len(c['profiles'])-1 for c in C),pair_domain=sum((len(C[j]['profiles'])-1)*(len(C[l]['profiles'])-1) for j in range(k) for l in range(j+1,k)),optimum=m['optimum']))
        for r in records:
            ident=[m['name'],r['tilt'],r['order']];current=list(r['choices']);initial=r['score'];trace=[];moves=0;scanlist=[]
            def state():
                cover=set().union(*(set(c['profiles'][current[j]]['cover']) for j,c in enumerate(C)))
                selected=[t for t in A if all(cover&set(q) for q in m['pairs'][t])]
                costs=[c['profiles'][current[j]]['cost'] for j,c in enumerate(C)]
                score=len(selected)-sum(costs);full=cover|(set(m['T'])-set(selected))
                assert all(full&set(e) for e in m['edges']) and len(cover)==m['baseline']+sum(costs) and len(full)==m['baseline']+len(m['T'])-score
                return dict(choices=list(current),score=score,total_cost=sum(costs),selected=sorted(selected),residual_cover=sorted(cover),full_cover=sorted(full))
            assert state()['score']==initial
            while True:
                old=state();score=old['score'];counts=[sum(hits[j][current[j]][i] for j in range(k)) for i in range(3*len(A))]
                def candidate(change):
                    nonlocal total
                    total+=1;assert total<=5000000
                    new=list(counts);dcost=0
                    for j,p in change:
                        dcost+=C[j]['profiles'][p]['cost']-C[j]['profiles'][current[j]]['cost']
                        for i in range(len(new)):new[i]+=hits[j][p][i]-hits[j][current[j]][i]
                    assert min(new,default=0)>=0
                    delta=sum(int(all(new[3*a+i]>0 for i in range(3)))-int(all(counts[3*a+i]>0 for i in range(3))) for a in range(len(A)))-dcost
                    return score+delta
                def scan(block):
                    nonlocal scan_count,singles,pairs,capped
                    stream=sha256();histo={};n=0;best=None;bestkey=None;nextitem=None
                    if block==1:
                        domain=([j,p] for j in range(k) for p in range(len(C[j]['profiles'])) if p!=current[j])
                    else:
                        domain=([j,l,p,q] for j in range(k) for l in range(j+1,k) for p in range(len(C[j]['profiles'])) if p!=current[j] for q in range(len(C[l]['profiles'])) if q!=current[l])
                    for key in domain:
                        if total>=5000000:nextitem=key;capped=True;break
                        change=[(key[0],key[1])] if block==1 else [(key[0],key[2]),(key[1],key[3])]
                        value=candidate(change);stream.update((json.dumps(key+[value],separators=(',',':'))+'\n').encode());n+=1
                        histo[str(value)]=histo.get(str(value),0)+1
                        if best is None or value>best:best=value;bestkey=key
                    out=dict(block=block,count=n,sha256_lf=stream.hexdigest(),scores=histo,best_score=best,best_key=bestkey,complete=nextitem is None,next_candidate=nextitem)
                    scan_count+=1
                    if block==1:singles+=n
                    else:pairs+=n
                    return out
                one=scan(1);scanlist.append(dict(before=old,scan=one))
                if not one['complete']:break
                if one['best_score'] is not None and one['best_score']>score:
                    j,p=one['best_key'];current[j]=p;block=1
                elif score==m['optimum']:break
                else:
                    two=scan(2);scanlist.append(dict(before=old,scan=two))
                    if not two['complete']:break
                    if two['best_score'] is None or two['best_score']<=score:break
                    j,l,p,q=two['best_key'];current[j]=p;current[l]=q;block=2
                fresh=state();assert fresh['score']>score and fresh['score']<=m['optimum']
                moves+=1;accepted+=1;assert moves<=min(128,len(A)+k);trace.append(dict(block=block,before=score,after=fresh))
            final=state();gap=m['optimum']-final['score'];assert gap>=0
            hist[str(gap)]=hist.get(str(gap),0)+1;solved+=int(gap==0);traps+=int(gap>0 and not capped)
            emit(dict(kind='exchange_run',identity=ident,initial_choices=r['choices'],initial_score=initial,initial_gap=r['gap'],scans=scanlist,moves=trace,final=final,final_gap=gap,status='resource_capped' if capped else 'finite_optimum' if not gap else 'radius_two_trap'))
            processed_ids.append(ident)
            if capped:
                remaining=[[x['model'],x['tilt'],x['order']] for x in starts if x.get('kind')=='run' and [x['model'],x['tilt'],x['order']] not in processed_ids]
                break
        if capped:break
    emit(dict(kind='summary',starting_runs=60,processed_runs=sum(hist.values()),accepted_strict_moves=accepted,scans=scan_count,single_candidates=singles,two_candidates=pairs,candidate_evaluations=total,finite_optimum_runs=solved,radius_two_traps=traps,final_gap_histogram=hist,resource_capped=capped,remaining_inputs=remaining,geometry='Inherited PR99;not rerun',finite_optima='Inherited pinned prior audits',universal_exchange_guarantee=False,assignments_complete=False))
if __name__=='__main__':run('scripts/construct_rs0003_profile_exchange.py',main,{},'certificates')
