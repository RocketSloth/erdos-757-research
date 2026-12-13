"""Conditional Horn constraints,least closure and exact fixed-binary-frame cost."""
from pathlib import Path
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_horn_compatibility_io import run
R=Path(__file__).resolve().parents[1]
def emit(x):print(json.dumps(x,sort_keys=True,separators=(',',':')))
def read(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
def translate(f):
 k=f['kind'];L=[j for j in range(f['loss_mask'].bit_length()) if f['loss_mask']>>j&1];M=f['extra'];support=lambda S:[j for j in range(S.bit_length()) if S>>j&1];force=[];forbid=[];edges=[];false=False
 if k=='zero':false=True
 elif k=='one':pass
 elif k=='gain':force=support(f['gain'])
 elif k=='one_loss':
  if M is None:forbid=L
  else:edges=[[L[0],p] for p in support(M) if p!=L[0]]
 elif k=='two_loss_equality':edges=[[L[0],L[1]],[L[1],L[0]]]
 elif k=='two_loss_base':
  if M is None:forbid=L
  elif M&f['loss_mask']==f['loss_mask']:edges=[[L[0],L[1]],[L[1],L[0]]]+[[L[0],p] for p in support(M) if p not in L]
  else:
   anchor=next(j for j in L if M>>j&1);other=next(j for j in L if j!=anchor);edges=[[other,anchor]]+[[anchor,p] for p in support(M) if p!=anchor]
 else:assert k=='three_loss_equality';edges=[[L[0],L[1]],[L[1],L[2]],[L[2],L[0]]]
 return dict(forced=sorted(set(force)),forbidden=sorted(set(forbid)),implications=sorted([list(x) for x in set(tuple(e) for e in edges)]),false=false)
def satisfies(c,X):return not c['false'] and all(X>>j&1 for j in c['forced']) and not any(X>>j&1 for j in c['forbidden']) and all(not X>>j&1 or X>>k&1 for j,k in c['implications'])
def closure(pairs):
 forced=sorted([j,t] for t,c in pairs for j in c['forced']);forbidden=sorted([j,t] for t,c in pairs for j in c['forbidden']);edges=sorted([j,k,t] for t,c in pairs for j,k in c['implications']);false=sorted(t for t,c in pairs if c['false']);X=0;trace=[]
 for j,t in forced:
  if not X>>j&1:X|=1<<j;trace.append([j,'forced',t])
 changed=True
 while changed:
  changed=False
  for j,k,t in edges:
   if X>>j&1 and not X>>k&1:X|=1<<k;trace.append([k,'edge',j,t]);changed=True
 bad=next(([j,t] for j,t in forbidden if X>>j&1),None);unsat=dict(kind='false_center',center=false[0]) if false else dict(kind='forbidden_action',action=bad[0],center=bad[1]) if bad else None
 return dict(forced=forced,forbidden=forbidden,implications=edges,false_centers=false,closure=X,trace=trace,feasible=unsat is None,unsat=unsat)
def controls(nf):
 forms=[x for x in nf if isinstance(x,dict) and x.get('kind')=='accepted_control'];assert len(forms)==173;assignments=sat=unsat=0
 for x in forms:
  n=x['dimension'];N=1<<n;c=translate(x['form']);joint=closure([(0,c)]);weights=[1+j%2 for j in range(n)];cost=lambda X:sum(weights[j] for j in range(n) if X>>j&1);models=[]
  for X in range(N):assert satisfies(c,X)==bool(x['table']>>X&1);assignments+=1;models.extend([X] if satisfies(c,X) else [])
  assert joint['feasible']==bool(models);minimum=cost(joint['closure']) if models else None
  if models:assert minimum==min(cost(X) for X in models);sat+=1
  else:unsat+=1
  emit(dict(kind='translated_control',dimension=n,table=x['table'],form=x['form'],constraints=c,weights=weights,joint=joint,minimum_cost=minimum))
 emit(dict(kind='negative_cost_control',dimension=1,constraints=dict(forced=[],forbidden=[],implications=[],false=False),delta=[-1],least_model=0,least_cost=0,optimum_model=1,optimum_cost=-1,physical_host_claim=False))
 assert len(forms)<=1000000 and assignments<=2000000
 return dict(forms=len(forms),assignments=assignments,feasible_forms=sat,infeasible_forms=unsat,negative_cost_counterexample=True)

def main():
 old=read('audits/phase28-rs0003-large-factor-lift/certificates.jsonl');obj=[x for x in old if isinstance(x,dict)];states=[x for x in old if isinstance(x,list)];ps=read('audits/phase28-rs0003-paid-support/certificates.jsonl');nf=read('audits/phase28-rs0003-boolean-normal-form/certificates.jsonl')
 control_stats=controls(nf)
 maps=[x for x in obj if x.get('kind')=='raw_case'];assert len(maps)==42 and [x['case_index'] for x in maps]==list(range(42))
 for x in maps:emit(dict(kind='source_mapping',raw_mapping=x))
 totals=dict(cubes=0,actions=0,states=0,center_constraints=0,center_subsets=0,feasible_subsets=0,infeasible_subsets=0,independent_state_subset_domain=0,unresolved=0);outcomes=[]
 for cube in [x for x in obj if x.get('kind')=='cube']:
  cid=cube['cube'];tid=cube['tid'];B=cube['changed_components'];r=len(B);N=1<<r;subset_count=1<<len(cube['named']);subset_domain=N*subset_count
  if r>14 or totals['states']+N>1000000 or totals['center_subsets']+subset_count>20000 or totals['independent_state_subset_domain']+subset_domain>40000000:
   emit(dict(kind='unresolved',cube=cid,state_range=[0,N],center_subset_range=[0,subset_count]));totals['unresolved']+=1;continue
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
  centers=[next(x for x in nf if isinstance(x,dict) and x.get('kind')=='physical_center' and x['cube']==cid and x['center']==t) for t in A];compiled=[translate(x['form']) for x in centers]
  for a,t in enumerate(A):
   assert all(satisfies(compiled[a],X)==bool(data[X][2]>>a&1) for X in range(N));emit(dict(kind='center_constraints',cube=cid,tid=tid,center=t,form=centers[a]['form'],constraints=compiled[a]))
  deltas=[C[j]['profiles'][pt[j]]['cost']-C[j]['profiles'][p0[j]]['cost'] for j in B];assert all(d>=0 for d in deltas);base=data[0][1];minima=[];feasible=0
  def primal(X,S):
   p=point(X);selected=[t for a,t in enumerate(A) if S>>a&1];cover=sorted(set(p['residual_cover'])|(set(m['T'])-set(selected)));cost=p['cost'];assert S&data[X][2]==S and len(cover)==m['baseline']+len(m['T'])-S.bit_count()+cost and all(sum(1<<v for v in cover)&e for e in E)
   return dict(mask=X,selected_centers=selected,actual_recovered=p['selected'],cost=cost,selected_credit=S.bit_count()-cost,actual_credit=p['score'],residual_cover=p['residual_cover'],selected_full_cover=cover,all_recovered_full_cover=p['full_cover'])
  for S in range(1<<len(A)):
   joint=closure([(t,compiled[a]) for a,t in enumerate(A) if S>>a&1]);minimum=None;witness=None
   if joint['feasible']:
    X=joint['closure'];minimum=base+sum(deltas[j] for j in range(r) if X>>j&1);assert minimum==data[X][1];witness=primal(X,S);feasible+=1
   minima.append(minimum);emit(dict(kind='selected_case',cube=cid,selection=S,selected=[t for a,t in enumerate(A) if S>>a&1],**joint,minimum_cost=minimum,witness=witness))
  best=max(S.bit_count()-c for S,c in enumerate(minima) if c is not None);bestS=[S for S,c in enumerate(minima) if c is not None and S.bit_count()-c==best];state_best=max(x[0] for x in data);state_attainers=[X for X,x in enumerate(data) if x[0]==state_best];assert best==state_best
  fullword=previous['nondecreasing_path'];assert fullword[0]==point(0) and fullword[-1]==point(N-1)
  for a,b in zip(fullword,fullword[1:]):assert a==point(a['mask']) and b==point(b['mask']) and a['mask']&b['mask']==a['mask'] and (a['mask']^b['mask']).bit_count()==1 and b['score']>=a['score']
  result=dict(kind='cube_result',cube=cid,tid=tid,raw_case_indices=cube['raw_case_indices'],support=r,named_centers=A,changed_components=B,source_excess=base,action_deltas=deltas,center_subsets=1<<len(A),feasible_subsets=feasible,infeasible_subsets=(1<<len(A))-feasible,independent_state_subset_domain=N*(1<<len(A)),minimum_costs=minima,maximum_credit=best,best_selections=bestS,state_maximum_credit=state_best,state_attainers=state_attainers,target_credit=data[-1][0],target_is_maximum=state_best==data[-1][0],orders=ways[-1],dp_counts=ways,nondecreasing_path=fullword);emit(result);outcomes.append({k:v for k,v in result.items() if k not in ('kind','dp_counts','nondecreasing_path','minimum_costs','state_attainers')})
  totals['cubes']+=1;totals['actions']+=r;totals['states']+=N;totals['center_constraints']+=len(A);totals['center_subsets']+=1<<len(A);totals['feasible_subsets']+=feasible;totals['infeasible_subsets']+=(1<<len(A))-feasible;totals['independent_state_subset_domain']+=N*(1<<len(A))
 assert totals['states']<=1000000 and totals['center_subsets']<=20000 and totals['independent_state_subset_domain']<=40000000
 emit(dict(kind='summary',**totals,controls=control_stats,outcomes=outcomes,dp_states=totals['states'],NF_classification='Inherited pinned complete normal forms;not rerun',geometry='Inherited;not rerun',fresh_full_host_minima=False,full_profile_optimum=False,host_wide_compatibility_threshold_open=True,universal_weighted_bound=False,assignments_complete=False))
if __name__=='__main__':run('scripts/construct_rs0003_horn_compatibility.py',main,{},'certificates')
