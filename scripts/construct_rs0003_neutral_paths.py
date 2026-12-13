"""Complete pair-mask profile products and queue-based shortest neutral paths."""
from pathlib import Path
from itertools import product
from collections import deque
from hashlib import sha256
import json,math,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_neutral_paths_io import run
R=Path(__file__).resolve().parents[1]
def emit(x):print(json.dumps(x,sort_keys=True,separators=(',',':')))
def read(p):return [json.loads(s) for s in (R/p).read_bytes().splitlines()]
def main():
    inp=json.loads((R/'audits/phase28-rs0003-profile-exchange/next-neutral-path-inputs.json').read_bytes());ps=read('audits/phase28-rs0003-paid-support/certificates.jsonl')
    tuples=neighbors=paths=profilechecks=0;outcomes=[]
    for spec in inp['models']:
        tid=spec['tid'];B=spec['domain_mask'];m=next(x for x in ps if x.get('kind')=='model' and x['tid']==tid);C=[x for x in ps if x.get('kind')=='component_profiles' and x['tid']==tid]
        A=[a['center'] for i,a in enumerate(m['attachment_maps']) if B>>i&1];P={a['center']:[z['pair'] for z in a['incident']] for a in m['attachment_maps'] if a['center'] in A}
        E=m['residual_edges']+[z['pair']+[a['center']] for a in m['attachment_maps'] for z in a['incident']]
        seeds=[s for s in inp['canonical_traps'] if s['tid']==tid];assert len(seeds)==2
        rad=[len(c['profiles']) for c in C];strides=[math.prod(rad[j+1:]) for j in range(len(C))];N=math.prod(rad);assert N==spec['tuples']<=250000
        local=[];cost=[];profiles=[]
        for c in C:
            lm=[];lc=[]
            for p in c['profiles']:
                d=set(p['cover']);assert len(d)==c['tau']+p['cost'] and all(d&set(e) for e in c['edges']);profilechecks+=1
                lm.append(sum(1<<(3*a+i) for a,t in enumerate(A) for i,q in enumerate(P[t]) if d&set(q)));lc.append(p['cost'])
            local.append(lm);cost.append(lc)
        def decode(ix):return [(ix//s)%n for s,n in zip(strides,rad)]
        def encode(q):return sum(a*s for a,s in zip(q,strides))
        def witness(ix):
            q=decode(ix);D=set().union(*(set(c['profiles'][q[j]]['cover']) for j,c in enumerate(C)));S=[t for t in A if all(D&set(e) for e in P[t])];paid=sum(cost[j][p] for j,p in enumerate(q));full=D|(set(m['T'])-set(S));score=len(S)-paid
            assert all(full&set(e) for e in E) and len(D)==m['baseline']+paid and len(full)==m['baseline']+len(m['T'])-score
            return dict(index=ix,choices=q,score=score,cost=paid,selected=sorted(S),residual_cover=sorted(D),full_cover=sorted(full))
        emit(dict(kind='model',tid=tid,domain_mask=B,radices=rad,strides=strides,tuples=N,baseline=m['baseline'],named=A,off_domain=sorted(set(m['T'])-set(A))))
        scores=[];hist={};joint=[{},{}];best=-10**9;bestids=[];radius=[None,None];near=[[],[]];stream=sha256()
        for ix,q in enumerate(product(*(range(n) for n in rad))):
            assert ix==encode(q);mask=paid=0
            for j,p in enumerate(q):mask|=local[j][p];paid+=cost[j][p]
            score=sum((mask>>(3*a))&7==7 for a in range(len(A)))-paid
            distances=[sum(a!=b for a,b in zip(q,s['choices'])) for s in seeds];line=[tid,ix,score,*distances];emit(line);stream.update((json.dumps(line,separators=(',',':'))+'\n').encode())
            scores.append(score);tuples+=1;assert tuples<=2000000;hist[str(score)]=hist.get(str(score),0)+1
            if score>best:best=score;bestids=[ix]
            elif score==best:bestids.append(ix)
            for a,s in enumerate(seeds):
                key=str(score)+','+str(distances[a]);joint[a][key]=joint[a].get(key,0)+1
                if score>s['score']:
                    d=distances[a]
                    if radius[a] is None or d<radius[a]:radius[a]=d;near[a]=[ix]
                    elif d==radius[a]:near[a].append(ix)
        assert len(scores)==N
        emit(dict(kind='landscape',tid=tid,count=N,table_sha256_lf=stream.hexdigest(),score_histogram=hist,optimum=best,optimum_indices=bestids,optimum_witness=witness(bestids[0])))
        for a,seed in enumerate(seeds):
            start=encode(seed['choices']);assert scores[start]==seed['score']
            emit(dict(kind='radius',tid=tid,seed=a,source_identities=seed['source_identities'],start=start,joint_score_distance_histogram=joint[a],minimum_improving_radius=radius[a],nearest_improving_indices=near[a],nearest_count=len(near[a])))
            for ix in near[a]:emit(dict(kind='nearest_witness',tid=tid,seed=a,witness=witness(ix)))
            for mode in ['threshold','stepwise']:
                parent={start:None};queue=deque([start]);target=None;capped=None;popcount=0;lookups=0
                while queue and target is None and capped is None:
                    u=queue.popleft();popcount+=1;q=decode(u)
                    for j,n in enumerate(rad):
                        for p in range(n):
                            if p==q[j]:continue
                            if neighbors>=16000000:
                                capped=dict(current=u,component=j,profile=p,queue=list(queue),parent_items=sorted(parent.items()));break
                            neighbors+=1;lookups+=1;v=u+(p-q[j])*strides[j]
                            permitted=scores[v]>=seed['score'] if mode=='threshold' else scores[v]>=scores[u]
                            if not permitted or v in parent:continue
                            parent[v]=u
                            if scores[v]>seed['score']:target=v;break
                            queue.append(v)
                        if target is not None or capped is not None:break
                if capped is not None:
                    emit(dict(kind='path',tid=tid,seed=a,mode=mode,status='resource_capped',cursor=capped,neighbor_lookups=lookups));outcomes.append('resource_capped');continue
                if target is None:
                    reached=sorted(parent);emit(dict(kind='path',tid=tid,seed=a,mode=mode,status='unreachable',reachable=reached,neighbor_lookups=lookups,popped=popcount));outcomes.append('unreachable');continue
                path=[];u=target
                while u is not None:path.append(u);u=parent[u]
                path.reverse();assert all(scores[v]>=scores[u] for u,v in zip(path,path[1:]))
                emit(dict(kind='path',tid=tid,seed=a,mode=mode,status='found',distance=len(path)-1,indices=path,witnesses=[witness(ix) for ix in path],neighbor_lookups=lookups,popped=popcount,discovered=len(parent)))
                paths+=1;outcomes.append(dict(tid=tid,seed=a,mode=mode,distance=len(path)-1,radius=radius[a]))
    emit(dict(kind='summary',models=2,canonical_traps=4,table_tuples=tuples,profiles_validated=profilechecks,paths_found=paths,neighbor_lookups=neighbors,outcomes=outcomes,geometry='Inherited;not rerun',fresh_full_host_minima=False,universal_neutral_connectivity=False,assignments_complete=False))
if __name__=='__main__':run('scripts/construct_rs0003_neutral_paths.py',main,{},'certificates')
