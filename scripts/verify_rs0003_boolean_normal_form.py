"""Independent signed Boolean controls,generated forms and whole-cover truth classification."""
from pathlib import Path
import json,sys,itertools
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_boolean_normal_form_io import run
R=Path(__file__).resolve().parents[1]
def read(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
def emit(x):print(json.dumps(x,sort_keys=True,separators=(',',':')))
import math
def predicate(f,X):
 kind=f['kind'];L=f['loss_mask'];M=f['extra'];active=(L&X).bit_count()
 if kind=='zero':return False
 if kind=='one':return True
 if kind=='gain':return f['gain']&X==f['gain']
 if kind=='one_loss':return active==0 or (M is not None and M&X==M)
 if kind=='two_loss_equality':return active in (0,2)
 if kind=='two_loss_base':return active==0 or (M is not None and M&X==M)
 assert kind=='three_loss_equality';return active in (0,3)
def generated_forms(n):
 N=1<<n;forms={}
 def add(kind,L=0,extra=None,gain=None):
  f=dict(kind=kind,loss_mask=L,extra=extra,gain=gain);table=sum(1<<X for X in range(N) if predicate(f,X));assert table not in forms,(n,table,f);forms[table]=f
 add('zero');add('one')
 for S in range(1,N):add('gain',gain=S)
 for j in range(n):
  L=1<<j;add('one_loss',L)
  for S in range(N):
   if S.bit_count()>=2 and S&L:add('one_loss',L,S)
 for j,k in itertools.combinations(range(n),2):
  L=(1<<j)|(1<<k);add('two_loss_equality',L);add('two_loss_base',L)
  for S in range(N):
   if S.bit_count()>=2 and S!=L and S&L:add('two_loss_base',L,S)
 for ix in itertools.combinations(range(n),3):add('three_loss_equality',sum(1<<j for j in ix))
 return forms
def controls(objects,rejected_rows):
 accepted={(x['dimension'],x['table']):x for x in objects if x['kind']=='accepted_control'};reject={(x[0],x[1]):x for x in rejected_rows};assert len(accepted)+len(reject)==65814 and len(reject)==len(rejected_rows)
 yesall=noall=state_values=signed_seen=instances=0;by=[]
 for n in range(5):
  forms=generated_forms(n);N=1<<n;yes=no=0;instances+=len(forms)
  for table in range(1<<N):
   values=[int(bool(table&(1<<X))) for X in range(N)];c=[]
   for S in range(N):
    total=0;U=S
    while True:
     total+=(-1 if (S.bit_count()-U.bit_count())%2 else 1)*values[U];signed_seen+=1
     if U==0:break
     U=(U-1)&S
    c.append(total)
   bad=[S for S in range(N) if S.bit_count()>1 and c[S]<0]
   if bad:
    assert (n,table) not in accepted and table not in forms and reject[n,table]==[n,table,bad[0],c[bad[0]]];no+=1
   else:
    assert (n,table) not in reject and table in forms and accepted[n,table]==dict(kind='accepted_control',dimension=n,table=table,form=forms[table]);yes+=1
    assert [predicate(forms[table],X) for X in range(N)]==[bool(x) for x in values]
   state_values+=N
  expected=(2 if n==0 else 4) if n<2 else 2**n+1+n*2**(n-1)+math.comb(n,2)*(3*2**(n-2)-1)+math.comb(n,3)
  assert yes==len(forms)==expected and next(x for x in objects if x['kind']=='control_census' and x['dimension']==n)==dict(kind='control_census',dimension=n,candidates=1<<N,accepted=yes,rejected=no,proved_count=expected);yesall+=yes;noall+=no;by.append(yes)
 assert signed_seen<=12000000 and instances<=1000000
 return dict(candidate_tables=yesall+noall,accepted=yesall,rejected=noall,function_state_values=state_values,independent_signed_subset_domain=signed_seen,normal_form_instances=instances,accepted_by_dimension=by),signed_seen
def infer_truth_form(truth,r):
 c=truth[0];L=sum(1<<j for j in range(r) if c and not truth[1<<j]);f=dict(kind=None,loss_mask=L,extra=None,gain=None)
 def intersection(xs):
  if not xs:return None
  M=(1<<r)-1
  for X in xs:M&=X
  return M
 if not c:
  M=intersection([X for X,t in enumerate(truth) if t]);f['kind']='zero' if M is None else 'gain';f['gain']=M
 elif L==0:f['kind']='one'
 elif L.bit_count()==1:f['kind']='one_loss';f['extra']=intersection([X for X,t in enumerate(truth) if t and X&L])
 elif L.bit_count()==2:
  if truth[L]:f['kind']='two_loss_equality'
  else:f['kind']='two_loss_base';f['extra']=intersection([X for X,t in enumerate(truth) if t and X&L])
 else:assert L.bit_count()==3;f['kind']='three_loss_equality'
 assert all(predicate(f,X)==t for X,t in enumerate(truth));return f

def main():
 source=read('audits/phase28-rs0003-large-factor-lift/certificates.jsonl');objects=[x for x in source if isinstance(x,dict)];oldstates=[x for x in source if isinstance(x,list)];ps=read('audits/phase28-rs0003-paid-support/certificates.jsonl');records=read('audits/phase28-rs0003-boolean-normal-form/certificates.jsonl');actual=[x for x in records if isinstance(x,dict)];rejected_rows=[x for x in records if isinstance(x,list)];mb=read('audits/phase28-rs0003-mobius/certificates.jsonl')
 control_stats,direct_control_terms=controls(actual,rejected_rows)
 mappings=[x for x in objects if x.get('kind')=='raw_case'];assert len(mappings)==42 and [x['case_index'] for x in mappings]==list(range(42))
 assert [x for x in actual if x['kind']=='source_mapping']==[dict(kind='source_mapping',raw_mapping=x) for x in mappings]
 headers=[x for x in objects if x.get('kind')=='cube'];assert [x['cube'] for x in headers]==list(range(42))
 counts=dict(cubes=0,actions=0,states=0,center_functions=0,center_truths=0,pair_truths=0,unresolved=0);outcomes=[];form_hist={}
 for cube in headers:
  cid=cube['cube'];tid=cube['tid'];m=next(x for x in ps if x.get('kind')=='model' and x['tid']==tid);C=sorted([x for x in ps if x.get('kind')=='component_profiles' and x['tid']==tid],key=lambda x:x['index']);p0=cube['source_choices'];pt=cube['target_choices'];B=[j for j in range(len(C)) if p0[j]!=pt[j]];assert B==cube['changed_components'];r=len(B);N=2**r;center_domain=N*len(cube['named'])
  if r>14 or counts['states']+N>1000000 or counts['center_truths']+center_domain>2000000:
   assert next(x for x in actual if x.get('kind')=='unresolved' and x['cube']==cid)==dict(kind='unresolved',cube=cid,state_range=[0,N],center_truths=center_domain);counts['unresolved']+=1;continue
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
  mbrows=[x for x in mb if isinstance(x,list) and x[0]==cid];assert len(mbrows)==N;cube_hist={}
  for a,t in enumerate(A):
   truth=[t in p['selected'] for p in state];f=infer_truth_form(truth,r);c=[x[3+a] for x in mbrows];assert c[0]==int(truth[0]);assert f['loss_mask']==sum(1<<j for j in range(r) if c[1<<j]==-1);higher=[[S,z] for S,z in enumerate(c) if S.bit_count()>1 and z];assert all(z>=0 for S,z in higher)
   sig=[]
   for q in range(3):
    pair=demands[3*a+q]['pair'];p=set(pair);fixed=any(p&set(C[j]['profiles'][p0[j]]['cover']) for j in range(len(C)) if j not in B);switches=[[j,bool(p&set(C[j]['profiles'][p0[j]]['cover'])),bool(p&set(C[j]['profiles'][pt[j]]['cover']))] for j in B];sig.append(dict(pair=pair,fixed_hit=fixed,switches=switches))
    for X in range(N):
     hit=fixed or any(row[2] if X&(1<<i) else row[1] for i,row in enumerate(switches));assert hit==bool(state[X]['pair_hit_mask']&(1<<(3*a+q)))
   def labels(M):return None if M is None else [B[j] for j in range(r) if M&(1<<j)]
   expected=dict(kind='physical_center',cube=cid,tid=tid,center=t,constant=c[0],form=f,loss_components=labels(f['loss_mask']),gain_components=labels(f['gain']),extra_components=labels(f['extra']),positive_higher_terms=higher,pair_signatures=sig,truth=truth)
   assert next(x for x in actual if x['kind']=='physical_center' and x['cube']==cid and x['center']==t)==expected;cube_hist[f['kind']]=cube_hist.get(f['kind'],0)+1;form_hist[f['kind']]=form_hist.get(f['kind'],0)+1
  result=next(x for x in actual if x['kind']=='cube_result' and x['cube']==cid);path=result['nondecreasing_path'];assert path[0]==state[0] and path[-1]==state[-1] and len(path)==r+1
  for a,b in zip(path,path[1:]):assert a==state[a['mask']] and b==state[b['mask']] and a['mask']&b['mask']==a['mask'] and (a['mask']^b['mask']).bit_count()==1 and b['score']>=a['score']
  expect=dict(kind='cube_result',cube=cid,tid=tid,raw_case_indices=cube['raw_case_indices'],support=r,named_centers=A,changed_components=B,center_functions=len(A),center_truths=N*len(A),pair_truths=3*N*len(A),form_histogram=cube_hist,full_reachable=True,orders=ways[-1],dp_counts=ways,nondecreasing_path=path);assert result==expect
  outcomes.append({k:v for k,v in expect.items() if k not in ('kind','dp_counts','nondecreasing_path')});emit(dict(kind='checked_cube',**outcomes[-1]));counts['cubes']+=1;counts['actions']+=r;counts['states']+=N;counts['center_functions']+=len(A);counts['center_truths']+=N*len(A);counts['pair_truths']+=3*N*len(A)
 summary=dict(kind='summary',**counts,controls=control_stats,form_histogram=form_hist,outcomes=outcomes,dp_states=counts['states'],physical_coefficients='Inherited pinned complete MB tables;not retransformed',geometry='Inherited;not rerun',fresh_full_host_minima=False,host_wide_compatibility_threshold_open=True,universal_weighted_bound=False,assignments_complete=False);assert next(x for x in actual if x['kind']=='summary')==summary
 assert len(records)==control_stats['candidate_tables']+5+42+counts['center_functions']+counts['cubes']+counts['unresolved']+1
 assert counts['states']<=1000000 and counts['center_truths']<=2000000
 emit(dict(**summary,method='Independent signed control coefficients,generated Boolean forms,whole-cover truth inference and predecessor DP',direct_control_terms_executed=direct_control_terms))
if __name__=='__main__':run('scripts/verify_rs0003_boolean_normal_form.py',main,{'scripts/construct_rs0003_boolean_normal_form.py':'e16a9f212cbba728b28a88a3364243b6ea61b3b7a23be8a28aa1937543972df6','audits/phase28-rs0003-boolean-normal-form/certificates.jsonl':'dcb8ce6c99c531bbf54108e289f788444ca6912eb208c149aea92e3cbd3b5101'},'independent')
