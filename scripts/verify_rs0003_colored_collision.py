#!/usr/bin/env python3
"""Independent bipartite incidence graph, named-set constraints and witnesses."""
from pathlib import Path
from hashlib import sha256
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_colored_collision.py';ALL='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';CERT='audits/phase28-rs0003-colored-collision/certificates.jsonl';CERT_PIN='e6f98d2e5f7bb0401e801e9e8ceff7567b6e66d25918cb56eb8052def7190d1f'
def say(**r):print(json.dumps(r,sort_keys=True))
def incidence(edges,n):
    graph={('v',v):set() for v in range(n)}
    for i,e in enumerate(edges):
        node=('e',i);graph[node]={('v',v) for v in e}
        for v in graph[node]:graph[v].add(node)
    deg={v:len(graph['v',v]) for v in range(n)};records=[]
    for v in range(n):
        witnesses=sorted(e[1] for e in graph['v',v] if any(u!=('v',v) and len(graph[u])==1 for u in graph[e]));records.append(dict(vertex=v,degree=deg[v],leaf_coedges=witnesses))
    return graph,records,[r['vertex'] for r in records if len(graph['v',r['vertex']])==3 and r['leaf_coedges']]
def fingerprint(edges):
    unique=set(map(frozenset,edges));minimal=[e for e in unique if not any(f<e for f in unique)];numbers=sorted(sum(2**v for v in e) for e in minimal)
    return sha256((json.dumps(numbers,separators=(',',':'))+'\n').encode()).hexdigest()
def ncomponents(edges,n):
    reach=[{v} for v in range(n)]
    for e in edges:
        joined=set().union(*(reach[v] for v in e))
        for v in joined:reach[v]=joined
    return len({frozenset(r) for r in reach})
def emit():
    source=[json.loads(s) for s in (ROOT/ALL).read_bytes().splitlines()];cert=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];E=source[0]['full_edges'];graph,rows,P=incidence(E,101);assert len(E)==61 and all(len(graph['e',i])==3 for i in range(61)) and len({frozenset(e) for e in E})==61 and P==[29] and rows[99]['degree']==1
    header=cert[0];hist={str(d):sum(r['degree']==d for r in rows) for d in sorted({r['degree'] for r in rows})};assert header['kind']=='incidence' and header['points']==101 and header['full_edges']==E and header['point_profiles']==rows and header['P']==P and header['degree_histogram']==hist
    anchor=[dict(edge_index=i,edge=e,degrees=[rows[v]['degree'] for v in e]) for i,e in enumerate(E) if ('v',29) in graph['e',i]];assert header['anchor_incident']==anchor and [r['edge_index'] for r in anchor]==[10,55,59];say(kind='independent_incidence',P=P,point_profiles=rows,anchor_incident=anchor)
    models={r['tid']:r for r in source if r['kind']=='maximum_T'};costs={r['tid']:r for r in source if r['kind']=='T_summary'};saved={(r['tid'],r['bits']):r for r in source if r['kind']=='case'};certmodels={r['tid']:r for r in cert if r['kind']=='model'};paired={r['bits']:r for r in cert if r['kind']=='paired_case'};assert len(models)==45 and len(saved)==23040 and set(certmodels)=={34,44} and set(paired)==set(range(512))
    expected={34:[7,22,24,25,26,27,28,29,35],44:[11,21,24,25,26,27,28,32,35]};values={};hashes={}
    for tid,T in expected.items():
        src=models[tid];assert src['T']==T and all(len(graph['v',v])==3 for v in T) and all(len(set(e)&set(T))<=1 for e in E)
        residual=[e for i,e in enumerate(E) if not any(('v',v) in graph['e',i] for v in T)];attachments=[]
        for v in T:
            attached=[]
            for edge_node in sorted(graph['v',v],key=lambda q:q[1]):
                i=edge_node[1];attached.append(dict(edge_index=i,edge=E[i],pair=sorted(u[1] for u in graph[edge_node] if u!=('v',v))))
            attachments.append(dict(center=v,incident=attached))
        intersection=sorted(set(T)&set(P));assert src['residual_edges']==residual and src['attachment_maps']==attachments and len(residual)==34 and len(src['vertices'])==92 and src['vertices']==[v for v in range(101) if v not in T] and src['base_tau']==28 and costs[tid]['k']==6
        assert certmodels[tid]==dict(kind='model',tid=tid,T=T,intersection=intersection,residual_edges=residual,attachment_maps=attachments,base_tau=28,k=6);values[tid]=[]
        for bits in range(512):
            S={v for j,v in enumerate(T) if (bits//2**j)%2};F=[frozenset(e) for e in residual]+[frozenset(u[1] for u in graph[e] if u!=('v',v)) for v in S for e in graph['v',v]];q=saved[tid,bits];C=set(q['residual_cover']);FC=set(q['full_cover']);fp=fingerprint(F)
            assert fp==q['constraints_sha256_lf'] and len(C)==len(q['residual_cover'])==q['tau'] and not C&set(T) and all(C&e for e in F) and FC==C|(set(T)-S) and len(FC)==len(q['full_cover'])==q['tau']+9-len(S) and all(FC&set(e) for e in E) and q['extra']==q['tau']-28==costs[tid]['costs'][bits] and q['credit']==len(S)-q['extra'];values[tid].append((q['tau'],q['extra'],q['credit']));hashes[tid,bits]=fp
        say(kind='independent_model',tid=tid,intersection=intersection,residual_edges=len(residual),attachment_pairs=sum(len(a['incident']) for a in attachments),activation_systems=512,values_sha256_lf=sha256((json.dumps(values[tid],separators=(',',':'))+'\n').encode()).hexdigest())
    assert values[34]==values[44] and certmodels[34]['intersection']==[29] and certmodels[44]['intersection']==[]
    for bits in range(512):
        t,x,c=values[34][bits];assert paired[bits]==dict(kind='paired_case',bits=bits,tau=t,extra=x,credit=c,constraint_hashes={str(tid):hashes[tid,bits] for tid in expected})
    control=next(r for r in cert if r['kind']=='controls');reverse=[100-v for v in range(101)];relabeled=[[reverse[v] for v in e] for e in E];_,rrows,rP=incidence(relabeled,101);counts=[len(set(reverse[v] for v in T)&set(rP)) for T in expected.values()];assert control['relabel_map']==reverse and control['relabeled_P']==rP==[71] and control['selected_counts']==counts==[1,0] and all(rrows[reverse[v]]['degree']==rows[v]['degree'] for v in range(101));cycle=control['cycle_edges'];triangles=control['triangle_edges'];assert len(cycle)==len(triangles)==6 and all(len(e)==2 for e in cycle+triangles) and incidence(cycle,6)[2]==incidence(triangles,6)[2]==[] and ncomponents(cycle,6)==1 and ncomponents(triangles,6)==2 and control['component_counts']==[1,2]
    summary=cert[-1];assert summary['kind']=='summary' and summary['P']==[29] and summary['selected_counts']==[1,0] and summary['colored_isomorphic'] is False and summary['activation_systems']==1024 and len(cert)==517
    say(kind='summary',P=P,selected_counts=[1,0],colored_isomorphic=False,paired_cases=512,activation_systems=1024,certificate_rows=len(cert),base_tau=28,k=6,full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='independent incidence/set audit;source minimum proofs inherited;not human review or formal certification')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_colored_collision_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
