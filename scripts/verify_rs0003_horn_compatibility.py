"""Independent truth-derived unary relations and exhaustive whole-cover minimum costs."""
from pathlib import Path
import json,sys,itertools
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_horn_compatibility_io import run
R=Path(__file__).resolve().parents[1]
def read(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
def emit(x):print(json.dumps(x,sort_keys=True,separators=(',',':')))
from collections import deque
JKEYS=('forced','forbidden','implications','false_centers','closure','trace','feasible','unsat')
def holds(c,X):return not c['false'] and all(X&(1<<j) for j in c['forced']) and all(X&(1<<j)==0 for j in c['forbidden']) and all(X&(1<<j)==0 or X&(1<<k) for j,k in c['implications'])
def valid(c,r):
 assert set(c)=={'forced','forbidden','implications','false'} and isinstance(c['false'],bool)
 for name in ('forced','forbidden'):assert c[name]==sorted(set(c[name])) and all(0<=j<r for j in c[name])
 assert c['implications']==sorted([list(x) for x in set(tuple(e) for e in c['implications'])]) and all(len(e)==2 and 0<=e[0]<r and 0<=e[1]<r and e[0]!=e[1] for e in c['implications'])
def inferred_constraints(truth,r):
 models=[X for X,t in enumerate(truth) if t];full=(1<<r)-1
 if not models:return dict(forced=[],forbidden=[],implications=[],false=True)
 forced=full;union=0
 for X in models:forced&=X;union|=X
 forbid=full^union;edges=[]
 for j in range(r):
  if forbid&(1<<j):continue
  common=full
  for X in models:
   if X&(1<<j):common&=X
  edges.extend([j,k] for k in range(r) if k!=j and common&(1<<k) and forced&(1<<k)==0)
 result=dict(forced=[j for j in range(r) if forced&(1<<j)],forbidden=[j for j in range(r) if forbid&(1<<j)],implications=edges,false=False);assert all(holds(result,X)==t for X,t in enumerate(truth));return result
def audit_joint(joint,pairs):
 force=sorted([j,t] for t,c in pairs for j in c['forced']);forbid=sorted([j,t] for t,c in pairs for j in c['forbidden']);edges=sorted([j,k,t] for t,c in pairs for j,k in c['implications']);false=sorted(t for t,c in pairs if c['false']);seen={j for j,t in force};q=deque(sorted(seen));adj={}
 for j,k,t in edges:adj.setdefault(j,[]).append(k)
 while q:
  j=q.popleft()
  for k in adj.get(j,[]):
   if k not in seen:seen.add(k);q.append(k)
 X=sum(1<<j for j in seen);bad=[(j,t) for j,t in forbid if j in seen];unsat=dict(kind='false_center',center=false[0]) if false else dict(kind='forbidden_action',action=bad[0][0],center=bad[0][1]) if bad else None
 assert joint['forced']==force and joint['forbidden']==forbid and joint['implications']==edges and joint['false_centers']==false and joint['closure']==X and joint['feasible']==(unsat is None) and joint['unsat']==unsat
 previous=0
 for step in joint['trace']:
  j=step[0];assert previous&(1<<j)==0
  if len(step)==3:assert step[1]=='forced' and [j,step[2]] in force
  else:assert len(step)==4 and step[1]=='edge' and previous&(1<<step[2]) and [step[2],j,step[3]] in edges
  previous|=1<<j
 assert previous==X
 return X
def controls(actual,nf):
 forms=[x for x in nf if isinstance(x,dict) and x.get('kind')=='accepted_control'];assert len(forms)==173;assignments=sat=unsat=0
 for f in forms:
  n=f['dimension'];N=1<<n;truth=[bool(f['table']&(1<<X)) for X in range(N)];inferred=inferred_constraints(truth,n);x=next(x for x in actual if x['kind']=='translated_control' and x['dimension']==n and x['table']==f['table']);c=x['constraints'];valid(c,n);assert x['form']==f['form'] and x['weights']==[1+j%2 for j in range(n)];assert all(holds(c,X)==truth[X]==holds(inferred,X) for X in range(N));X=audit_joint(x['joint'],[(0,c)]);models=[Y for Y,t in enumerate(truth) if t];cost=lambda Y:sum(x['weights'][j] for j in range(n) if Y&(1<<j));minimum=min((cost(Y) for Y in models),default=None);assert x['minimum_cost']==minimum and x['joint']['feasible']==bool(models)
  if models:
   intersection=N-1
   for Y in models:intersection&=Y
   assert intersection==X and cost(X)==minimum;sat+=1
  else:unsat+=1
  assignments+=N
 neg=next(x for x in actual if x['kind']=='negative_cost_control');assert neg==dict(kind='negative_cost_control',dimension=1,constraints=dict(forced=[],forbidden=[],implications=[],false=False),delta=[-1],least_model=0,least_cost=0,optimum_model=1,optimum_cost=-1,physical_host_claim=False);assert holds(neg['constraints'],0) and holds(neg['constraints'],1) and min((-int(bool(Y&1)),Y) for Y in range(2))==(-1,1)
 return dict(forms=len(forms),assignments=assignments,feasible_forms=sat,infeasible_forms=unsat,negative_cost_counterexample=True)

def main():
 source=read('audits/phase28-rs0003-large-factor-lift/certificates.jsonl');objects=[x for x in source if isinstance(x,dict)];oldstates=[x for x in source if isinstance(x,list)];ps=read('audits/phase28-rs0003-paid-support/certificates.jsonl');records=read('audits/phase28-rs0003-horn-compatibility/certificates.jsonl');actual=[x for x in records if isinstance(x,dict)];nf=read('audits/phase28-rs0003-boolean-normal-form/certificates.jsonl')
 control_stats=controls(actual,nf)
 mappings=[x for x in objects if x.get('kind')=='raw_case'];assert len(mappings)==42 and [x['case_index'] for x in mappings]==list(range(42))
 assert [x for x in actual if x['kind']=='source_mapping']==[dict(kind='source_mapping',raw_mapping=x) for x in mappings]
 headers=[x for x in objects if x.get('kind')=='cube'];assert [x['cube'] for x in headers]==list(range(42))
 counts=dict(cubes=0,actions=0,states=0,center_constraints=0,center_subsets=0,feasible_subsets=0,infeasible_subsets=0,independent_state_subset_domain=0,unresolved=0);outcomes=[]
 for cube in headers:
  cid=cube['cube'];tid=cube['tid'];m=next(x for x in ps if x.get('kind')=='model' and x['tid']==tid);C=sorted([x for x in ps if x.get('kind')=='component_profiles' and x['tid']==tid],key=lambda x:x['index']);p0=cube['source_choices'];pt=cube['target_choices'];B=[j for j in range(len(C)) if p0[j]!=pt[j]];assert B==cube['changed_components'];r=len(B);N=2**r;subset_count=1<<len(cube['named']);subset_domain=N*subset_count
  if r>14 or counts['states']+N>1000000 or counts['center_subsets']+subset_count>20000 or counts['independent_state_subset_domain']+subset_domain>40000000:
   assert next(x for x in actual if x.get('kind')=='unresolved' and x['cube']==cid)==dict(kind='unresolved',cube=cid,state_range=[0,N],center_subset_range=[0,subset_count]);counts['unresolved']+=1;continue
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
  centers=[next(x for x in nf if isinstance(x,dict) and x.get('kind')=='physical_center' and x['cube']==cid and x['center']==t) for t in A];compiled=[]
  for a,t in enumerate(A):
   item=next(x for x in actual if x['kind']=='center_constraints' and x['cube']==cid and x['center']==t);assert item['tid']==tid and item['form']==centers[a]['form'];c=item['constraints'];valid(c,r);truth=[t in p['selected'] for p in state];inferred=inferred_constraints(truth,r);assert all(holds(c,X)==truth[X]==holds(inferred,X) for X in range(N));compiled.append(c);emit(dict(kind='checked_center',cube=cid,center=t,inferred_unary_constraints=inferred))
  base=state[0]['cost'];deltas=[state[1<<j]['cost']-base for j in range(r)];assert all(d>=0 for d in deltas) and all(p['cost']==base+sum(deltas[j] for j in range(r) if p['mask']&(1<<j)) for p in state);minima=[];sat=0;tested=0;selected_masks=[sum(1<<A.index(t) for t in p['selected']) for p in state];cases={x['selection']:x for x in actual if x['kind']=='selected_case' and x['cube']==cid};assert len(cases)==1<<len(A)
  def primal(X,S):
   p=state[X];selected=[t for a,t in enumerate(A) if S&(1<<a)];full=sorted(set(p['residual_cover'])|(set(m['T'])-set(selected)));assert set(selected)<=set(p['selected']) and len(full)==m['baseline']+len(m['T'])-len(selected)+p['cost'] and all(set(full)&e for e in edges)
   return dict(mask=X,selected_centers=selected,actual_recovered=p['selected'],cost=p['cost'],selected_credit=S.bit_count()-p['cost'],actual_credit=p['score'],residual_cover=p['residual_cover'],selected_full_cover=full,all_recovered_full_cover=p['full_cover'])
  for S in range(1<<len(A)):
   record=cases[S];selected=[t for a,t in enumerate(A) if S&(1<<a)];assert record['selected']==selected;joint={k:record[k] for k in JKEYS};X=audit_joint(joint,[(t,compiled[a]) for a,t in enumerate(A) if S&(1<<a)]);best=None;intersection=N-1;feasible_count=cost_count=0
   for Y,p in enumerate(state):
    tested+=1
    recovered=selected_masks[Y]
    if S&recovered!=S:continue
    feasible_count+=1;intersection&=Y;c=p['cost']
    if best is None or c<best:best=c;cost_count=1
    elif c==best:cost_count+=1
   assert joint['feasible']==(best is not None) and record['minimum_cost']==best
   if best is not None:
    assert X==intersection and state[X]['cost']==best and record['witness']==primal(X,S);sat+=1
   else:assert record['witness'] is None and record['unsat'] is not None
   minima.append(best);emit(dict(kind='checked_selection',cube=cid,selection=S,minimum_cost=best,feasible_states=feasible_count,minimum_cost_states=cost_count,least_model=intersection if feasible_count else None))
  assert tested==N*(1<<len(A));best=max(S.bit_count()-c for S,c in enumerate(minima) if c is not None);bestS=[S for S,c in enumerate(minima) if c is not None and S.bit_count()-c==best];state_best=max(p['score'] for p in state);attainers=[X for X,p in enumerate(state) if p['score']==state_best];assert best==state_best
  result=next(x for x in actual if x['kind']=='cube_result' and x['cube']==cid);path=result['nondecreasing_path'];assert path[0]==state[0] and path[-1]==state[-1] and len(path)==r+1
  for a,b in zip(path,path[1:]):assert a==state[a['mask']] and b==state[b['mask']] and a['mask']&b['mask']==a['mask'] and (a['mask']^b['mask']).bit_count()==1 and b['score']>=a['score']
  expect=dict(kind='cube_result',cube=cid,tid=tid,raw_case_indices=cube['raw_case_indices'],support=r,named_centers=A,changed_components=B,source_excess=base,action_deltas=deltas,center_subsets=1<<len(A),feasible_subsets=sat,infeasible_subsets=(1<<len(A))-sat,independent_state_subset_domain=tested,minimum_costs=minima,maximum_credit=best,best_selections=bestS,state_maximum_credit=state_best,state_attainers=attainers,target_credit=state[-1]['score'],target_is_maximum=state_best==state[-1]['score'],orders=ways[-1],dp_counts=ways,nondecreasing_path=path);assert result==expect
  outcomes.append({k:v for k,v in expect.items() if k not in ('kind','dp_counts','nondecreasing_path','minimum_costs','state_attainers')});emit(dict(kind='checked_cube',**outcomes[-1]));counts['cubes']+=1;counts['actions']+=r;counts['states']+=N;counts['center_constraints']+=len(A);counts['center_subsets']+=1<<len(A);counts['feasible_subsets']+=sat;counts['infeasible_subsets']+=(1<<len(A))-sat;counts['independent_state_subset_domain']+=tested
 summary=dict(kind='summary',**counts,controls=control_stats,outcomes=outcomes,dp_states=counts['states'],NF_classification='Inherited pinned complete normal forms;not rerun',geometry='Inherited;not rerun',fresh_full_host_minima=False,full_profile_optimum=False,host_wide_compatibility_threshold_open=True,universal_weighted_bound=False,assignments_complete=False);assert next(x for x in actual if x['kind']=='summary')==summary
 assert len(actual)==173+1+42+counts['center_constraints']+counts['center_subsets']+counts['cubes']+counts['unresolved']+1
 assert counts['states']<=1000000 and counts['center_subsets']<=20000 and counts['independent_state_subset_domain']<=40000000
 emit(dict(**summary,method='Independent truth-derived unary relations,whole-cover exhaustive subset minima/all-model intersections,queue trace audit',independent_state_subset_tests_executed=counts['independent_state_subset_domain']))
if __name__=='__main__':run('scripts/verify_rs0003_horn_compatibility.py',main,{'scripts/construct_rs0003_horn_compatibility.py':'e952d953ca14c1317b27393ac959e5e004d27edcef978cdca37663a320530b9a','audits/phase28-rs0003-horn-compatibility/certificates.jsonl':'3cf983ae24c666688857f5299483dbd97f0c9dcff15c736b04c427898bf5532a'},'independent')
