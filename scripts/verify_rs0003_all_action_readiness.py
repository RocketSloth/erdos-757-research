"""Independent point-set reconstruction, predecessor DP and full readiness audit."""
from pathlib import Path
import json,sys,itertools
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_all_action_readiness_io import run
R=Path(__file__).resolve().parents[1]
def read(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
def emit(x):print(json.dumps(x,sort_keys=True,separators=(',',':')))
def main():
 source=read('audits/phase28-rs0003-large-factor-lift/certificates.jsonl');objects=[x for x in source if isinstance(x,dict)];oldstates=[x for x in source if isinstance(x,list)];ps=read('audits/phase28-rs0003-paid-support/certificates.jsonl');actual=read('audits/phase28-rs0003-all-action-readiness/certificates.jsonl')
 mappings=[x for x in objects if x.get('kind')=='raw_case'];assert len(mappings)==42 and [x['case_index'] for x in mappings]==list(range(42))
 assert [x for x in actual if x['kind']=='source_mapping']==[dict(kind='source_mapping',raw_mapping=x) for x in mappings]
 headers=[x for x in objects if x.get('kind')=='cube'];assert [x['cube'] for x in headers]==list(range(42))
 counts=dict(cubes=0,actions=0,states=0,truths=0,upward_tests=0,violations=0,reachable_context_violations=0,positive_cubes=0,positive_actions=0,full_reachable_cubes=0,unresolved=0);outcomes=[]
 for cube in headers:
  cid=cube['cube'];tid=cube['tid'];m=next(x for x in ps if x.get('kind')=='model' and x['tid']==tid);C=sorted([x for x in ps if x.get('kind')=='component_profiles' and x['tid']==tid],key=lambda x:x['index']);p0=cube['source_choices'];pt=cube['target_choices'];B=[j for j in range(len(C)) if p0[j]!=pt[j]];assert B==cube['changed_components'];r=len(B);N=2**r;nt=r*N//2;nu=r*(r-1)*N//4
  if r>14 or counts['states']+N>1000000 or counts['truths']+nt>20000000 or counts['upward_tests']+nu>20000000:
   assert next(x for x in actual if x.get('kind')=='unresolved' and x['cube']==cid)==dict(kind='unresolved',cube=cid,state_range=[0,N],truths=nt,upward_tests=nu);counts['unresolved']+=1;continue
  A=cube['named'];demands=[dict(center=a['center'],pair=z['pair']) for a in m['attachment_maps'] if a['center'] in A for z in a['incident']];assert demands==cube['demands'];edges=[set(e) for e in m['residual_edges']]+[set(z['pair'])|{a['center']} for a in m['attachment_maps'] for z in a['incident']]
  assert sorted(i for x in mappings if x['cube']==cid for i in [x['case_index']])==cube['raw_case_indices']
  for j,c in enumerate(C):
   assert c['index']==j
   for p in {p0[j],pt[j]}:
    cv=set(c['profiles'][p]['cover']);assert cv<=set(c['vertices']) and len(cv)==c['tau']+c['profiles'][p]['cost'] and cv&set(c['boundary'])==set(c['profiles'][p]['support']) and all(cv&set(e) for e in c['edges'])
  state=[];oldrows=[x for x in oldstates if x[0]==cid];assert len(oldrows)==N
  for X in range(N):
   choices=p0.copy()
   for i,j in enumerate(B):
    if X&(1<<i):choices[j]=pt[j]
   cv=set().union(*(set(c['profiles'][choices[j]]['cover']) for j,c in enumerate(C)));cost=sum(c['profiles'][choices[j]]['cost'] for j,c in enumerate(C));hits=[bool(cv&set(d['pair'])) for d in demands];selected=[a for i,a in enumerate(A) if all(hits[3*i:3*i+3])];sm=sum(1<<A.index(a) for a in selected);hm=sum(1<<i for i,v in enumerate(hits) if v);f=len(selected)-cost;full=cv|(set(m['T'])-set(selected));assert all(full&e for e in edges) and len(cv)==m['baseline']+cost and len(full)==m['baseline']+len(m['T'])-f
   assert oldrows[X]==[cid,X,f,cost,sm,hm];state.append(dict(mask=X,score=f,cost=cost,selected=selected,pair_hit_mask=hm,residual_cover=sorted(cv),full_cover=sorted(full)))
  ways=[0]*N;ways[0]=1
  for Y in range(1,N):ways[Y]=sum(ways[Y^(1<<j)] for j in range(r) if Y&(1<<j) and state[Y]['score']>=state[Y^(1<<j)]['score'])
  old=next(x for x in objects if x.get('kind')=='cube_audit' and x['cube']==cid);assert ways==old['dp_counts'] and ways[-1]>0
  def transition(X,Y):
   a=state[X];b=state[Y];sa=sum(1<<A.index(t) for t in a['selected']);sb=sum(1<<A.index(t) for t in b['selected'])
   return dict(before=a,after=b,score_delta=b['score']-a['score'],lost_pairs=a['pair_hit_mask']&~b['pair_hit_mask'],gained_pairs=b['pair_hit_mask']&~a['pair_hit_mask'],lost_centers=sa&~sb,gained_centers=sb&~sa)
  positive=bad=both=0
  for j in range(r):
   # Compute all truth values first,then compare adjacent entries by numeric full masks.
   contexts=[X for X in range(N) if X&(1<<j)==0];truth={X:state[X|1<<j]['score']>=state[X]['score'] for X in contexts};viol=[];tested=0
   for X in contexts:
    for k in range(r):
     if k!=j and X&(1<<k)==0:
      Y=X|(1<<k);tested+=1
      if truth[X] and not truth[Y]:viol.append([X,Y,state[X|1<<j]['score']-state[X]['score'],state[Y|1<<j]['score']-state[Y]['score'],ways[X]>0,ways[Y]>0,ways[X|1<<j]>0,ways[Y|1<<j]>0])
   assert tested==(r-1)*N//4;positive+=len(viol)==0;bad+=len(viol);both+=sum(v[4] and v[5] for v in viol);ex=None
   if viol:
    X,Y=viol[0][:2];ex=dict(violation_index=0,enabled=transition(X,X|1<<j),disabled=transition(Y,Y|1<<j))
   expect=dict(kind='action_guard',cube=cid,local_action=j,component=B[j],contexts='numeric masks with this local action absent',truth=[truth[X] for X in contexts],upward_tests=tested,violations=viol,physical_example=ex)
   assert next(x for x in actual if x.get('kind')=='action_guard' and x['cube']==cid and x['local_action']==j)==expect
  result=next(x for x in actual if x.get('kind')=='cube_result' and x['cube']==cid);path=result['nondecreasing_path'];assert path[0]==state[0] and path[-1]==state[-1] and len(path)==r+1
  for a,b in zip(path,path[1:]):assert a==state[a['mask']] and b==state[b['mask']] and a['mask']&b['mask']==a['mask'] and (a['mask']^b['mask']).bit_count()==1 and b['score']>=a['score']
  expect=dict(kind='cube_result',cube=cid,tid=tid,raw_case_indices=cube['raw_case_indices'],support=r,positive_actions=positive,all_guards_upward=bad==0,violations=bad,both_contexts_reachable=both,full_reachable=True,orders=ways[-1],old_one_paid_criterion=old['complete_activation'],dp_counts=ways,nondecreasing_path=path,conditional_AR1_AR2_applicable=bad==0);assert result==expect
  outcomes.append({k:v for k,v in expect.items() if k not in ('kind','dp_counts','nondecreasing_path')});emit(dict(kind='checked_cube',**outcomes[-1]))
  counts['cubes']+=1;counts['actions']+=r;counts['states']+=N;counts['truths']+=nt;counts['upward_tests']+=nu;counts['violations']+=bad;counts['reachable_context_violations']+=both;counts['positive_cubes']+=bad==0;counts['positive_actions']+=positive;counts['full_reachable_cubes']+=1
 score=[1,0,0,1];reach={0}
 for n in range(1,3):
  for word in itertools.permutations(range(2),n):
   X=0;legal=True
   for j in word:
    if score[X|1<<j]<score[X]:legal=False;break
    X|=1<<j
   if legal:reach.add(X)
 guards=[[score[X|1<<j]>=score[X] for X in range(4) if not X&(1<<j)] for j in range(2)]
 assert reach=={0} and guards==[[False,True],[False,True]] and next(x for x in actual if x['kind']=='abstract_deadlock')==dict(kind='abstract_deadlock',scores=score,guards=guards,reachable=[0],physical_host_claim=False)
 summary=dict(kind='summary',**counts,outcomes=outcomes,dp_states=counts['states'],optional_family_pair_tests=0,optional_permutations=0,geometry='Inherited;not rerun',fresh_full_host_minima=False,host_wide_compatibility_threshold_open=True,universal_weighted_bound=False,assignments_complete=False)
 assert next(x for x in actual if x['kind']=='summary')==summary
 assert len(actual)==42+counts['actions']+counts['cubes']+counts['unresolved']+2
 assert counts['states']<=1000000 and counts['truths']<=20000000 and counts['upward_tests']<=20000000
 emit(dict(**summary,method='Independent whole-point covers,truth dictionaries,predecessor DP and exhaustive deadlock words'))
if __name__=='__main__':run('scripts/verify_rs0003_all_action_readiness.py',main,{'scripts/construct_rs0003_all_action_readiness.py':'dd5c6e02ea19e34bcfa5e76074534f86065365d0830b1a8dcacdc1c03d1e55a9','audits/phase28-rs0003-all-action-readiness/certificates.jsonl':'1b3d2549dcf4aa1c436bd4de89dc067cc36aad88521ac04d4c471cddaa973513'},'independent')
