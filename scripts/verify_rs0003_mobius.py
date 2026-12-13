"""Independent whole-cover signed-subset coefficients and direct unsigned inversion."""
from pathlib import Path
import json,sys,itertools
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_mobius_io import run
R=Path(__file__).resolve().parents[1]
def read(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
def emit(x):print(json.dumps(x,sort_keys=True,separators=(',',':')))
def main():
 source=read('audits/phase28-rs0003-large-factor-lift/certificates.jsonl');objects=[x for x in source if isinstance(x,dict)];oldstates=[x for x in source if isinstance(x,list)];ps=read('audits/phase28-rs0003-paid-support/certificates.jsonl');records=read('audits/phase28-rs0003-mobius/certificates.jsonl');actual=[x for x in records if isinstance(x,dict)];coefficient_rows=[x for x in records if isinstance(x,list)];cm=read('audits/phase28-rs0003-center-marginal/certificates.jsonl')
 mappings=[x for x in objects if x.get('kind')=='raw_case'];assert len(mappings)==42 and [x['case_index'] for x in mappings]==list(range(42))
 assert [x for x in actual if x['kind']=='source_mapping']==[dict(kind='source_mapping',raw_mapping=x) for x in mappings]
 headers=[x for x in objects if x.get('kind')=='cube'];assert [x['cube'] for x in headers]==list(range(42))
 counts=dict(cubes=0,actions=0,states=0,coefficient_rows=0,signed_subset_domain=0,positive_interaction_cubes=0,negative_higher_score_coefficients=0,negative_higher_center_coefficients=0,center_cancellation_masks=0,unresolved=0);outcomes=[]
 for cube in headers:
  cid=cube['cube'];tid=cube['tid'];m=next(x for x in ps if x.get('kind')=='model' and x['tid']==tid);C=sorted([x for x in ps if x.get('kind')=='component_profiles' and x['tid']==tid],key=lambda x:x['index']);p0=cube['source_choices'];pt=cube['target_choices'];B=[j for j in range(len(C)) if p0[j]!=pt[j]];assert B==cube['changed_components'];r=len(B);N=2**r;subset_domain=3**r
  if r>14 or counts['states']+N>1000000 or counts['coefficient_rows']+N>1000000 or counts['signed_subset_domain']+subset_domain>30000000:
   assert next(x for x in actual if x.get('kind')=='unresolved' and x['cube']==cid)==dict(kind='unresolved',cube=cid,coefficient_range=[0,N],signed_subset_domain=subset_domain);counts['unresolved']+=1;continue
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
  vals=[[p['score']]+[int(t in p['selected']) for t in A] for p in state];coeff=[];signed_seen=unsigned_seen=0
  submitted_rows=[x for x in coefficient_rows if x[0]==cid];assert len(submitted_rows)==N
  for S in range(N):
   v=[0]*(1+len(A));U=S
   while True:
    sign=-1 if (S.bit_count()-U.bit_count())&1 else 1
    for a,x in enumerate(vals[U]):v[a]+=sign*x
    signed_seen+=1
    if U==0:break
    U=(U-1)&S
   assert submitted_rows[S]==[cid,S,*v];coeff.append(v)
  for X in range(N):
   rebuilt=[0]*(1+len(A));U=X
   while True:
    for a,x in enumerate(coeff[U]):rebuilt[a]+=x
    unsigned_seen+=1
    if U==0:break
    U=(U-1)&X
   assert rebuilt==vals[X]
  assert signed_seen==unsigned_seen==3**r
  negatives=[];centerneg=[];cancel=[];hs={};hc={}
  for S,v in enumerate(coeff):
   degree=S.bit_count();cost=state[0]['cost'] if not S else (state[S]['cost']-state[0]['cost']) if degree==1 else 0;assert v[0]==sum(v[1:])-cost
   key=str(degree)+':'+('negative' if v[0]<0 else 'positive' if v[0]>0 else 'zero');hs[key]=hs.get(key,0)+1
   for z in v[1:]:key=str(degree)+':'+('negative' if z<0 else 'positive' if z>0 else 'zero');hc[key]=hc.get(key,0)+1
   if degree>1:
    if v[0]<0:negatives.append(S)
    ix=[a for a,z in enumerate(v[1:]) if z<0]
    if ix:centerneg.append([S,ix])
    if ix and v[0]>=0:cancel.append(S)
  def negative_example(S,subject):
   U=S;terms=[]
   while True:
    terms.append(dict(sign=1 if (S.bit_count()-U.bit_count())%2==0 else -1,point=state[U]))
    if U==0:break
    U=(U-1)&S
   terms.sort(key=lambda t:t['point']['mask']);return dict(mask=S,subject=subject,coefficient=coeff[S][0 if subject=='score' else A.index(subject)+1],terms=terms)
  examples=[]
  if negatives:examples.append(negative_example(negatives[0],'score'))
  if centerneg:examples.append(negative_example(centerneg[0][0],A[centerneg[0][1][0]]))
  prior=next(x for x in cm if isinstance(x,dict) and x.get('kind')=='cube_result' and x['cube']==cid);assert prior['supermodular'] and prior['orders']==ways[-1]
  result=next(x for x in actual if x.get('kind')=='cube_result' and x['cube']==cid);path=result['nondecreasing_path'];assert path[0]==state[0] and path[-1]==state[-1] and len(path)==r+1
  for a,b in zip(path,path[1:]):assert a==state[a['mask']] and b==state[b['mask']] and a['mask']&b['mask']==a['mask'] and (a['mask']^b['mask']).bit_count()==1 and b['score']>=a['score']
  expect=dict(kind='cube_result',cube=cid,tid=tid,raw_case_indices=cube['raw_case_indices'],support=r,named_centers=A,changed_components=B,coefficient_rows=N,signed_subset_domain=3**r,score_degree_sign=hs,center_degree_sign=hc,negative_higher_score_masks=negatives,negative_higher_center_entries=centerneg,cancelled_center_masks=cancel,physical_negative_examples=examples,nonnegative_higher_criterion=len(negatives)==0,prior_supermodular=True,full_reachable=True,orders=ways[-1],dp_counts=ways,nondecreasing_path=path);assert result==expect
  outcomes.append({k:v for k,v in expect.items() if k not in ('kind','dp_counts','nondecreasing_path','physical_negative_examples','negative_higher_center_entries','negative_higher_score_masks','cancelled_center_masks')});emit(dict(kind='checked_cube',**outcomes[-1]))
  counts['cubes']+=1;counts['actions']+=r;counts['states']+=N;counts['coefficient_rows']+=N;counts['signed_subset_domain']+=signed_seen;counts['positive_interaction_cubes']+=len(negatives)==0;counts['negative_higher_score_coefficients']+=len(negatives);counts['negative_higher_center_coefficients']+=sum(len(x[1]) for x in centerneg);counts['center_cancellation_masks']+=len(cancel)
 control=[X.bit_count()*(X.bit_count()-1)//2-int(X==7) for X in range(8)];c=[]
 for S in range(8):c.append(sum((-1 if (S.bit_count()-U.bit_count())%2 else 1)*control[U] for U in range(8) if U&S==U))
 squares=[control[X|1<<j|1<<k]-control[X|1<<j]-control[X|1<<k]+control[X] for j in range(3) for k in range(j+1,3) for X in range(8) if X&(1<<j)==0 and X&(1<<k)==0];assert c[-1]==-1 and all(x>=0 for x in squares) and all(control[X|1<<j]>=control[X] for j in range(3) for X in range(8) if X&(1<<j)==0)
 legal=0
 for word in itertools.permutations(range(3)):
  X=0;ok=True
  for j in word:
   if control[X|1<<j]<control[X]:ok=False
   X|=1<<j
  legal+=ok
 assert legal==6 and next(x for x in actual if x['kind']=='abstract_nonnecessity')==dict(kind='abstract_nonnecessity',scores=control,coefficients=c,mixed_squares=squares,positive_guards=True,full_orders=6,physical_host_claim=False)
 summary=dict(kind='summary',**counts,outcomes=outcomes,dp_states=counts['states'],optional_square_tests=0,optional_family_pair_tests=0,optional_permutations=0,geometry='Inherited;not rerun',fresh_full_host_minima=False,host_wide_compatibility_threshold_open=True,universal_weighted_bound=False,assignments_complete=False);assert next(x for x in actual if x['kind']=='summary')==summary
 assert len(records)==42+counts['coefficient_rows']+counts['cubes']+counts['unresolved']+2
 assert counts['states']<=1000000 and counts['coefficient_rows']<=1000000 and counts['signed_subset_domain']<=30000000
 emit(dict(**summary,method='Independent whole-point covers,direct signed coefficients and unsigned inversions,predecessor DP',direct_signed_terms_executed=counts['signed_subset_domain'],unsigned_inversion_terms_executed=counts['signed_subset_domain']))
if __name__=='__main__':run('scripts/verify_rs0003_mobius.py',main,{'scripts/construct_rs0003_mobius.py':'7ab19d2e3ecba0108576c95eb538b7920e684923149a27b131625bded7b65a0f','audits/phase28-rs0003-mobius/certificates.jsonl':'ecfe024742c90c8306214b5526a45a8c3790d005317ec7bc67f3e059de3a031c'},'independent')
