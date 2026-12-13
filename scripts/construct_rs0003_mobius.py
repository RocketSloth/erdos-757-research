"""Exact score and center interaction coefficients by fast subset transforms."""
from pathlib import Path
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_mobius_io import run
R=Path(__file__).resolve().parents[1]
def emit(x):print(json.dumps(x,sort_keys=True,separators=(',',':')))
def read(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
def main():
 old=read('audits/phase28-rs0003-large-factor-lift/certificates.jsonl');obj=[x for x in old if isinstance(x,dict)];states=[x for x in old if isinstance(x,list)];ps=read('audits/phase28-rs0003-paid-support/certificates.jsonl');cm=read('audits/phase28-rs0003-center-marginal/certificates.jsonl')
 maps=[x for x in obj if x.get('kind')=='raw_case'];assert len(maps)==42 and [x['case_index'] for x in maps]==list(range(42))
 for x in maps:emit(dict(kind='source_mapping',raw_mapping=x))
 totals=dict(cubes=0,actions=0,states=0,coefficient_rows=0,signed_subset_domain=0,positive_interaction_cubes=0,negative_higher_score_coefficients=0,negative_higher_center_coefficients=0,center_cancellation_masks=0,unresolved=0);outcomes=[]
 for cube in [x for x in obj if x.get('kind')=='cube']:
  cid=cube['cube'];tid=cube['tid'];B=cube['changed_components'];r=len(B);N=1<<r;subset_domain=3**r
  if r>14 or totals['states']+N>1000000 or totals['coefficient_rows']+N>1000000 or totals['signed_subset_domain']+subset_domain>30000000:
   emit(dict(kind='unresolved',cube=cid,coefficient_range=[0,N],signed_subset_domain=subset_domain));totals['unresolved']+=1;continue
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
  vals=[[x[0]]+[(x[2]>>a)&1 for a in range(len(A))] for x in data];coef=[v.copy() for v in vals]
  for j in range(r):
   for S in range(N):
    if S>>j&1:
     for a in range(len(A)+1):coef[S][a]-=coef[S^(1<<j)][a]
  inverse=[v.copy() for v in coef]
  for j in range(r):
   for X in range(N):
    if X>>j&1:
     for a in range(len(A)+1):inverse[X][a]+=inverse[X^(1<<j)][a]
  assert inverse==vals
  negative_score=[];negative_center=[];cancel=[];score_hist={};center_hist={}
  source_cost=data[0][1];cost_deltas=[C[B[j]]['profiles'][pt[B[j]]]['cost']-C[B[j]]['profiles'][p0[B[j]]]['cost'] for j in range(r)]
  for S,v in enumerate(coef):
   degree=S.bit_count();cost_coefficient=source_cost if S==0 else cost_deltas[S.bit_length()-1] if degree==1 else 0;assert v[0]==sum(v[1:])-cost_coefficient
   sign=lambda z:'negative' if z<0 else 'positive' if z>0 else 'zero'
   key=str(degree)+':'+sign(v[0]);score_hist[key]=score_hist.get(key,0)+1
   for z in v[1:]:key=str(degree)+':'+sign(z);center_hist[key]=center_hist.get(key,0)+1
   if degree>=2:
    if v[0]<0:negative_score.append(S)
    bad=[a for a,z in enumerate(v[1:]) if z<0]
    if bad:negative_center.append([S,bad])
    if bad and v[0]>=0:cancel.append(S)
   emit([cid,S,*v])
  def example(S,subject):
   terms=[dict(sign=(-1 if (S.bit_count()-U.bit_count())%2 else 1),point=point(U)) for U in range(N) if U&S==U]
   return dict(mask=S,subject=subject,coefficient=coef[S][0 if subject=='score' else 1+A.index(subject)],terms=terms)
  examples=[]
  if negative_score:examples.append(example(negative_score[0],'score'))
  if negative_center:examples.append(example(negative_center[0][0],A[negative_center[0][1][0]]))
  prior=next(x for x in cm if isinstance(x,dict) and x.get('kind')=='cube_result' and x['cube']==cid);assert prior['supermodular'] and prior['orders']==ways[-1]
  fullword=previous['nondecreasing_path'];assert fullword[0]==point(0) and fullword[-1]==point(N-1)
  for a,b in zip(fullword,fullword[1:]):assert a==point(a['mask']) and b==point(b['mask']) and a['mask']&b['mask']==a['mask'] and (a['mask']^b['mask']).bit_count()==1 and b['score']>=a['score']
  result=dict(kind='cube_result',cube=cid,tid=tid,raw_case_indices=cube['raw_case_indices'],support=r,named_centers=A,changed_components=B,coefficient_rows=N,signed_subset_domain=3**r,score_degree_sign=score_hist,center_degree_sign=center_hist,negative_higher_score_masks=negative_score,negative_higher_center_entries=negative_center,cancelled_center_masks=cancel,physical_negative_examples=examples,nonnegative_higher_criterion=not negative_score,prior_supermodular=True,full_reachable=True,orders=ways[-1],dp_counts=ways,nondecreasing_path=fullword)
  emit(result);outcomes.append({k:v for k,v in result.items() if k not in ('kind','dp_counts','nondecreasing_path','physical_negative_examples','negative_higher_center_entries','negative_higher_score_masks','cancelled_center_masks')})
  totals['cubes']+=1;totals['actions']+=r;totals['states']+=N;totals['coefficient_rows']+=N;totals['signed_subset_domain']+=3**r;totals['positive_interaction_cubes']+=not negative_score;totals['negative_higher_score_coefficients']+=len(negative_score);totals['negative_higher_center_coefficients']+=sum(len(x[1]) for x in negative_center);totals['center_cancellation_masks']+=len(cancel)
 control=[0,0,0,1,0,1,1,2];c=control.copy()
 for j in range(3):
  for X in range(8):
   if X>>j&1:c[X]-=c[X^(1<<j)]
 squares=[control[X|1<<j|1<<k]-control[X|1<<j]-control[X|1<<k]+control[X] for j in range(3) for k in range(j+1,3) for X in range(8) if not X>>j&1 and not X>>k&1];assert c==[0,0,0,1,0,1,1,-1] and squares==[1,0,1,0,1,0]
 emit(dict(kind='abstract_nonnecessity',scores=control,coefficients=c,mixed_squares=squares,positive_guards=True,full_orders=6,physical_host_claim=False))
 assert totals['states']<=1000000 and totals['coefficient_rows']<=1000000 and totals['signed_subset_domain']<=30000000
 emit(dict(kind='summary',**totals,outcomes=outcomes,dp_states=totals['states'],optional_square_tests=0,optional_family_pair_tests=0,optional_permutations=0,geometry='Inherited;not rerun',fresh_full_host_minima=False,host_wide_compatibility_threshold_open=True,universal_weighted_bound=False,assignments_complete=False))
if __name__=='__main__':run('scripts/construct_rs0003_mobius.py',main,{},'certificates')
