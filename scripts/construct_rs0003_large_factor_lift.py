"""Literal profile lifts, complete pair-mask cubes and conditional activation checks."""
from pathlib import Path
import json,sys,math
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_large_factor_lift_io import run
R=Path(__file__).resolve().parents[1]
def emit(x):print(json.dumps(x,sort_keys=True,separators=(',',':')))
def read(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
def main():
    inp=json.loads((R/'audits/phase28-rs0003-activation/next-large-factor-lift-inputs.json').read_bytes());ps=read('audits/phase28-rs0003-paid-support/certificates.jsonl')
    models={}
    for tid,B in [(10,383),(35,447)]:
        m=next(x for x in ps if x.get('kind')=='model' and x['tid']==tid);C=[x for x in ps if x.get('kind')=='component_profiles' and x['tid']==tid];A=[a['center'] for i,a in enumerate(m['attachment_maps']) if B>>i&1];D=[dict(center=a['center'],pair=z['pair']) for a in m['attachment_maps'] if a['center'] in A for z in a['incident']]
        E=m['residual_edges']+[z['pair']+[a['center']] for a in m['attachment_maps'] for z in a['incident']]
        models[tid]=(m,C,A,D,[sum(1<<v for v in e) for e in E])
    mappings=[];cubes=[];lookup={};failures=0
    for case in inp['raw_cases']:
        m,C,A,D,E=models[case['tid']];cover=set(case['target_residual_cover']);target=[];failed=[]
        for c in C:
            local=cover&set(c['vertices']);matches=[p for p,x in enumerate(c['profiles']) if set(x['cover'])==local and set(x['support'])==local&set(c['boundary']) and len(local)==c['tau']+x['cost']]
            if not matches:failed.append(dict(component=c['index'],local_cover=sorted(local),boundary_projection=sorted(local&set(c['boundary']))));target.append(None)
            else:target.append(min(matches))
        if failed:
            failures+=1;mapping=dict(kind='raw_case',case_index=case['case_index'],tid=case['tid'],source_number=case['source_number'],source_identities=case['source_identities'],target_selection_mask=case['target_selection_mask'],status='profile_lift_failed',failures=failed,cube=None)
        else:
            assert set().union(*(set(c['profiles'][target[j]]['cover']) for j,c in enumerate(C)))==cover
            source=case['source_choices'];key=(case['tid'],tuple(source),tuple(target))
            if key not in lookup:lookup[key]=len(cubes);cubes.append(dict(tid=case['tid'],source=source,target=target,raw_case_indices=[]))
            cube=lookup[key];cubes[cube]['raw_case_indices'].append(case['case_index'])
            mapping=dict(kind='raw_case',case_index=case['case_index'],tid=case['tid'],source_number=case['source_number'],source_identities=case['source_identities'],target_selection_mask=case['target_selection_mask'],status='lifted',source_choices=source,target_choices=target,cube=cube)
        mappings.append(mapping);emit(mapping)
    states_total=edges_total=dp_total=audited=qualified=unresolved=negative_total=upbad_total=0;outcomes=[]
    for cid,cube in enumerate(cubes):
        tid=cube['tid'];m,C,A,D,E=models[tid];p0=cube['source'];pt=cube['target'];B=[j for j in range(len(C)) if p0[j]!=pt[j]];r=len(B);N=1<<r;NE=r*(N>>1) if r else 0
        header=dict(kind='cube',cube=cid,tid=tid,raw_case_indices=cube['raw_case_indices'],source_choices=p0,target_choices=pt,changed_components=B,named=A,demands=D)
        if r>14 or states_total+N>1000000 or edges_total+NE>20000000 or dp_total+N>1000000:
            emit(dict(**header,status='resource_unresolved',pending_state_range=[0,N],pending_edge_domain=[r,NE]));unresolved+=1;outcomes.append(dict(cube=cid,tid=tid,status='resource_unresolved',support=r));continue
        emit(dict(**header,status='audited'))
        coverbits=[[sum(1<<v for v in p['cover']) for p in c['profiles']] for c in C];costs=[[p['cost'] for p in c['profiles']] for c in C];hits=[[sum(1<<d for d,q in enumerate(D) if set(p['cover'])&set(q['pair'])) for p in c['profiles']] for c in C]
        delta=[costs[j][pt[j]]-costs[j][p0[j]] for j in B];paid=[i for i,d in enumerate(delta) if d==1];onepaid=len(paid)==1 and all(d==0 for i,d in enumerate(delta) if i!=paid[0])
        def decode(X):return [pt[j] if j in {B[i] for i in range(r) if X>>i&1} else p0[j] for j in range(len(C))]
        data=[]
        for X in range(N):
            q=decode(X);cv=cost=hm=0
            for j,p in enumerate(q):cv|=coverbits[j][p];cost+=costs[j][p];hm|=hits[j][p]
            selected=sum(1<<a for a in range(len(A)) if (hm>>(3*a))&7==7);score=selected.bit_count()-cost;H=cv|sum(1<<t for t in m['T'] if t not in {A[a] for a in range(len(A)) if selected>>a&1})
            assert cv.bit_count()==m['baseline']+cost and H.bit_count()==m['baseline']+len(m['T'])-score and all(H&e for e in E)
            data.append((score,cost,selected,hm,cv));emit([cid,X,score,cost,selected,hm]);states_total+=1
        raw=[inp['raw_cases'][i] for i in cube['raw_case_indices']]
        assert all(data[0][0]==c['source_credit'] and data[0][1]==c['source_cost'] and data[-1][0]==c['inherited_target_credit'] and data[-1][1]==c['inherited_target_cost'] for c in raw)
        ways=[0]*N;ways[0]=1;freebad=[];edges=[]
        def witness(X):
            score,cost,sel,hm,cv=data[X];S=[t for a,t in enumerate(A) if sel>>a&1];full=cv|sum(1<<t for t in m['T'] if t not in S)
            return dict(mask=X,score=score,cost=cost,selected=S,residual_cover=[v for v in range(cv.bit_length()) if cv>>v&1],full_cover=[v for v in range(full.bit_length()) if full>>v&1],pair_hit_mask=hm)
        for X in range(N):
            for i,j in enumerate(B):
                if X>>i&1:continue
                Y=X|1<<i;diff=data[Y][0]-data[X][0];edges_total+=1
                if diff>=0:ways[Y]+=ways[X]
                if delta[i]==0 and diff<0:
                    lost=[d for d in range(len(D)) if data[X][3]>>d&1 and not data[Y][3]>>d&1];gained=[d for d in range(len(D)) if data[Y][3]>>d&1 and not data[X][3]>>d&1]
                    freebad.append([j,X,Y,diff,sum(1<<d for d in lost),sum(1<<d for d in gained),data[X][2]&~data[Y][2],data[Y][2]&~data[X][2]])
        negative_total+=len(freebad);dp_total+=N
        pivot=None;readiness=[];violations=[];preps=[];position_count=None;full_ready=None
        if onepaid:
            pi=paid[0];pivot=B[pi];free=[i for i in range(r) if i!=pi];FN=1<<len(free)
            fullmask=lambda x:sum(1<<i for a,i in enumerate(free) if x>>a&1)
            for x in range(FN):
                X=fullmask(x);Y=X|1<<pi;readiness.append(data[Y][0]>=data[X][0])
            for x in range(FN):
                if not readiness[x]:continue
                for z in range(len(free)):
                    if not x>>z&1 and not readiness[x|1<<z]:
                        y=x|1<<z;violations.append([x,y,fullmask(x),fullmask(x)|1<<pi,fullmask(y),fullmask(y)|1<<pi])
            full_ready=readiness[-1]
            if not violations:
                preps=[[B[free[z]] for z in range(len(free)) if x>>z&1] for x in range(FN) if readiness[x] and not any(x>>z&1 and readiness[x&~(1<<z)] for z in range(len(free)))]
            if not freebad and not violations:
                position_count=sum(math.factorial(x.bit_count())*math.factorial(len(free)-x.bit_count()) for x in range(FN) if readiness[x]);assert position_count==ways[-1]
        upbad_total+=len(violations)
        fit=onepaid and not freebad and not violations;complete=fit and bool(full_ready);qualified+=complete
        path=None
        if ways[-1]:
            path=[N-1]
            while path[-1]:
                X=path[-1];prev=next(X&~(1<<i) for i in range(r) if X>>i&1 and ways[X&~(1<<i)] and data[X][0]>=data[X&~(1<<i)][0]);path.append(prev)
            path.reverse();path=[witness(X) for X in path]
        examples=[];seen_components=set()
        for ix,e in enumerate(freebad):
            if e[0] not in seen_components:examples.append(dict(edge_index=ix,before=witness(e[1]),after=witness(e[2])));seen_components.add(e[0])
        upward_example=None if not violations else dict(violation_index=0,enabled_before=witness(violations[0][2]),enabled_after=witness(violations[0][3]),disabled_before=witness(violations[0][4]),disabled_after=witness(violations[0][5]))
        result=dict(kind='cube_audit',cube=cid,tid=tid,support=r,state_count=N,edge_count=NE,cost_deltas=delta,one_paid_pattern=onepaid,paid_pivot=pivot,negative_free_edges=freebad,negative_free_reachable_indices=[ix for ix,e in enumerate(freebad) if ways[e[1]]],physical_negative_examples=examples,pivot_readiness=readiness,pivot_upward_violations=violations,physical_upward_example=upward_example,positive_preparations=preps,full_pivot_ready=full_ready,activation_hypotheses=fit,complete_activation=complete,dp_counts=ways,nondecreasing_order_count=ways[-1],pivot_position_count=position_count,nondecreasing_path=path,source=witness(0),target=witness(N-1))
        emit(result);audited+=1;outcomes.append(dict(cube=cid,tid=tid,status='audited',support=r,negative_free_edges=len(freebad),pivot_upward_violations=len(violations),complete_activation=complete,orders=ways[-1],source_score=data[0][0],target_score=data[-1][0]))
    assert len(mappings)==42 and states_total<=1000000 and edges_total<=20000000 and dp_total<=1000000
    emit(dict(kind='summary',raw_cases=42,profile_lift_failures=failures,distinct_cubes=len(cubes),audited_cubes=audited,unresolved_cubes=unresolved,cube_states=states_total,cube_edges=edges_total,dp_states=dp_total,complete_activation_cubes=qualified,negative_free_edges=negative_total,pivot_upward_violations=upbad_total,optional_permutations_checked=0,outcomes=outcomes,geometry='Inherited;not rerun',fresh_full_host_minima=False,host_wide_compatibility_threshold_open=True,universal_weighted_bound=False,assignments_complete=False))
if __name__=='__main__':run('scripts/construct_rs0003_large_factor_lift.py',main,{},'certificates')
