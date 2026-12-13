"""Independent exact cover lifts, whole-set cubes and predecessor order DP."""
from pathlib import Path
import json,sys,math
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_large_factor_lift_io import run
R=Path(__file__).resolve().parents[1]
def emit(x):print(json.dumps(x,sort_keys=True,separators=(',',':')))
def read(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
def main():
    inp=json.loads((R/'audits/phase28-rs0003-activation/next-large-factor-lift-inputs.json').read_bytes());ps=read('audits/phase28-rs0003-paid-support/certificates.jsonl');submitted=read('audits/phase28-rs0003-large-factor-lift/certificates.jsonl')
    objects=[x for x in submitted if isinstance(x,dict)];table_rows=[x for x in submitted if isinstance(x,list)];models={}
    for tid,B in [(10,383),(35,447)]:
        m=next(x for x in ps if x.get('kind')=='model' and x['tid']==tid);C=sorted([x for x in ps if x.get('kind')=='component_profiles' and x['tid']==tid],key=lambda c:c['index']);A=[a for i,a in enumerate(m['T']) if B&(1<<i)];D=[dict(center=a['center'],pair=z['pair']) for a in m['attachment_maps'] if a['center'] in A for z in a['incident']];E=[set(e) for e in m['residual_edges']]+[set(z['pair'])|{a['center']} for a in m['attachment_maps'] for z in a['incident']]
        models[tid]=(m,C,A,D,E)
    lookup={};cubes=[];failures=0
    for case in inp['raw_cases']:
        m,C,A,D,E=models[case['tid']];cover=set(case['target_residual_cover']);target=[];failed=[]
        for c in C:
            projection=cover&set(c['vertices']);valid=[p for p,x in enumerate(c['profiles']) if x['cost']==len(projection)-c['tau'] and set(x['support'])==projection&set(c['boundary']) and set(x['cover'])==projection]
            if not valid:failed.append(dict(component=c['index'],local_cover=sorted(projection),boundary_projection=sorted(projection&set(c['boundary']))));target.append(None)
            else:target.append(valid[0])
        if failed:
            failures+=1;expected=dict(kind='raw_case',case_index=case['case_index'],tid=case['tid'],source_number=case['source_number'],source_identities=case['source_identities'],target_selection_mask=case['target_selection_mask'],status='profile_lift_failed',failures=failed,cube=None)
        else:
            assert set().union(*(set(c['profiles'][target[j]]['cover']) for j,c in enumerate(C)))==cover
            key=(case['tid'],tuple(case['source_choices']),tuple(target))
            if key not in lookup:lookup[key]=len(cubes);cubes.append(dict(tid=case['tid'],source=case['source_choices'],target=target,raw_case_indices=[]))
            cid=lookup[key];cubes[cid]['raw_case_indices'].append(case['case_index'])
            expected=dict(kind='raw_case',case_index=case['case_index'],tid=case['tid'],source_number=case['source_number'],source_identities=case['source_identities'],target_selection_mask=case['target_selection_mask'],status='lifted',source_choices=case['source_choices'],target_choices=target,cube=cid)
        assert next(x for x in objects if x.get('kind')=='raw_case' and x['case_index']==case['case_index'])==expected
    states_total=edges_total=dp_total=audited=qualified=unresolved=negative_total=upbad_total=0;outcomes=[]
    for cid,cube in enumerate(cubes):
        tid=cube['tid'];m,C,A,D,E=models[tid];p0=cube['source'];pt=cube['target'];B=[j for j in range(len(C)) if p0[j]!=pt[j]];r=len(B);N=2**r;NE=r*N//2
        header=dict(kind='cube',cube=cid,tid=tid,raw_case_indices=cube['raw_case_indices'],source_choices=p0,target_choices=pt,changed_components=B,named=A,demands=D)
        cap=r>14 or states_total+N>1000000 or edges_total+NE>20000000 or dp_total+N>1000000
        actual=next(x for x in objects if x.get('kind')=='cube' and x['cube']==cid)
        if cap:
            assert actual==dict(**header,status='resource_unresolved',pending_state_range=[0,N],pending_edge_domain=[r,NE]);unresolved+=1;outcomes.append(dict(cube=cid,tid=tid,status='resource_unresolved',support=r));continue
        assert actual==dict(**header,status='audited')
        for j,c in enumerate(C):
            for p in {p0[j],pt[j]}:
                cv=set(c['profiles'][p]['cover']);assert len(cv)==c['tau']+c['profiles'][p]['cost'] and all(cv&set(e) for e in c['edges']) and cv<=set(c['vertices'])
        delta=[len(C[j]['profiles'][pt[j]]['cover'])-len(C[j]['profiles'][p0[j]]['cover']) for j in B];nonzero=[i for i,d in enumerate(delta) if d];onepaid=len(nonzero)==1 and delta[nonzero[0]]==1
        rows=[x for x in table_rows if x[0]==cid];assert len(rows)==N;data=[]
        for X in range(N):
            choices=list(p0)
            for i,j in enumerate(B):
                if X&(1<<i):choices[j]=pt[j]
            cv=set().union(*(set(c['profiles'][choices[j]]['cover']) for j,c in enumerate(C)));cost=sum(c['profiles'][choices[j]]['cost'] for j,c in enumerate(C))
            hits=[bool(cv&set(d['pair'])) for d in D];selected=[t for a,t in enumerate(A) if all(hits[3*a+i] for i in range(3))];sel=sum(1<<A.index(t) for t in selected);hm=sum(1<<d for d,h in enumerate(hits) if h);score=len(selected)-cost;full=cv|(set(m['T'])-set(selected))
            assert len(cv)==m['baseline']+cost and len(full)==m['baseline']+len(m['T'])-score and all(full&e for e in E)
            assert rows[X]==[cid,X,score,cost,sel,hm];data.append((score,cost,sel,hm,sum(1<<v for v in cv)));states_total+=1
        raw=[inp['raw_cases'][i] for i in cube['raw_case_indices']]
        assert all(data[0][0]==c['source_credit'] and data[0][1]==c['source_cost'] and data[-1][0]==c['inherited_target_credit'] and data[-1][1]==c['inherited_target_cost'] for c in raw)
        def witness(X):
            score,cost,sel,hm,cv=data[X];selected=[t for a,t in enumerate(A) if sel&(1<<a)];D0=[v for v in range(cv.bit_length()) if cv&(1<<v)];full=set(D0)|(set(m['T'])-set(selected))
            return dict(mask=X,score=score,cost=cost,selected=selected,residual_cover=D0,full_cover=sorted(full),pair_hit_mask=hm)
        ways=[0]*N;ways[0]=1
        for Y in range(1,N):ways[Y]=sum(ways[Y&~(1<<i)] for i in range(r) if Y&(1<<i) and data[Y][0]>=data[Y&~(1<<i)][0])
        freebad=[]
        for X in range(N):
            for i,j in enumerate(B):
                if X&(1<<i):continue
                Y=X|1<<i;diff=data[Y][0]-data[X][0];edges_total+=1
                if delta[i]==0 and diff<0:freebad.append([j,X,Y,diff,data[X][3]&~data[Y][3],data[Y][3]&~data[X][3],data[X][2]&~data[Y][2],data[Y][2]&~data[X][2]])
        negative_total+=len(freebad);dp_total+=N;examples=[];seen=set()
        for ix,e in enumerate(freebad):
            if e[0] not in seen:examples.append(dict(edge_index=ix,before=witness(e[1]),after=witness(e[2])));seen.add(e[0])
        pivot=None;readiness=[];violations=[];preps=[];position_count=None;full_ready=None;upward_example=None
        if onepaid:
            pi=nonzero[0];pivot=B[pi];free=[i for i in range(r) if i!=pi];FN=2**len(free)
            def expand(x):return sum(1<<i for z,i in enumerate(free) if x&(1<<z))
            readiness=[data[expand(x)|1<<pi][0]>=data[expand(x)][0] for x in range(FN)]
            for x in range(FN):
                if not readiness[x]:continue
                for z in range(len(free)):
                    if not x&(1<<z) and not readiness[x|1<<z]:
                        y=x|1<<z;violations.append([x,y,expand(x),expand(x)|1<<pi,expand(y),expand(y)|1<<pi])
            full_ready=readiness[-1]
            if not violations:preps=[[B[free[z]] for z in range(len(free)) if x&(1<<z)] for x in range(FN) if readiness[x] and not any(x&(1<<z) and readiness[x&~(1<<z)] for z in range(len(free)))]
            if not freebad and not violations:
                position_count=sum(math.factorial(x.bit_count())*math.factorial(len(free)-x.bit_count()) for x in range(FN) if readiness[x]);assert position_count==ways[-1]
            if violations:upward_example=dict(violation_index=0,enabled_before=witness(violations[0][2]),enabled_after=witness(violations[0][3]),disabled_before=witness(violations[0][4]),disabled_after=witness(violations[0][5]))
        upbad_total+=len(violations);fit=onepaid and not freebad and not violations;complete=fit and bool(full_ready);qualified+=complete
        actual=next(x for x in objects if x.get('kind')=='cube_audit' and x['cube']==cid);path=actual['nondecreasing_path']
        if ways[-1]:
            assert path is not None and path[0]==witness(0) and path[-1]==witness(N-1) and len(path)==r+1
            for a,b in zip(path,path[1:]):
                assert a==witness(a['mask']) and b==witness(b['mask']) and a['mask']&b['mask']==a['mask'] and (a['mask']^b['mask']).bit_count()==1 and b['score']>=a['score']
        else:assert path is None
        expected=dict(kind='cube_audit',cube=cid,tid=tid,support=r,state_count=N,edge_count=NE,cost_deltas=delta,one_paid_pattern=onepaid,paid_pivot=pivot,negative_free_edges=freebad,negative_free_reachable_indices=[ix for ix,e in enumerate(freebad) if ways[e[1]]],physical_negative_examples=examples,pivot_readiness=readiness,pivot_upward_violations=violations,physical_upward_example=upward_example,positive_preparations=preps,full_pivot_ready=full_ready,activation_hypotheses=fit,complete_activation=complete,dp_counts=ways,nondecreasing_order_count=ways[-1],pivot_position_count=position_count,nondecreasing_path=path,source=witness(0),target=witness(N-1))
        assert actual==expected
        audited+=1;outcomes.append(dict(cube=cid,tid=tid,status='audited',support=r,negative_free_edges=len(freebad),pivot_upward_violations=len(violations),complete_activation=complete,orders=ways[-1],source_score=data[0][0],target_score=data[-1][0]));emit(dict(kind='checked_cube',**outcomes[-1]))
    summary=next(x for x in objects if x.get('kind')=='summary')
    for key,value in dict(raw_cases=42,profile_lift_failures=failures,distinct_cubes=len(cubes),audited_cubes=audited,unresolved_cubes=unresolved,cube_states=states_total,cube_edges=edges_total,dp_states=dp_total,complete_activation_cubes=qualified,negative_free_edges=negative_total,pivot_upward_violations=upbad_total,outcomes=outcomes).items():assert summary[key]==value,key
    assert states_total<=1000000 and edges_total<=20000000 and dp_total<=1000000
    emit(dict(kind='summary',raw_cases=42,profile_lift_failures=failures,distinct_cubes=len(cubes),audited_cubes=audited,unresolved_cubes=unresolved,cube_states=states_total,cube_edges=edges_total,dp_states=dp_total,complete_activation_cubes=qualified,negative_free_edges=negative_total,pivot_upward_violations=upbad_total,outcomes=outcomes,method='Independent exact local-cover matching/whole vertex-set states/predecessor order DP',geometry='Inherited;not rerun',fresh_full_host_minima=False,host_wide_compatibility_threshold_open=True,universal_weighted_bound=False,assignments_complete=False))
if __name__=='__main__':run('scripts/verify_rs0003_large_factor_lift.py',main,{'scripts/construct_rs0003_large_factor_lift.py':'8a6459fa917213d642d9702c21195fc7e555cf181376c865f589af4bd888530e','audits/phase28-rs0003-large-factor-lift/certificates.jsonl':'248e9702f6aceaa5042abd17ea0ab321047fb78825292148b3d908d2f025f892'},'independent')
