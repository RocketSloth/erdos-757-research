"""Independent literal-cover landscapes and level-wise neutral-path checks."""
from pathlib import Path
from collections import Counter
from hashlib import sha256
import json,math,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_neutral_paths_io import run
R=Path(__file__).resolve().parents[1]
def read(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
def emit(x):print(json.dumps(x,sort_keys=True,separators=(',',':')))
def main():
    inp=json.loads((R/'audits/phase28-rs0003-profile-exchange/next-neutral-path-inputs.json').read_bytes());source=read('audits/phase28-rs0003-paid-support/certificates.jsonl');submitted=read('audits/phase28-rs0003-neutral-paths/certificates.jsonl')
    count=lookups=checked_paths=validated_profiles=0;results=[]
    for spec in inp['models']:
        tid=spec['tid'];B=spec['domain_mask'];m=next(r for r in source if r.get('kind')=='model' and r['tid']==tid);cs=sorted([r for r in source if r.get('kind')=='component_profiles' and r['tid']==tid],key=lambda c:c['index'])
        A=[t for i,t in enumerate(m['T']) if B&(1<<i)];pairs={a['center']:[sum(1<<v for v in z['pair']) for z in a['incident']] for a in m['attachment_maps'] if a['center'] in A}
        E=[set(e) for e in m['residual_edges']]+[set(z['pair'])|{a['center']} for a in m['attachment_maps'] for z in a['incident']]
        seeds=[x for x in inp['canonical_traps'] if x['tid']==tid];rad=[len(c['profiles']) for c in cs];steps=[1]*len(rad)
        for j in range(len(rad)-2,-1,-1):steps[j]=steps[j+1]*rad[j+1]
        N=steps[0]*rad[0];assert N==spec['tuples']<=250000
        covers=[];costs=[]
        for j,c in enumerate(cs):
            assert c['index']==j
            covers.append([]);costs.append([])
            for p in c['profiles']:
                D=set(p['cover']);assert D<=set(c['vertices']) and len(D)==len(p['cover'])==c['tau']+p['cost'] and all(D&set(e) for e in c['edges']);validated_profiles+=1
                covers[j].append(sum(1<<v for v in D));costs[j].append(p['cost'])
        def decode(i):
            q=[]
            for s,n in zip(steps,rad):q.append((i//s)%n)
            return q
        def evaluate(q):
            cover=0;paid=0
            for j,p in enumerate(q):cover|=covers[j][p];paid+=costs[j][p]
            chosen=[t for t in A if all(cover&e for e in pairs[t])]
            return len(chosen)-paid,cover,paid,chosen
        def witness(i):
            q=decode(i);score,cover,paid,chosen=evaluate(q);D=[v for v in range(cover.bit_length()) if cover&(1<<v)];H=set(D)|(set(m['T'])-set(chosen))
            assert all(H&e for e in E) and len(D)==m['baseline']+paid and len(H)==m['baseline']+len(m['T'])-score
            return dict(index=i,choices=q,score=score,cost=paid,selected=sorted(chosen),residual_cover=D,full_cover=sorted(H))
        rows=[r for r in submitted if isinstance(r,list) and r[0]==tid];assert len(rows)==N
        q=[0]*len(rad);scores=[];hist=Counter();joint=[Counter(),Counter()];radii=[None,None];near=[[],[]];table=sha256();best=None;bestids=[]
        for index in range(N):
            assert q==decode(index);score,_,_,_=evaluate(q);dist=[sum(x!=y for x,y in zip(q,s['choices'])) for s in seeds];actual=[tid,index,score,*dist]
            assert rows[index]==actual;table.update((json.dumps(actual,separators=(',',':'))+'\n').encode());count+=1;assert count<=2000000
            scores.append(score);hist[str(score)]+=1
            if best is None or score>best:best=score;bestids=[index]
            elif score==best:bestids.append(index)
            for a,s in enumerate(seeds):
                joint[a][str(score)+','+str(dist[a])]+=1
                if score>s['score']:
                    if radii[a] is None or dist[a]<radii[a]:radii[a]=dist[a];near[a]=[index]
                    elif dist[a]==radii[a]:near[a].append(index)
            for j in range(len(rad)-1,-1,-1):
                q[j]+=1
                if q[j]<rad[j]:break
                q[j]=0
        model=next(r for r in submitted if isinstance(r,dict) and r.get('kind')=='model' and r['tid']==tid)
        assert model['radices']==rad and model['strides']==steps and model['tuples']==N and model['baseline']==m['baseline'] and model['named']==A and set(model['off_domain'])==set(m['T'])-set(A)
        landscape=next(r for r in submitted if isinstance(r,dict) and r.get('kind')=='landscape' and r['tid']==tid)
        assert landscape==dict(kind='landscape',tid=tid,count=N,table_sha256_lf=table.hexdigest(),score_histogram=dict(hist),optimum=best,optimum_indices=bestids,optimum_witness=witness(bestids[0]))
        for a,s in enumerate(seeds):
            start=sum(x*y for x,y in zip(s['choices'],steps));assert scores[start]==s['score']
            radius=next(r for r in submitted if isinstance(r,dict) and r.get('kind')=='radius' and r['tid']==tid and r['seed']==a)
            assert radius==dict(kind='radius',tid=tid,seed=a,source_identities=s['source_identities'],start=start,joint_score_distance_histogram=dict(joint[a]),minimum_improving_radius=radii[a],nearest_improving_indices=near[a],nearest_count=len(near[a]))
            nearest=[r for r in submitted if isinstance(r,dict) and r.get('kind')=='nearest_witness' and r['tid']==tid and r['seed']==a];assert [r['witness']['index'] for r in nearest]==near[a]
            for r in nearest:assert r['witness']==witness(r['witness']['index'])
            distances=[]
            for mode in ['threshold','stepwise']:
                record=next(r for r in submitted if isinstance(r,dict) and r.get('kind')=='path' and r['tid']==tid and r['seed']==a and r['mode']==mode)
                frontier={start};visited={start};distance=0;found=None
                while frontier and found is None:
                    nxt=set()
                    for u in sorted(frontier):
                        digits=decode(u)
                        for j,n in enumerate(rad):
                            for p in range(n):
                                if p==digits[j]:continue
                                lookups+=1;assert lookups<=16000000
                                v=u+(p-digits[j])*steps[j]
                                if v in visited:continue
                                allowed=scores[v]>=s['score'] if mode=='threshold' else scores[v]>=scores[u]
                                if not allowed:continue
                                visited.add(v);nxt.add(v)
                                if scores[v]>s['score']:found=v;break
                            if found is not None:break
                        if found is not None:break
                    frontier=nxt;distance+=1
                assert record['status']!='resource_capped','Producer cap requires explicit continuation,not complete certification'
                if found is None:
                    assert record['status']=='unreachable' and record['reachable']==sorted(visited)
                else:
                    assert record['status']=='found' and record['distance']==distance
                    path=record['indices'];assert path[0]==start and len(path)==distance+1 and scores[path[-1]]>s['score']
                    assert record['witnesses']==[witness(i) for i in path]
                    for u,v in zip(path,path[1:]):
                        assert sum(x!=y for x,y in zip(decode(u),decode(v)))==1
                        assert scores[v]>=s['score'] and (mode!='stepwise' or scores[v]>=scores[u])
                    assert all(scores[u]==s['score'] for u in path[:-1])
                    checked_paths+=1
                distances.append(distance if found is not None else None)
                results.append(dict(tid=tid,seed=a,mode=mode,distance=distance if found is not None else None,radius=radii[a],nearest_count=len(near[a]),status=record['status']))
            assert distances[0]==distances[1]
        emit(dict(kind='checked_landscape',tid=tid,tuples=N,table_sha256_lf=table.hexdigest(),optimum=best,optimum_count=len(bestids),radii=radii,nearest_counts=list(map(len,near)),score_histogram=dict(hist)))
    summary=next(r for r in submitted if isinstance(r,dict) and r.get('kind')=='summary')
    assert summary['table_tuples']==count and summary['paths_found']==checked_paths and summary['profiles_validated']==validated_profiles and summary['neighbor_lookups']<=16000000
    emit(dict(kind='summary',models=2,canonical_traps=4,table_tuples=count,profiles_validated=validated_profiles,paths_checked=checked_paths,independent_neighbor_lookups=lookups,outcomes=results,method='Literal vertex-cover products with odometer order;independent layer-wise graph search',geometry='Inherited;not rerun',fresh_full_host_minima=False,universal_neutral_connectivity=False,assignments_complete=False))
if __name__=='__main__':run('scripts/verify_rs0003_neutral_paths.py',main,{'scripts/construct_rs0003_neutral_paths.py':'8e806d29e2029fca347489871dbf141ef6aa9abf175b5a120a7ce04cd437f19b','audits/phase28-rs0003-neutral-paths/certificates.jsonl':'f8e47b1921462c4b69d6418fb6362632030182f6d3d5cf9601f7b3a9e37e000a'},'independent')
