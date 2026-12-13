"""Exact Boolean center normal forms,complete controls and literal pair interpretations."""
from pathlib import Path
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_boolean_normal_form_io import run
R=Path(__file__).resolve().parents[1]
def emit(x):print(json.dumps(x,sort_keys=True,separators=(',',':')))
def read(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
import math
def classify(c):
 n=(len(c)-1).bit_length();high=[S for S in range(len(c)) if S.bit_count()>=2 and c[S]];assert all(c[S]>=0 for S in high)
 def f(kind,L=0,extra=None,gain=None):return dict(kind=kind,loss_mask=L,extra=extra,gain=gain)
 if c[0]==0:
  nz=[S for S in range(1,len(c)) if c[S]]
  if not nz:return f('zero')
  assert len(nz)==1 and c[nz[0]]==1;return f('gain',gain=nz[0])
 assert c[0]==1 and all(c[1<<j] in (0,-1) for j in range(n));L=sum(1<<j for j in range(n) if c[1<<j]==-1);l=L.bit_count()
 if l==0:assert high==[];return f('one')
 if l==1:
  assert len(high)<=1 and all(c[S]==1 and S&L==L for S in high);return f('one_loss',L,high[0] if high else None)
 if l==2:
  assert c[L] in (1,2)
  if c[L]==2:assert high==[L];return f('two_loss_equality',L)
  extra=[S for S in high if S!=L];assert len(extra)<=1 and all(c[S]==1 and S&L for S in extra);return f('two_loss_base',L,extra[0] if extra else None)
 assert l==3;ix=[j for j in range(n) if L>>j&1];pairs=sorted((1<<j)|(1<<k) for j in ix for k in ix if j<k);assert high==pairs and all(c[S]==1 for S in high);return f('three_loss_equality',L)
def evaluate(f,X):
 kind=f['kind'];L=f['loss_mask'];extra=f['extra'];contained=lambda S:int(S is not None and S&X==S)
 if kind=='zero':return 0
 if kind=='one':return 1
 if kind=='gain':return contained(f['gain'])
 value=1-(L&X).bit_count()
 if kind=='one_loss':return value+contained(extra)
 if kind=='two_loss_equality':return value+2*contained(L)
 if kind=='two_loss_base':return value+contained(L)+contained(extra)
 assert kind=='three_loss_equality';ix=[j for j in range(L.bit_length()) if L>>j&1];return value+sum(contained((1<<j)|(1<<k)) for j in ix for k in ix if j<k)
def controls():
 accepted=rejected=state_values=domain=0;by_dimension=[]
 for n in range(5):
  N=1<<n;yes=no=0
  for table in range(1<<N):
   values=[(table>>X)&1 for X in range(N)];c=values.copy()
   for j in range(n):
    for S in range(N):
     if S>>j&1:c[S]-=c[S^(1<<j)]
   bad=next((S for S in range(N) if S.bit_count()>=2 and c[S]<0),None)
   if bad is not None:emit([n,table,bad,c[bad]]);no+=1
   else:
    form=classify(c);assert [evaluate(form,X) for X in range(N)]==values;emit(dict(kind='accepted_control',dimension=n,table=table,form=form));yes+=1
   state_values+=N;domain+=3**n
  expected=[2,4][n] if n<2 else 2**n+1+n*2**(n-1)+math.comb(n,2)*(3*2**(n-2)-1)+math.comb(n,3)
  assert yes==expected;accepted+=yes;rejected+=no;by_dimension.append(yes);emit(dict(kind='control_census',dimension=n,candidates=1<<N,accepted=yes,rejected=no,proved_count=expected))
 assert accepted+rejected<=100000 and domain<=12000000 and accepted<=1000000
 return dict(candidate_tables=accepted+rejected,accepted=accepted,rejected=rejected,function_state_values=state_values,independent_signed_subset_domain=domain,normal_form_instances=accepted,accepted_by_dimension=by_dimension)

def main():
 control_stats=controls()
 old=read('audits/phase28-rs0003-large-factor-lift/certificates.jsonl');obj=[x for x in old if isinstance(x,dict)];states=[x for x in old if isinstance(x,list)];ps=read('audits/phase28-rs0003-paid-support/certificates.jsonl');mb=read('audits/phase28-rs0003-mobius/certificates.jsonl')
 maps=[x for x in obj if x.get('kind')=='raw_case'];assert len(maps)==42 and [x['case_index'] for x in maps]==list(range(42))
 for x in maps:emit(dict(kind='source_mapping',raw_mapping=x))
 totals=dict(cubes=0,actions=0,states=0,center_functions=0,center_truths=0,pair_truths=0,unresolved=0);outcomes=[];form_hist={}
 for cube in [x for x in obj if x.get('kind')=='cube']:
  cid=cube['cube'];tid=cube['tid'];B=cube['changed_components'];r=len(B);N=1<<r;center_domain=N*len(cube['named'])
  if r>14 or totals['states']+N>1000000 or totals['center_truths']+center_domain>2000000:
   emit(dict(kind='unresolved',cube=cid,state_range=[0,N],center_truths=center_domain));totals['unresolved']+=1;continue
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
  coefficient_rows=[x for x in mb if isinstance(x,list) and x[0]==cid];assert len(coefficient_rows)==N;cube_hist={}
  for a,t in enumerate(A):
   c=[row[3+a] for row in coefficient_rows];form=classify(c);truth=[bool(row[2]>>a&1) for row in data];assert [evaluate(form,X) for X in range(N)]==[int(x) for x in truth]
   high=[[S,z] for S,z in enumerate(c) if S.bit_count()>=2 and z];assert all(z>=0 for S,z in high)
   labels=lambda S:None if S is None else [B[j] for j in range(r) if S>>j&1]
   sig=[]
   for q in range(3):
    pair=D[3*a+q]['pair'];pv=set(pair);fixed=any(set(C[j]['profiles'][p0[j]]['cover'])&pv for j in range(len(C)) if j not in B);switches=[[j,bool(set(C[j]['profiles'][p0[j]]['cover'])&pv),bool(set(C[j]['profiles'][pt[j]]['cover'])&pv)] for j in B];sig.append(dict(pair=pair,fixed_hit=fixed,switches=switches))
    for X in range(N):
     hit=fixed or any(z[2] if X>>i&1 else z[1] for i,z in enumerate(switches));assert hit==bool(data[X][3]&(1<<(3*a+q)))
   emit(dict(kind='physical_center',cube=cid,tid=tid,center=t,constant=c[0],form=form,loss_components=labels(form['loss_mask']),gain_components=labels(form['gain']),extra_components=labels(form['extra']),positive_higher_terms=high,pair_signatures=sig,truth=truth))
   cube_hist[form['kind']]=cube_hist.get(form['kind'],0)+1;form_hist[form['kind']]=form_hist.get(form['kind'],0)+1
  fullword=previous['nondecreasing_path'];assert fullword[0]==point(0) and fullword[-1]==point(N-1)
  for a,b in zip(fullword,fullword[1:]):assert a==point(a['mask']) and b==point(b['mask']) and a['mask']&b['mask']==a['mask'] and (a['mask']^b['mask']).bit_count()==1 and b['score']>=a['score']
  result=dict(kind='cube_result',cube=cid,tid=tid,raw_case_indices=cube['raw_case_indices'],support=r,named_centers=A,changed_components=B,center_functions=len(A),center_truths=N*len(A),pair_truths=3*N*len(A),form_histogram=cube_hist,full_reachable=True,orders=ways[-1],dp_counts=ways,nondecreasing_path=fullword);emit(result);outcomes.append({k:v for k,v in result.items() if k not in ('kind','dp_counts','nondecreasing_path')})
  totals['cubes']+=1;totals['actions']+=r;totals['states']+=N;totals['center_functions']+=len(A);totals['center_truths']+=N*len(A);totals['pair_truths']+=3*N*len(A)
 assert totals['states']<=1000000 and totals['center_truths']<=2000000
 emit(dict(kind='summary',**totals,controls=control_stats,form_histogram=form_hist,outcomes=outcomes,dp_states=totals['states'],physical_coefficients='Inherited pinned complete MB tables;not retransformed',geometry='Inherited;not rerun',fresh_full_host_minima=False,host_wide_compatibility_threshold_open=True,universal_weighted_bound=False,assignments_complete=False))
if __name__=='__main__':run('scripts/construct_rs0003_boolean_normal_form.py',main,{},'certificates')
