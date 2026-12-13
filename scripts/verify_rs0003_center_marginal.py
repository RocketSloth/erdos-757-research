"""Independent whole-cover mixed differences and minimal-context verification."""
from pathlib import Path
import json,sys,itertools
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_center_marginal_io import run
R=Path(__file__).resolve().parents[1]
def read(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
def emit(x):print(json.dumps(x,sort_keys=True,separators=(',',':')))
def main():
 source=read('audits/phase28-rs0003-large-factor-lift/certificates.jsonl');objects=[x for x in source if isinstance(x,dict)];oldstates=[x for x in source if isinstance(x,list)];ps=read('audits/phase28-rs0003-paid-support/certificates.jsonl');actual=read('audits/phase28-rs0003-center-marginal/certificates.jsonl');ar=read('audits/phase28-rs0003-all-action-readiness/certificates.jsonl')
 mappings=[x for x in objects if x.get('kind')=='raw_case'];assert len(mappings)==42 and [x['case_index'] for x in mappings]==list(range(42))
 assert [x for x in actual if x['kind']=='source_mapping']==[dict(kind='source_mapping',raw_mapping=x) for x in mappings]
 headers=[x for x in objects if x.get('kind')=='cube'];assert [x['cube'] for x in headers]==list(range(42))
 counts=dict(cubes=0,actions=0,states=0,truths=0,squares=0,negative_squares=0,supermodular_cubes=0,minimal_groups=0,constant_true_guards=0,constant_false_guards=0,prime_candidates=0,dnf_term_tests=0,unresolved=0);outcomes=[]
 for cube in headers:
  cid=cube['cube'];tid=cube['tid'];m=next(x for x in ps if x.get('kind')=='model' and x['tid']==tid);C=sorted([x for x in ps if x.get('kind')=='component_profiles' and x['tid']==tid],key=lambda x:x['index']);p0=cube['source_choices'];pt=cube['target_choices'];B=[j for j in range(len(C)) if p0[j]!=pt[j]];assert B==cube['changed_components'];r=len(B);N=2**r;nt=r*N//2;nu=r*(r-1)*N//8
  if r>14 or counts['states']+N>1000000 or counts['truths']+nt>20000000 or counts['squares']+nu>10000000 or counts['prime_candidates']+nt>2000000:
   assert next(x for x in actual if x.get('kind')=='unresolved' and x['cube']==cid)==dict(kind='unresolved',cube=cid,state_range=[0,N],truths=nt,squares=nu);counts['unresolved']+=1;continue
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
  badcube=squares=failed_pairs=0;hist={}
  for j in range(r):
   for k in range(j+1,r):
    contexts=[X for X in range(N) if X&(1<<j)==0 and X&(1<<k)==0];values=[];negative=[];example=None
    for X in contexts:
     four=[X,X|(1<<j),X|(1<<k),X|(1<<j)|(1<<k)];a,b,c,d=(state[u] for u in four);mixed=d['score']-b['score']-c['score']+a['score'];vector=[int(t in d['selected'])-int(t in b['selected'])-int(t in c['selected'])+int(t in a['selected']) for t in A];assert mixed==sum(vector)
     values.append(mixed);squares+=1;hist[str(mixed)]=hist.get(str(mixed),0)+1
     if mixed<0:
      reach=sum((ways[u]>0)<<z for z,u in enumerate(four));negative.append([X,mixed,vector,reach])
      if example is None:example=dict(negative_index=0,context=X,contributions=vector,reachable_mask=reach,sides=[transition(four[0],four[1]),transition(four[0],four[2]),transition(four[1],four[3]),transition(four[2],four[3])])
    badcube+=len(negative);failed_pairs+=len(negative)>0;expect=dict(kind='square_pair',cube=cid,local_actions=[j,k],components=[B[j],B[k]],contexts='numeric masks with both local actions absent',mixed_values=values,negative_squares=negative,physical_example=example)
    assert next(x for x in actual if x.get('kind')=='square_pair' and x['cube']==cid and x['local_actions']==[j,k])==expect
  assert squares==r*(r-1)*N//8
  groups=consttrue=constfalse=dnftests=0
  for j in range(r):
   contexts=[X for X in range(N) if X&(1<<j)==0];truth={X:state[X|1<<j]['score']>=state[X]['score'] for X in contexts};prior=next(x for x in ar if x.get('kind')=='action_guard' and x['cube']==cid and x['local_action']==j);assert [truth[X] for X in contexts]==prior['truth'] and prior['violations']==[]
   # Minima independently found by accumulated smaller true sets,not the producer's one-bit deletion test.
   minima=[]
   for X in sorted(contexts,key=lambda X:(X.bit_count(),X)):
    if truth[X] and not any(M&X==M for M in minima):minima.append(X)
   minima.sort()
   for X in contexts:
    ready=False
    for M in minima:
     dnftests+=1
     if M&X==M:ready=True;break
    assert ready==truth[X]
   labels=[[B[k] for k in range(r) if M&(1<<k)] for M in minima];expect=dict(kind='guard_primes',cube=cid,local_action=j,component=B[j],minimal_masks=minima,minimal_components=labels,constant_true=minima==[0],constant_false=len(minima)==0,truths=len(contexts),true_contexts=sum(truth.values()),prime_candidates=len(contexts))
   assert next(x for x in actual if x.get('kind')=='guard_primes' and x['cube']==cid and x['local_action']==j)==expect;groups+=len(minima);consttrue+=minima==[0];constfalse+=len(minima)==0
  result=next(x for x in actual if x.get('kind')=='cube_result' and x['cube']==cid);path=result['nondecreasing_path'];assert path[0]==state[0] and path[-1]==state[-1] and len(path)==r+1
  for a,b in zip(path,path[1:]):assert a==state[a['mask']] and b==state[b['mask']] and a['mask']&b['mask']==a['mask'] and (a['mask']^b['mask']).bit_count()==1 and b['score']>=a['score']
  expect=dict(kind='cube_result',cube=cid,tid=tid,raw_case_indices=cube['raw_case_indices'],support=r,squares=squares,mixed_histogram=hist,negative_squares=badcube,failed_component_pairs=failed_pairs,supermodular=badcube==0,all_guards_upward=True,full_reachable=True,orders=ways[-1],minimal_groups=groups,constant_true_guards=consttrue,constant_false_guards=constfalse,prime_candidates=nt,dnf_term_tests=dnftests,dp_counts=ways,nondecreasing_path=path);assert result==expect
  outcomes.append({k:v for k,v in expect.items() if k not in ('kind','dp_counts','nondecreasing_path')});emit(dict(kind='checked_cube',**outcomes[-1]))
  counts['cubes']+=1;counts['actions']+=r;counts['states']+=N;counts['truths']+=nt;counts['squares']+=squares;counts['negative_squares']+=badcube;counts['supermodular_cubes']+=badcube==0;counts['minimal_groups']+=groups;counts['constant_true_guards']+=consttrue;counts['constant_false_guards']+=constfalse;counts['prime_candidates']+=nt;counts['dnf_term_tests']+=dnftests
 score=[0,1,1,1];guards=[[score[X|1<<j]>=score[X] for X in range(4) if not X&(1<<j)] for j in range(2)];legal=[]
 for word in itertools.permutations(range(2)):
  X=0;ok=True
  for j in word:
   if score[X|1<<j]<score[X]:ok=False
   X|=1<<j
  if ok:legal.append(word)
 assert len(legal)==2 and guards==[[True,True],[True,True]] and score[3]-score[1]-score[2]+score[0]==-1
 assert next(x for x in actual if x['kind']=='abstract_positive_not_supermodular')==dict(kind='abstract_positive_not_supermodular',scores=score,guards=guards,mixed_difference=-1,full_orders=2,physical_host_claim=False)
 summary=dict(kind='summary',**counts,outcomes=outcomes,dp_states=counts['states'],optional_family_pair_tests=0,optional_permutations=0,geometry='Inherited;not rerun',fresh_full_host_minima=False,host_wide_compatibility_threshold_open=True,universal_weighted_bound=False,assignments_complete=False);assert next(x for x in actual if x['kind']=='summary')==summary
 assert len(actual)==42+sum(x['support']*(x['support']-1)//2+x['support']+1 for x in outcomes)+counts['unresolved']+2
 assert counts['states']<=1000000 and counts['squares']<=10000000 and counts['truths']<=20000000 and counts['prime_candidates']<=2000000
 emit(dict(**summary,method='Independent whole-point covers,predecessor DP,per-center squares and increasing-cardinality minimal contexts'))
if __name__=='__main__':run('scripts/verify_rs0003_center_marginal.py',main,{'scripts/construct_rs0003_center_marginal.py':'420f85f5d2a2c93894129665f2084479669e96df3e73ed4cf630053ebcfee6b1','audits/phase28-rs0003-center-marginal/certificates.jsonl':'6c6a975dfc170a26c86699ceb083b49233ddc7ce32d5b077abda89f7dc7ce4f1'},'independent')
