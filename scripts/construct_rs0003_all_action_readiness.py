"""Whole-cube bitmask readiness and forward path counting; no shared algorithms."""
from pathlib import Path
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_all_action_readiness_io import run
R=Path(__file__).resolve().parents[1]
def emit(x):print(json.dumps(x,sort_keys=True,separators=(',',':')))
def read(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
def main():
 old=read('audits/phase28-rs0003-large-factor-lift/certificates.jsonl');obj=[x for x in old if isinstance(x,dict)];states=[x for x in old if isinstance(x,list)];ps=read('audits/phase28-rs0003-paid-support/certificates.jsonl')
 maps=[x for x in obj if x.get('kind')=='raw_case'];assert len(maps)==42 and [x['case_index'] for x in maps]==list(range(42))
 for x in maps:emit(dict(kind='source_mapping',raw_mapping=x))
 totals=dict(cubes=0,actions=0,states=0,truths=0,upward_tests=0,violations=0,reachable_context_violations=0,positive_cubes=0,positive_actions=0,full_reachable_cubes=0,unresolved=0);outcomes=[]
 for cube in [x for x in obj if x.get('kind')=='cube']:
  cid=cube['cube'];tid=cube['tid'];B=cube['changed_components'];r=len(B);N=1<<r;truths=r*N//2;tests=r*(r-1)*N//4
  if r>14 or totals['states']+N>1000000 or totals['truths']+truths>20000000 or totals['upward_tests']+tests>20000000:
   emit(dict(kind='unresolved',cube=cid,state_range=[0,N],truths=truths,upward_tests=tests));totals['unresolved']+=1;continue
  m=next(x for x in ps if x.get('kind')=='model' and x['tid']==tid);C=[x for x in ps if x.get('kind')=='component_profiles' and x['tid']==tid];A=cube['named'];D=cube['demands'];E=[sum(1<<v for v in e) for e in m['residual_edges']]+[sum(1<<v for v in z['pair']+[a['center']]) for a in m['attachment_maps'] for z in a['incident']]
  p0=cube['source_choices'];pt=cube['target_choices'];cb=[[sum(1<<v for v in p['cover']) for p in c['profiles']] for c in C];pb=[[sum(1<<d for d,q in enumerate(D) if set(p['cover'])&set(q['pair'])) for p in c['profiles']] for c in C];data=[]
  rows=[x for x in states if x[0]==cid];assert len(rows)==N
  for X in range(N):
   switched={B[i] for i in range(r) if X>>i&1};cv=cost=hm=0
   for j,c in enumerate(C):
    p=pt[j] if j in switched else p0[j];cv|=cb[j][p];hm|=pb[j][p];cost+=c['profiles'][p]['cost']
   sel=sum(1<<a for a in range(len(A)) if (hm>>(3*a))&7==7);f=sel.bit_count()-cost;full=cv|sum(1<<t for t in m['T'] if t not in [a for i,a in enumerate(A) if sel>>i&1]);assert cv.bit_count()==m['baseline']+cost and full.bit_count()==m['baseline']+len(m['T'])-f and all(full&e for e in E)
   assert rows[X]==[cid,X,f,cost,sel,hm];data.append((f,cost,sel,hm,cv))
  ways=[0]*N;ways[0]=1
  for X in range(N):
   for j in range(r):
    if not X>>j&1 and data[X|1<<j][0]>=data[X][0]:ways[X|1<<j]+=ways[X]
  previous=next(x for x in obj if x.get('kind')=='cube_audit' and x['cube']==cid);assert ways==previous['dp_counts'] and ways[-1]>0
  def point(X):
   f,cost,sel,hm,cv=data[X];S=[a for i,a in enumerate(A) if sel>>i&1];full=cv|sum(1<<t for t in m['T'] if t not in S)
   return dict(mask=X,score=f,cost=cost,selected=S,pair_hit_mask=hm,residual_cover=[v for v in range(cv.bit_length()) if cv>>v&1],full_cover=[v for v in range(full.bit_length()) if full>>v&1])
  def transition(X,Y):return dict(before=point(X),after=point(Y),score_delta=data[Y][0]-data[X][0],lost_pairs=data[X][3]&~data[Y][3],gained_pairs=data[Y][3]&~data[X][3],lost_centers=data[X][2]&~data[Y][2],gained_centers=data[Y][2]&~data[X][2])
  badcube=0;positive=0;both=0
  for j in range(r):
   contexts=[X for X in range(N) if not X>>j&1];g=[data[X|1<<j][0]>=data[X][0] for X in contexts];viol=[];nt=0
   for X in contexts:
    for k in range(r):
     if k==j or X>>k&1:continue
     Y=X|1<<k;nt+=1
     if data[X|1<<j][0]>=data[X][0] and data[Y|1<<j][0]<data[Y][0]:viol.append([X,Y,data[X|1<<j][0]-data[X][0],data[Y|1<<j][0]-data[Y][0],bool(ways[X]),bool(ways[Y]),bool(ways[X|1<<j]),bool(ways[Y|1<<j])])
   assert nt==(r-1)*(N//4);badcube+=len(viol);positive+=not viol;both+=sum(v[4] and v[5] for v in viol)
   example=None
   if viol:
    X,Y=viol[0][:2];example=dict(violation_index=0,enabled=transition(X,X|1<<j),disabled=transition(Y,Y|1<<j))
   emit(dict(kind='action_guard',cube=cid,local_action=j,component=B[j],contexts='numeric masks with this local action absent',truth=g,upward_tests=nt,violations=viol,physical_example=example))
  fullword=previous['nondecreasing_path'];assert fullword[0]==point(0) and fullword[-1]==point(N-1)
  for a,b in zip(fullword,fullword[1:]):assert a==point(a['mask']) and b==point(b['mask']) and a['mask']&b['mask']==a['mask'] and (a['mask']^b['mask']).bit_count()==1 and b['score']>=a['score']
  result=dict(kind='cube_result',cube=cid,tid=tid,raw_case_indices=cube['raw_case_indices'],support=r,positive_actions=positive,all_guards_upward=not badcube,violations=badcube,both_contexts_reachable=both,full_reachable=True,orders=ways[-1],old_one_paid_criterion=previous['complete_activation'],dp_counts=ways,nondecreasing_path=fullword,conditional_AR1_AR2_applicable=not badcube)
  emit(result);outcomes.append({k:v for k,v in result.items() if k not in ('kind','dp_counts','nondecreasing_path')})
  totals['cubes']+=1;totals['actions']+=r;totals['states']+=N;totals['truths']+=truths;totals['upward_tests']+=tests;totals['violations']+=badcube;totals['reachable_context_violations']+=both;totals['positive_cubes']+=not badcube;totals['positive_actions']+=positive;totals['full_reachable_cubes']+=1
 # Exhaustive abstract positive-guard deadlock,independent of physical-host claims.
 score=[1,0,0,1];guards=[[score[X|1<<j]>=score[X] for X in range(4) if not X>>j&1] for j in range(2)];reachable={0}
 for X in range(4):
  for j in range(2):
   if X in reachable and not X>>j&1 and score[X|1<<j]>=score[X]:reachable.add(X|1<<j)
 assert guards==[[False,True],[False,True]] and reachable=={0};emit(dict(kind='abstract_deadlock',scores=score,guards=guards,reachable=sorted(reachable),physical_host_claim=False))
 assert totals['states']<=1000000 and totals['truths']<=20000000 and totals['upward_tests']<=20000000
 emit(dict(kind='summary',**totals,outcomes=outcomes,dp_states=totals['states'],optional_family_pair_tests=0,optional_permutations=0,geometry='Inherited;not rerun',fresh_full_host_minima=False,host_wide_compatibility_threshold_open=True,universal_weighted_bound=False,assignments_complete=False))
if __name__=='__main__':run('scripts/construct_rs0003_all_action_readiness.py',main,{},'certificates')
