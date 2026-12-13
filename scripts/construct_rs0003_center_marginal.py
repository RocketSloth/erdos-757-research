"""Whole-cube center marginals,all square values and minimal prerequisite contexts."""
from pathlib import Path
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_center_marginal_io import run
R=Path(__file__).resolve().parents[1]
def emit(x):print(json.dumps(x,sort_keys=True,separators=(',',':')))
def read(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
def main():
 old=read('audits/phase28-rs0003-large-factor-lift/certificates.jsonl');obj=[x for x in old if isinstance(x,dict)];states=[x for x in old if isinstance(x,list)];ps=read('audits/phase28-rs0003-paid-support/certificates.jsonl');ar=read('audits/phase28-rs0003-all-action-readiness/certificates.jsonl')
 maps=[x for x in obj if x.get('kind')=='raw_case'];assert len(maps)==42 and [x['case_index'] for x in maps]==list(range(42))
 for x in maps:emit(dict(kind='source_mapping',raw_mapping=x))
 totals=dict(cubes=0,actions=0,states=0,truths=0,squares=0,negative_squares=0,supermodular_cubes=0,minimal_groups=0,constant_true_guards=0,constant_false_guards=0,prime_candidates=0,dnf_term_tests=0,unresolved=0);outcomes=[]
 for cube in [x for x in obj if x.get('kind')=='cube']:
  cid=cube['cube'];tid=cube['tid'];B=cube['changed_components'];r=len(B);N=1<<r;truths=r*N//2;squares=r*(r-1)*N//8
  if r>14 or totals['states']+N>1000000 or totals['truths']+truths>20000000 or totals['squares']+squares>10000000 or totals['prime_candidates']+truths>2000000:
   emit(dict(kind='unresolved',cube=cid,state_range=[0,N],truths=truths,squares=squares));totals['unresolved']+=1;continue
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
  cube_negative=cube_squares=0;hist={};pair_failures=0
  for j in range(r):
   for k in range(j+1,r):
    values=[];negative=[];example=None
    for X in range(N):
     if X>>j&1 or X>>k&1:continue
     Y=X|1<<j;Z=X|1<<k;V=Y|1<<k;d=data[V][0]-data[Y][0]-data[Z][0]+data[X][0]
     vector=[((data[V][2]>>a)&1)-((data[Y][2]>>a)&1)-((data[Z][2]>>a)&1)+((data[X][2]>>a)&1) for a in range(len(A))];assert sum(vector)==d
     values.append(d);hist[str(d)]=hist.get(str(d),0)+1;cube_squares+=1
     if d<0:
      reach=sum(int(bool(ways[u]))<<z for z,u in enumerate([X,Y,Z,V]));negative.append([X,d,vector,reach])
      if example is None:example=dict(negative_index=0,context=X,contributions=vector,reachable_mask=reach,sides=[transition(X,Y),transition(X,Z),transition(Y,V),transition(Z,V)])
    cube_negative+=len(negative);pair_failures+=bool(negative)
    emit(dict(kind='square_pair',cube=cid,local_actions=[j,k],components=[B[j],B[k]],contexts='numeric masks with both local actions absent',mixed_values=values,negative_squares=negative,physical_example=example))
  assert cube_squares==r*(r-1)*N//8
  cube_groups=cube_consttrue=cube_constfalse=0;cube_dnf=0
  for j in range(r):
   contexts=[X for X in range(N) if not X>>j&1];g={X:data[X|1<<j][0]>=data[X][0] for X in contexts};oldguard=next(x for x in ar if x.get('kind')=='action_guard' and x['cube']==cid and x['local_action']==j);assert [g[X] for X in contexts]==oldguard['truth'] and oldguard['violations']==[]
   minimal=[X for X in contexts if g[X] and not any(X>>k&1 and g[X&~(1<<k)] for k in range(r) if k!=j)]
   for X in contexts:
    fit=False
    for M in minimal:
     cube_dnf+=1
     if M&X==M:fit=True;break
    assert fit==g[X]
   components=[[B[k] for k in range(r) if M>>k&1] for M in minimal];cube_groups+=len(minimal);cube_consttrue+=minimal==[0];cube_constfalse+=not minimal
   emit(dict(kind='guard_primes',cube=cid,local_action=j,component=B[j],minimal_masks=minimal,minimal_components=components,constant_true=minimal==[0],constant_false=not minimal,truths=len(contexts),true_contexts=sum(g.values()),prime_candidates=len(contexts)))
  fullword=previous['nondecreasing_path'];assert fullword[0]==point(0) and fullword[-1]==point(N-1)
  for a,b in zip(fullword,fullword[1:]):assert a==point(a['mask']) and b==point(b['mask']) and a['mask']&b['mask']==a['mask'] and (a['mask']^b['mask']).bit_count()==1 and b['score']>=a['score']
  result=dict(kind='cube_result',cube=cid,tid=tid,raw_case_indices=cube['raw_case_indices'],support=r,squares=cube_squares,mixed_histogram=hist,negative_squares=cube_negative,failed_component_pairs=pair_failures,supermodular=not cube_negative,all_guards_upward=True,full_reachable=True,orders=ways[-1],minimal_groups=cube_groups,constant_true_guards=cube_consttrue,constant_false_guards=cube_constfalse,prime_candidates=truths,dnf_term_tests=cube_dnf,dp_counts=ways,nondecreasing_path=fullword)
  emit(result);outcomes.append({k:v for k,v in result.items() if k not in ('kind','dp_counts','nondecreasing_path')})
  totals['cubes']+=1;totals['actions']+=r;totals['states']+=N;totals['truths']+=truths;totals['squares']+=cube_squares;totals['negative_squares']+=cube_negative;totals['supermodular_cubes']+=not cube_negative;totals['minimal_groups']+=cube_groups;totals['constant_true_guards']+=cube_consttrue;totals['constant_false_guards']+=cube_constfalse;totals['prime_candidates']+=truths;totals['dnf_term_tests']+=cube_dnf
 score=[0,1,1,1];guards=[[score[X|1<<j]>=score[X] for X in range(4) if not X>>j&1] for j in range(2)];mixed=score[3]-score[1]-score[2]+score[0];assert guards==[[True,True],[True,True]] and mixed==-1
 emit(dict(kind='abstract_positive_not_supermodular',scores=score,guards=guards,mixed_difference=mixed,full_orders=2,physical_host_claim=False))
 assert totals['states']<=1000000 and totals['squares']<=10000000 and totals['truths']<=20000000 and totals['prime_candidates']<=2000000
 emit(dict(kind='summary',**totals,outcomes=outcomes,dp_states=totals['states'],optional_family_pair_tests=0,optional_permutations=0,geometry='Inherited;not rerun',fresh_full_host_minima=False,host_wide_compatibility_threshold_open=True,universal_weighted_bound=False,assignments_complete=False))
if __name__=='__main__':run('scripts/construct_rs0003_center_marginal.py',main,{},'certificates')
