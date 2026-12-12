#!/usr/bin/env python3
"""Explicit action graph, orbit traversal and complete labeled cube transport."""
from pathlib import Path
from functools import cache
from hashlib import sha256
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_all_T_orbits.py';MAPS='audits/phase28-rs0003-branch-transport/certificates.jsonl';ALL='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl'
def say(**r):print(json.dumps(r,sort_keys=True))
def pointmask(V):return sum(1<<v for v in set(V))
def digest(value):return sha256((json.dumps(value,separators=(',',':'))+'\n').encode()).hexdigest()
def normal(E):
    out=[]
    for e in sorted(set(E),key=lambda e:(e.bit_count(),e)):
        if not any(e&f==f for f in out):out.append(e)
    return tuple(sorted(out))
def emit():
    md=[json.loads(s) for s in (ROOT/MAPS).read_bytes().splitlines()];maps={r['tid']:tuple(r['point_map']) for r in md if r['kind']=='map'};group=next(r for r in md if r['kind']=='group')['composition'];src=[json.loads(s) for s in (ROOT/ALL).read_bytes().splitlines()];setup=src[0];full=setup['full_edges'];fullmasks=tuple(map(pointmask,full));ts={r['tid']:r for r in src if r['kind']=='maximum_T'};cases={(r['tid'],r['bits']):r for r in src if r['kind']=='case'};summaries={r['tid']:r for r in src if r['kind']=='T_summary'};G=sorted(maps);lookup={tuple(r['T']):tid for tid,r in ts.items()};assert G==[5,6,7,8] and len(ts)==len(lookup)==45 and len(cases)==23040
    @cache
    def moved(g,e):
        out=0
        while e:
            b=e&-e;e-=b;out|=1<<maps[g][b.bit_length()-1]
        return out
    assert maps[8]==tuple(range(101)) and len(set(maps.values()))==4
    for g in G:assert sorted(maps[g])==list(range(101)) and {moved(g,e) for e in fullmasks}==set(fullmasks)
    for g in G:
        for h in G:assert all(maps[group[str((g,h))]][v]==maps[g][maps[h][v]] for v in range(101))
    models={};pointrows=[]
    for tid,r in sorted(ts.items()):
        T=r['T'];res=[e for e in full if not set(e)&set(T)];attachments=[dict(center=t,incident=[dict(edge_index=i,edge=e,pair=sorted(set(e)-{t})) for i,e in enumerate(full) if t in e]) for t in T];assert res==r['residual_edges'] and attachments==r['attachment_maps'] and r['vertices']==sorted(set(range(101))-set(T));pointrows.append(dict(tid=tid,T=T,base_tau=r['base_tau'],k=summaries[tid]['k'],nonmatroid=summaries[tid]['exchange_counterexample'] is not None))
        residual=tuple(map(pointmask,res));demands={a['center']:tuple(pointmask(q['pair']) for q in a['incident']) for a in attachments};allowed=pointmask(r['vertices'])
        for s in range(512):
            S={t for j,t in enumerate(T) if s>>j&1};E=normal([*residual,*(e for t in S for e in demands[t])]);q=cases[tid,s];C=pointmask(q['residual_cover']);FC=pointmask(q['full_cover']);assert digest(E)==q['constraints_sha256_lf'] and C.bit_count()==q['tau'] and C&~allowed==0 and all(e&C for e in E) and FC==(C|pointmask(set(T)-S)) and FC.bit_count()==9-len(S)+q['tau'] and all(e&FC for e in fullmasks) and q['extra']==q['tau']-r['base_tau'] and q['credit']==len(S)-q['extra'];models[tid,s]=dict(E=E,C=q['residual_cover'],FC=q['full_cover'])
    costs={tid:tuple(cases[tid,s]['extra'] for s in range(512)) for tid in ts};signature_values=sorted(set(costs.values()));signatures={tid:signature_values.index(costs[tid]) for tid in ts};assert len(signature_values)==17;actions={};fixed={g:[] for g in G}
    for tid,r in sorted(ts.items()):
        for g in G:
            image=tuple(sorted(maps[g][v] for v in r['T']));target=lookup[image];TT=ts[target]['T'];p=[TT.index(maps[g][t]) for t in r['T']];maskmap=[sum(1<<p[j] for j in range(9) if s>>j&1) for s in range(512)];assert sorted(maskmap)==list(range(512)) and all(s.bit_count()==maskmap[s].bit_count() for s in range(512));actions[g,tid]=dict(target=target,p=p,maskmap=maskmap)
            if target==tid:fixed[g].append(tid)
    for tid in ts:
        for g in G:
            for h in G:
                a=actions[h,tid];b=actions[g,a['target']];c=actions[group[str((g,h))],tid];assert c['target']==b['target'] and c['p']==[b['p'][a['p'][j]] for j in range(9)]
    todo=set(ts);orbits=[];orbitof={}
    while todo:
        orbit={min(todo)};front=list(orbit)
        while front:
            tid=front.pop();new={actions[g,tid]['target'] for g in G}-orbit;orbit|=new;front.extend(new)
        members=sorted(orbit);oid=len(orbits);todo-=orbit;stabilizers={str(tid):[g for g in G if actions[g,tid]['target']==tid] for tid in members};assert all(len(members)*len(stabilizers[str(tid)])==4 for tid in members)
        for tid in members:orbitof[tid]=oid
        record=dict(kind='orbit',oid=oid,representative=members[0],members=members,size=len(members),stabilizers=stabilizers,baselines=sorted({ts[t]['base_tau'] for t in members}),k=sorted({summaries[t]['k'] for t in members}),ordered_signature_ids=sorted({signatures[t] for t in members}),nonmatroid_members=[t for t in members if summaries[t]['exchange_counterexample'] is not None]);assert len(record['baselines'])==len(record['k'])==1;orbits.append(record)
    assert sum(map(len,fixed.values()))==4*len(orbits);say(kind='setup',group_ids=G,group_composition=group,point_maps={str(g):maps[g] for g in G},T_rows=pointrows,source_cases=23040,maximumT=9,full_edges=full,orbit_count=len(orbits),ordered_signature_count=17,fixed_T={str(g):v for g,v in fixed.items()},fingerprint_format='compact JSON + LF;constraints sorted inclusion-minimal integer point masks;covers sorted point lists')
    for r in orbits:say(**r)
    image_count=nonidentity=rawdiff=0;rawexample=None;cross=[]
    for tid,r in sorted(ts.items()):
        for g in G:
            a=actions[g,tid];target=a['target'];TT=ts[target]['T'];assert r['base_tau']==ts[target]['base_tau'];resindex={frozenset(e):i for i,e in enumerate(ts[target]['residual_edges'])};resmap=[resindex[frozenset(maps[g][v] for v in e)] for e in r['residual_edges']];source_attach=[dict(center=m['center'],**q) for m in r['attachment_maps'] for q in m['incident']];target_attach=[dict(center=m['center'],**q) for m in ts[target]['attachment_maps'] for q in m['incident']];amap=[]
            for q in source_attach:
                image=next(b for b in target_attach if b['center']==maps[g][q['center']] and frozenset(b['pair'])==frozenset(maps[g][v] for v in q['pair']));amap.append(dict(source_center=q['center'],source_edge=q['edge_index'],target_center=image['center'],target_edge=image['edge_index']))
            constraint_hashes=[];cover_hashes=[];full_hashes=[];raw=[]
            for s in range(512):
                s2=a['maskmap'][s];q=cases[tid,s];b=cases[target,s2];E=tuple(sorted(moved(g,e) for e in models[tid,s]['E']));assert E==models[target,s2]['E'] and q['tau']==b['tau'] and q['extra']==b['extra'] and q['credit']==b['credit'];C=sorted(maps[g][v] for v in models[tid,s]['C']);FC=sorted(maps[g][v] for v in models[tid,s]['FC']);cm=pointmask(C);fm=pointmask(FC);assert cm.bit_count()==q['tau'] and not cm&pointmask(TT) and all(e&cm for e in E) and fm.bit_count()==9-s2.bit_count()+q['tau'] and all(e&fm for e in fullmasks);constraint_hashes.append(digest(E));cover_hashes.append(digest(C));full_hashes.append(digest(FC));image_count+=1
                if q['extra']!=cases[target,s]['extra']:
                    raw.append(s)
                    if rawexample is None:rawexample=dict(group=g,source_tid=tid,target_tid=target,source_bits=s,correct_target_bits=s2,source_extra=q['extra'],naive_target_extra=cases[target,s]['extra'],correct_target_extra=b['extra'])
            zz=sorted(a['maskmap'][s] for s in summaries[tid]['zero_masks']);minimal=sorted(a['maskmap'][s] for s in summaries[tid]['minimal_costly_masks']);maximal=sorted(a['maskmap'][s] for s in summaries[tid]['maximal_zero_masks']);assert zz==summaries[target]['zero_masks'] and minimal==summaries[target]['minimal_costly_masks'] and maximal==summaries[target]['maximal_zero_masks'] and summaries[tid]['k']==summaries[target]['k'];bad=summaries[tid]['exchange_counterexample'];mappedbad=None
            if bad:
                I=a['maskmap'][bad['I']];J=a['maskmap'][bad['J']];extensions=[I|(1<<j) for j in range(9) if J>>j&1 and not I>>j&1];assert cases[target,I]['extra']==cases[target,J]['extra']==0 and I.bit_count()<J.bit_count() and all(cases[target,s]['extra']>0 for s in extensions);mappedbad=dict(I=I,J=J,extensions=extensions)
            assert (mappedbad is None)==(summaries[target]['exchange_counterexample'] is None);nonidentity+=a['p']!=list(range(9));rawdiff+=len(raw);cross.append(dict(group=g,source_tid=tid,target_tid=target,source_signature=signatures[tid],target_signature=signatures[target]));say(kind='image',group=g,source_tid=tid,target_tid=target,center_index_map=a['p'],mask_map=a['maskmap'],residual_edge_map=resmap,attachment_map=amap,source_signature_id=signatures[tid],target_signature_id=signatures[target],raw_order_disagreement_masks=raw,mapped_exchange=mappedbad,constraints_sha256_lf=constraint_hashes,mapped_residual_cover_sha256_lf=cover_hashes,mapped_full_cover_sha256_lf=full_hashes)
    signaturegroups=[dict(sid=sid,members=[t for t in sorted(ts) if signatures[t]==sid],orbit_ids=sorted({orbitof[t] for t in ts if signatures[t]==sid}),costs=list(sig)) for sid,sig in enumerate(signature_values)];outside=None
    for r in signaturegroups:
        for a in r['members']:
            for b in r['members']:
                if orbitof[a]!=orbitof[b] and outside is None:outside=dict(source_tid=a,target_tid=b,signature_id=r['sid'],source_orbit=orbitof[a],target_orbit=orbitof[b],scope='equal ordered cost arrays,outside this exhibited subgroup orbit;no larger-group nonisomorphism claim')
    say(kind='signature_relation',signature_groups=signaturegroups,cross_action_rows=cross,raw_order_mismatch=rawexample,equal_signature_outside_subgroup_orbit=outside,orbits_spanning_signatures=sum(len(r['ordered_signature_ids'])>1 for r in orbits),signatures_spanning_orbits=sum(len(r['orbit_ids'])>1 for r in signaturegroups))
    source=[0,1,2,3];target=[0,2,1,3];maskmap=[0,2,1,3];assert all(source[s]==target[maskmap[s]] for s in range(4)) and source!=target;say(kind='label_control',source_costs=source,target_costs=target,mask_map=maskmap,source_constraints=[[],[[2]],[[3],[4]],[[2],[3],[4]]],target_constraints=[[],[[3],[4]],[[2]],[[2],[3],[4]]],scope='auxiliary unit singleton-cover model;not arithmetic host')
    assert image_count==92160;say(kind='summary',T_choices=45,group_elements=4,T_images=180,activation_images=image_count,action_compositions=720,orbit_count=len(orbits),orbit_size_histogram=dict(Counter(r['size'] for r in orbits)),fixed_T_counts={str(g):len(v) for g,v in fixed.items()},ordered_signatures=17,nonidentity_center_maps=nonidentity,raw_order_disagreement_cases=rawdiff,orbits_spanning_signatures=sum(len(r['ordered_signature_ids'])>1 for r in orbits),signatures_spanning_orbits=sum(len(r['orbit_ids'])>1 for r in signaturegroups),baseline_histogram=dict(Counter(r['base_tau'] for r in ts.values())),nonmatroid_orbit=orbitof[8],nonmatroid_members=[t for t in sorted(ts) if summaries[t]['exchange_counterexample'] is not None],full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='finite explicit-subgroup orbit/activation transport;source minima inherited,not full-group/arithmetic extension/global recovery')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_all_T_orbits_io.py'))['run'](SELF,emit,{},'certificates')
