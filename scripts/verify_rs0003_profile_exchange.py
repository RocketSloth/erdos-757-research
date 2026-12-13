"""Independent three-bit OR-distribution audit of every conditional choice."""
from pathlib import Path
from collections import defaultdict
import json,sys
from hashlib import sha256
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_profile_exchange_io import run
R=Path(__file__).resolve().parents[1]
def read(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
def emit(x):print(json.dumps(x,sort_keys=True,separators=(',',':')))
def main():
    ps=read('audits/phase28-rs0003-paid-support/certificates.jsonl');geometry=read('audits/phase28-rs0003-arithmetic-gluing/certificates.jsonl')[0]
    submitted=read('audits/phase28-rs0003-profile-exchange/certificates.jsonl')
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
    total=scans=accepted=single=pair=solved=traps=processed=0;hist={};profiles=0;seen=[];capped=False
    starts=read('audits/phase28-rs0003-conditional-expectation/certificates.jsonl')
    for name,m in data.items():
        C=m['cs'];k=len(C);A=m['A']
        masks=[[sum(1<<v for v in p['cover']) for p in c['profiles']] for c in C]
        costs=[[p['cost'] for p in c['profiles']] for c in C]
        allpairs={t:[sum(1<<v for v in q) for q in m['pairs'][t]] for t in A}
        for c in C:
            for p in c['profiles']:
                assert p['cost'] in [0,1] and len(p['cover'])==len(set(p['cover']))==c['tau']+p['cost']
                assert set(p['cover'])<=set(c['vertices']) and all(set(p['cover'])&set(e) for e in c['edges']);profiles+=1
        assert sum(c['tau'] for c in C)==m['baseline']
        modelrow=next(x for x in submitted if x.get('kind')=='model' and x['name']==name)
        lengths=[len(x) for x in masks];n1=sum(n-1 for n in lengths);n2=sum((lengths[j]-1)*(lengths[l]-1) for j in range(k) for l in range(j+1,k))
        assert modelrow['components']==k and modelrow['profile_counts']==lengths and modelrow['single_domain']==n1 and modelrow['pair_domain']==n2 and modelrow['optimum']==m['optimum']
        startrows=[r for r in starts if r.get('kind')=='run' and r['model']==name]
        for source in startrows:
            ident=[name,source['tilt'],source['order']]
            matches=[x for x in submitted if x.get('kind')=='exchange_run' and x['identity']==ident]
            if not matches:assert capped;break
            assert len(matches)==1;r=matches[0];choices=list(source['choices']);seen.append(tuple(ident));processed+=1
            assert r['initial_choices']==choices and r['initial_score']==source['score'] and r['initial_gap']==source['gap']
            def value(replacements=()):
                cover=0;cost=0;alt=dict(replacements)
                for j in range(k):
                    p=alt.get(j,choices[j]);cover|=masks[j][p];cost+=costs[j][p]
                selected=[t for t in A if all(cover&q for q in allpairs[t])]
                return len(selected)-cost,cover,cost,selected
            def state():
                score,costmask,cost,selected=value();D=[v for v in range(costmask.bit_length()) if costmask>>v&1]
                full=set(D)|(m['T']-set(selected));assert all(full&e for e in m['edges'])
                assert len(D)==m['baseline']+cost and len(full)==m['baseline']+len(m['T'])-score
                return dict(choices=list(choices),score=score,total_cost=cost,selected=sorted(selected),residual_cover=D,full_cover=sorted(full))
            expectedblock=1;moveindex=0;terminal=None
            for ix,entry in enumerate(r['scans']):
                before=state();assert entry['before']==before
                scan=entry['scan'];b=scan['block'];assert b==expectedblock
                stream=sha256();histo={};n=0;best=None;bestkey=None;nextitem=None
                if b==1:domain=([j,p] for j in range(k) for p in range(lengths[j]) if p!=choices[j])
                else:domain=([j,l,p,q] for j in range(k) for l in range(j+1,k) for p in range(lengths[j]) if p!=choices[j] for q in range(lengths[l]) if q!=choices[l])
                for key in domain:
                    if total==5000000:nextitem=key;capped=True;break
                    replacements=[(key[0],key[1])] if b==1 else [(key[0],key[2]),(key[1],key[3])]
                    score,_,_,_=value(replacements);total+=1;n+=1
                    stream.update((json.dumps(key+[score],separators=(',',':'))+'\n').encode());histo[str(score)]=histo.get(str(score),0)+1
                    if best is None or score>best:best=score;bestkey=key
                checked=dict(block=b,count=n,sha256_lf=stream.hexdigest(),scores=histo,best_score=best,best_key=bestkey,complete=nextitem is None,next_candidate=nextitem)
                assert checked==scan
                if not capped:assert n==(n1 if b==1 else n2)
                scans+=1
                if b==1:single+=n
                else:pair+=n
                if nextitem is not None:terminal='resource_capped';assert ix==len(r['scans'])-1;break
                if best is not None and best>before['score']:
                    if b==1:j,p=bestkey;choices[j]=p
                    else:j,l,p,q=bestkey;choices[j]=p;choices[l]=q
                    after=state();assert after['score']==best and after['score']>before['score'] and after['score']<=m['optimum']
                    assert r['moves'][moveindex]==dict(block=b,before=before['score'],after=after)
                    moveindex+=1;accepted+=1;assert moveindex<=min(128,len(A)+k);expectedblock=1
                elif before['score']==m['optimum']:
                    terminal='finite_optimum';assert b==1 and ix==len(r['scans'])-1
                elif b==1:expectedblock=2
                else:terminal='radius_two_trap';assert ix==len(r['scans'])-1
            final=state();gap=m['optimum']-final['score'];assert gap>=0 and r['final']==final and r['final_gap']==gap and terminal==r['status'] and moveindex==len(r['moves'])
            hist[str(gap)]=hist.get(str(gap),0)+1;solved+=int(gap==0);traps+=int(terminal=='radius_two_trap')
            emit(dict(kind='checked_exchange_run',identity=ident,starting_score=source['score'],final_score=final['score'],final_gap=gap,status=terminal,strict_moves=moveindex,full_cover_size=len(final['full_cover'])))
            if capped:break
        if capped:break
    summary=next(x for x in submitted if x.get('kind')=='summary')
    assert processed==summary['processed_runs'] and accepted==summary['accepted_strict_moves'] and total==summary['candidate_evaluations'] and scans==summary['scans'] and single==summary['single_candidates'] and pair==summary['two_candidates'] and solved==summary['finite_optimum_runs'] and traps==summary['radius_two_traps'] and hist==summary['final_gap_histogram'] and capped==summary['resource_capped']
    ids=[[r['model'],r['tilt'],r['order']] for r in starts if r.get('kind')=='run']
    assert len(ids)==60 and len(seen)==len(set(seen))
    assert summary['remaining_inputs']==[x for x in ids if tuple(x) not in seen] and (processed==60 or capped)
    emit(dict(kind='summary',processed_runs=processed,accepted_strict_moves=accepted,scans=scans,candidate_evaluations=total,single_candidates=single,two_candidates=pair,profiles_validated=profiles,finite_optimum_runs=solved,radius_two_traps=traps,final_gap_histogram=hist,resource_capped=capped,method='Independent literal union-cover bitsets/all-three pair checks;no producer delta imports',geometry='Inherited PR99;not rerun',finite_optima='Inherited pinned prior audits',universal_exchange_guarantee=False,assignments_complete=False))
if __name__=='__main__':run('scripts/verify_rs0003_profile_exchange.py',main,{'scripts/construct_rs0003_profile_exchange.py':'34740584683469871040fed60fcd07467ed4353f288935102b9d2a5ee24bf587','audits/phase28-rs0003-profile-exchange/certificates.jsonl':'8af01d42508cbe9d392a2cbb21a1b000926d8d24ba97a20f0ac69f73ce978314'},'independent')
