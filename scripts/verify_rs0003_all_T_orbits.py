#!/usr/bin/env python3
"""Independent direct action/union-find orbits and named-set witness images."""
from pathlib import Path
from hashlib import sha256
from itertools import combinations
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_all_T_orbits.py';MAPS='audits/phase28-rs0003-branch-transport/certificates.jsonl';ALL='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl';CERT='audits/phase28-rs0003-all-T-orbits/certificates.jsonl';CERT_PIN='d56369da01a7fddc55d4b98c21b18ee840051b632fe03d23416381085b1b5dd6'
def say(**r):print(json.dumps(r,sort_keys=True))
def fingerprint(x):return sha256((json.dumps(x,separators=(',',':'))+'\n').encode()).hexdigest()
def normalize(E):
    unique={frozenset(e) for e in E};return tuple(sorted((tuple(sorted(e)) for e in unique if not any(f<e for f in unique))))
def int_edges(E):return tuple(sorted(sum(1<<v for v in e) for e in E))
def subsets(V):
    for k in range(len(V)+1):yield from combinations(V,k)
def emit():
    data=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];setup=data[0];orbits=[r for r in data if r['kind']=='orbit'];images={(r['group'],r['source_tid']):r for r in data if r['kind']=='image'};relation=next(r for r in data if r['kind']=='signature_relation');summary=data[-1];md=[json.loads(s) for s in (ROOT/MAPS).read_bytes().splitlines()];maps={r['tid']:r['point_map'] for r in md if r['kind']=='map'};group=next(r for r in md if r['kind']=='group')['composition'];src=[json.loads(s) for s in (ROOT/ALL).read_bytes().splitlines()];old=src[0];full=old['full_edges'];ts={r['tid']:r for r in src if r['kind']=='maximum_T'};cases={(r['tid'],r['bits']):r for r in src if r['kind']=='case'};summaries={r['tid']:r for r in src if r['kind']=='T_summary'};G=sorted(maps);assert G==[5,6,7,8] and setup['group_ids']==G and setup['group_composition']==group and setup['point_maps']=={str(g):p for g,p in maps.items()} and setup['full_edges']==full and len(ts)==45 and len(cases)==23040 and set(images)=={(g,t) for g in G for t in ts};edgefamily={frozenset(e) for e in full}
    assert maps[8]==list(range(101)) and len({tuple(p) for p in maps.values()})==4
    for g in G:assert len(maps[g])==len(set(maps[g]))==101 and set(maps[g])==set(range(101)) and {frozenset(maps[g][v] for v in e) for e in full}==edgefamily
    for g in G:
        for h in G:assert all(maps[group[str((g,h))]][v]==maps[g][maps[h][v]] for v in range(101))
    models={};meta=[]
    for tid,q in sorted(ts.items()):
        T=q['T'];res=[e for e in full if not any(t in e for t in T)];attachments=[]
        for t in T:
            incident=[dict(edge_index=i,edge=e,pair=sorted(v for v in e if v!=t)) for i,e in enumerate(full) if t in e];assert len(incident)==3;attachments.append(dict(center=t,incident=incident))
        assert q['residual_edges']==res and q['attachment_maps']==attachments and q['vertices']==sorted(set(range(101))-set(T));meta.append(dict(tid=tid,T=T,base_tau=q['base_tau'],k=summaries[tid]['k'],nonmatroid=summaries[tid]['exchange_counterexample'] is not None));demands={a['center']:[d['pair'] for d in a['incident']] for a in attachments}
        for S in subsets(T):
            s=sum(1<<T.index(t) for t in S);E=normalize([*res,*(e for t in S for e in demands[t])]);r=cases[tid,s];C=r['residual_cover'];FC=r['full_cover'];assert len(C)==len(set(C))==r['tau'] and set(C)<=set(q['vertices']) and all(set(e)&set(C) for e in E) and FC==sorted(set(C)|(set(T)-set(S))) and all(set(e)&set(FC) for e in full) and r['extra']==r['tau']-q['base_tau'] and r['credit']==len(S)-r['extra'] and fingerprint(int_edges(E))==r['constraints_sha256_lf'];models[tid,s]=E
    assert setup['T_rows']==meta;action={};perms={};maskmaps={};fixed={g:[] for g in G};parent={t:t for t in ts}
    def find(t):
        while parent[t]!=t:parent[t]=parent[parent[t]];t=parent[t]
        return t
    def union(a,b):
        a,b=find(a),find(b)
        if a!=b:parent[max(a,b)]=min(a,b)
    for tid,q in sorted(ts.items()):
        for g in G:
            mapped={maps[g][t] for t in q['T']};matches=[u for u,b in ts.items() if set(b['T'])==mapped];assert len(matches)==1;u=matches[0];p=tuple(next(j for j,t in enumerate(ts[u]['T']) if t==maps[g][v]) for v in q['T']);mm=[]
            for s in range(512):
                selected=[q['T'][j] for j in range(9) if s>>j&1];image={maps[g][v] for v in selected};mm.append(sum(1<<j for j,v in enumerate(ts[u]['T']) if v in image))
            assert sorted(mm)==list(range(512)) and all(s.bit_count()==mm[s].bit_count() for s in range(512));action[g,tid]=u;perms[g,tid]=p;maskmaps[g,tid]=mm;union(tid,u)
            if u==tid:fixed[g].append(tid)
    components={}
    for t in ts:components.setdefault(find(t),[]).append(t)
    partition=sorted(sorted(v) for v in components.values());assert [r['members'] for r in orbits]==partition;orbitof={t:i for i,C in enumerate(partition) for t in C};costs={t:tuple(cases[t,s]['extra'] for s in range(512)) for t in ts};values=sorted(set(costs.values()));sid={t:values.index(costs[t]) for t in ts};assert len(values)==17 and setup['orbit_count']==len(partition) and setup['ordered_signature_count']==17 and setup['fixed_T']=={str(g):v for g,v in fixed.items()}
    for i,C in enumerate(partition):
        r=orbits[i];stabilizers={str(t):[g for g in G if action[g,t]==t] for t in C};assert all(sorted({action[g,t] for g in G})==C and len(C)*len(stabilizers[str(t)])==4 for t in C);expected=dict(kind='orbit',oid=i,representative=C[0],members=C,size=len(C),stabilizers=stabilizers,baselines=sorted({ts[t]['base_tau'] for t in C}),k=sorted({summaries[t]['k'] for t in C}),ordered_signature_ids=sorted({sid[t] for t in C}),nonmatroid_members=[t for t in C if summaries[t]['exchange_counterexample'] is not None]);assert r==expected and len(r['baselines'])==len(r['k'])==1;say(kind='orbit_checked',oid=i,members=C,stabilizer_size=len(stabilizers[str(C[0])]))
    assert sum(map(len,fixed.values()))==4*len(partition);composition_checks=0
    for t in ts:
        for g in G:
            for h in G:
                c=group[str((g,h))];mid=action[h,t];assert action[c,t]==action[g,mid] and perms[c,t]==tuple(perms[g,mid][perms[h,t][j]] for j in range(9));composition_checks+=1
    count=nonidentity=rawdiff=0;first_mismatch=None;cross=[]
    for tid,q in sorted(ts.items()):
        for g in G:
            r=images[g,tid];u=action[g,tid];p=perms[g,tid];mm=maskmaps[g,tid];assert r['target_tid']==u and r['center_index_map']==list(p) and r['mask_map']==mm and r['source_signature_id']==sid[tid] and r['target_signature_id']==sid[u];target=ts[u];assert target['base_tau']==q['base_tau'];targetres=[frozenset(e) for e in target['residual_edges']];resmap=[targetres.index(frozenset(maps[g][v] for v in e)) for e in q['residual_edges']];assert r['residual_edge_map']==resmap;sourceattachments=[dict(center=a['center'],**d) for a in q['attachment_maps'] for d in a['incident']];targetattachments=[dict(center=a['center'],**d) for a in target['attachment_maps'] for d in a['incident']];amap=[]
            for a in sourceattachments:
                b=next(b for b in targetattachments if b['center']==maps[g][a['center']] and set(b['pair'])=={maps[g][v] for v in a['pair']});amap.append(dict(source_center=a['center'],source_edge=a['edge_index'],target_center=b['center'],target_edge=b['edge_index']))
            assert amap==r['attachment_map'];raw=[];ch=[];rh=[];fh=[]
            for s in range(512):
                s2=mm[s];a=cases[tid,s];b=cases[u,s2];E=tuple(sorted(tuple(sorted(maps[g][v] for v in e)) for e in models[tid,s]));assert E==models[u,s2] and a['tau']==b['tau'] and a['extra']==b['extra'] and a['credit']==b['credit'];C=sorted(maps[g][v] for v in a['residual_cover']);FC=sorted(maps[g][v] for v in a['full_cover']);assert len(C)==len(set(C))==b['tau'] and set(C)<=set(target['vertices']) and all(set(e)&set(C) for e in E);selected={target['T'][j] for j in range(9) if s2>>j&1};assert FC==sorted(set(C)|(set(target['T'])-selected)) and len(FC)==9-len(selected)+b['tau'] and all(set(e)&set(FC) for e in full);ch.append(fingerprint(int_edges(E)));rh.append(fingerprint(C));fh.append(fingerprint(FC));count+=1
                if a['extra']!=cases[u,s]['extra']:
                    raw.append(s)
                    if first_mismatch is None:first_mismatch=dict(group=g,source_tid=tid,target_tid=u,source_bits=s,correct_target_bits=s2,source_extra=a['extra'],naive_target_extra=cases[u,s]['extra'],correct_target_extra=b['extra'])
            assert r['constraints_sha256_lf']==ch and r['mapped_residual_cover_sha256_lf']==rh and r['mapped_full_cover_sha256_lf']==fh and r['raw_order_disagreement_masks']==raw;nonidentity+=p!=tuple(range(9));rawdiff+=len(raw);cross.append(dict(group=g,source_tid=tid,target_tid=u,source_signature=sid[tid],target_signature=sid[u]));ss=summaries[tid];tt=summaries[u]
            for name in ['zero_masks','minimal_costly_masks','maximal_zero_masks']:assert sorted(mm[s] for s in ss[name])==tt[name]
            assert ss['k']==tt['k'];bad=ss['exchange_counterexample'];mb=r['mapped_exchange'];assert (bad is None)==(mb is None)==(tt['exchange_counterexample'] is None)
            if bad:
                I,J=mm[bad['I']],mm[bad['J']];ext=[I|(1<<j) for j in range(9) if J>>j&1 and not I>>j&1];assert mb==dict(I=I,J=J,extensions=ext) and cases[u,I]['extra']==cases[u,J]['extra']==0 and I.bit_count()<J.bit_count() and all(cases[u,s]['extra']>0 for s in ext)
            say(kind='image_checked',group=g,source_tid=tid,target_tid=u,masks=512,raw_disagreements=len(raw),nonidentity_center_order=p!=tuple(range(9)))
    siggroups=[dict(sid=i,members=[t for t in sorted(ts) if sid[t]==i],orbit_ids=sorted({orbitof[t] for t in ts if sid[t]==i}),costs=list(sig)) for i,sig in enumerate(values)];outside=None
    for r in siggroups:
        for a in r['members']:
            for b in r['members']:
                if orbitof[a]!=orbitof[b] and outside is None:outside=dict(source_tid=a,target_tid=b,signature_id=r['sid'],source_orbit=orbitof[a],target_orbit=orbitof[b],scope='equal ordered cost arrays,outside this exhibited subgroup orbit;no larger-group nonisomorphism claim')
    os=sum(len({sid[t] for t in C})>1 for C in partition);so=sum(len(r['orbit_ids'])>1 for r in siggroups);assert relation['signature_groups']==siggroups and relation['cross_action_rows']==cross and relation['raw_order_mismatch']==first_mismatch and relation['equal_signature_outside_subgroup_orbit']==outside and relation['orbits_spanning_signatures']==os and relation['signatures_spanning_orbits']==so
    ctl=next(r for r in data if r['kind']=='label_control');assert ctl['mask_map']==[0,2,1,3]
    for prefix in ['source','target']:
        costs2=[]
        for E in ctl[prefix+'_constraints']:
            value=next(len(C) for C in subsets([2,3,4]) if all(set(e)&set(C) for e in E));costs2.append(value)
        assert ctl[prefix+'_costs']==costs2
    assert ctl['source_costs']!=ctl['target_costs'] and all(ctl['source_costs'][s]==ctl['target_costs'][ctl['mask_map'][s]] for s in range(4))
    expected=dict(T_choices=45,group_elements=4,T_images=180,activation_images=count,action_compositions=composition_checks,orbit_count=len(partition),orbit_size_histogram={str(k):v for k,v in Counter(map(len,partition)).items()},fixed_T_counts={str(g):len(v) for g,v in fixed.items()},ordered_signatures=17,nonidentity_center_maps=nonidentity,raw_order_disagreement_cases=rawdiff,orbits_spanning_signatures=os,signatures_spanning_orbits=so,baseline_histogram={str(k):v for k,v in Counter(q['base_tau'] for q in ts.values()).items()},nonmatroid_orbit=orbitof[8],nonmatroid_members=[t for t in sorted(ts) if summaries[t]['exchange_counterexample'] is not None]);assert count==92160 and composition_checks==720 and all(summary[k]==v for k,v in expected.items());say(kind='summary',**expected,full_tau=31,maximumT=9,W=2821,full_ledger=5642,scope='independent direct action/union-find/named-set constraint and witness transport audit;source minima inherited,not full-group/human/formal certification')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_all_T_orbits_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
