"""Extract pinned mechanisms and test finite availability extensions; no imported mathematics."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_mechanism_atlas_io import run
R=Path(__file__).resolve().parents[1]
I='audits/phase28-rs0003-final-quadruples/next-mechanism-atlas-inputs.json'
ALL='audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl'
FACT='audits/phase28-rs0003-paid-factors/certificates.jsonl'
def read(p):return [json.loads(x) for x in (R/p).read_bytes().splitlines()]
def emit(r):print(json.dumps(r,sort_keys=True,separators=(',',':')))
def subs(m):return [s for s in range(512) if s&m==s]
def labels(t,m):return [v for i,v in enumerate(t) if m>>i&1]
def canonical(edges):
    a=sorted(set(sum(1<<v for v in e) for e in edges))
    return [e for e in a if not any(d!=e and d&e==d for d in a)]
def main():
    inp=json.loads((R/I).read_bytes());inv=json.loads((R/inp['inventory_path']).read_bytes())
    rows=read(ALL);full=rows[0]['full_edges'];models={r['tid']:r for r in rows if r['kind']=='maximum_T'}
    cases={(r['tid'],r['bits']):r for r in rows if r['kind']=='case'}
    costs={r['tid']:r['costs'] for r in rows if r['kind']=='T_summary'}
    reps={r['tid']:r for r in read(FACT) if r['kind']=='representative'}
    keys=sorted((r['tid'],m) for r in reps.values() for m in r['minimal_gap_masks'])
    assert sorted((e['tid'],e['mask']) for e in inv['entries'])==keys and len(keys)==17
    def demands(tid,m):
        return [a['pair'] for i,d in enumerate(models[tid]['attachment_maps']) if m>>i&1 for a in d['incident']]
    def state(tid,m):
        c=costs[tid];ss=subs(m);q=max(s.bit_count()-c[s] for s in ss);z=max(s.bit_count() for s in ss if c[s]==0)
        return dict(mask=m,center_labels=labels(models[tid]['T'],m),Q=q,rZ=z,Q_attainers=[s for s in ss if s.bit_count()-c[s]==q],rZ_attainers=[s for s in ss if c[s]==0 and s.bit_count()==z])
    def check(tid,m,rc,fc,tau,cost,credit,ch):
        model=models[tid];T=model['T'];pairs=demands(tid,m);edges=model['residual_edges']+pairs
        assert tau==model['base_tau']+cost==cases[tid,m]['tau'] and cost==costs[tid][m] and credit==m.bit_count()-cost
        assert len(rc)==len(set(rc))==tau and not set(rc)&set(T)
        assert sorted(set(rc)|(set(T)-set(labels(T,m))))==fc and len(fc)==9+model['base_tau']-credit
        assert all(set(e)&set(rc) for e in edges) and all(set(e)&set(fc) for e in full)
        digest=sha256((json.dumps(canonical(edges),separators=(',',':'))+'\n').encode()).hexdigest()
        assert digest==ch==cases[tid,m]['constraints_sha256_lf']
        return dict(tid=tid,mask=m,selected_centers=labels(T,m),demand_pairs=pairs,constraints_sha256_lf=ch,tau=tau,cost=cost,credit=credit,residual_cover=rc,full_cover=fc)
    emit(dict(kind='setup',input=I,source_base='f4733b77c9b8ea42e146a4a7798a218154a85b6c',source_pin_count=34,minimal_keys=keys,minima_status='Inherited pinned exact minima; fresh union recertification is in independent.jsonl',geometry='Inherited, not rerun; no fresh arithmetic-realizability claim'))
    occurrences={};extracted={};normalized={};availability_checks=0;literal_checks=0
    for path in sorted(set(e['certificate'] for e in inv['entries'])):
        current=None
        for index,r in enumerate(read(path)):
            if r['kind'] in ['model','setup'] and 'tid' in r:
                current=r['tid'];m=models[current]
                for field in ['T','residual_edges','attachment_maps','vertices']:
                    if field in r:assert r[field]==m[field],(path,index,field)
            if 'full_edges' in r:assert r['full_edges']==full
            tid=r.get('tid',current)
            if r['kind'] in ['slice_case','cover_witness']:
                mask=r['mask'];rc=r.get('residual_cover',r.get('saved_residual_cover'));fc=r.get('full_cover',r.get('saved_full_cover'))
                q=check(tid,mask,rc,fc,r['tau'],r['cost'],r['credit'],r['constraints_sha256_lf']);literal_checks+=1
                assert r['selected_centers']==q['selected_centers']
                key=(tid,mask);signature={k:v for k,v in q.items() if k not in ['residual_cover','full_cover']}
                if key in normalized:assert normalized[key]==signature
                normalized[key]=signature;extracted.setdefault((path,tid),{})[mask]=q
                occurrences.setdefault(key,[]).append(dict(path=path,record_index=index,residual_cover_sha256_lf=sha256((json.dumps(rc,separators=(',',':'))+'\n').encode()).hexdigest()))
            states=[r] if r['kind']=='availability' else r.get('states',[]) if r['kind']=='controls_and_availability' else []
            for a in states:
                q=state(tid,a['mask'])
                for f in ['Q','rZ','Q_attainers','rZ_attainers']:assert a[f]==q[f],(path,index,f)
                availability_checks+=1
    for (tid,mask),sources in sorted(occurrences.items()):
        r=normalized[tid,mask];original=cases[tid,mask]
        check(tid,mask,original['residual_cover'],original['full_cover'],original['tau'],original['extra'],original['credit'],original['constraints_sha256_lf'])
        emit(dict(kind='source_case',**r,source_residual_cover=original['residual_cover'],source_full_cover=original['full_cover'],source_occurrences=sources,minimum_status='Inherited; independent checker recertifies this union key'))
    extension_hist=Counter();changed_hist=Counter();ext_count=0;transport_failures=0
    for entry in inv['entries']:
        tid=entry['tid'];mask=entry['mask'];base=state(tid,mask);model=models[tid];T=model['T'];p=entry['certificate']
        assert set(subs(mask))<=set(extracted[p,tid]),(tid,mask)
        assert base['Q']>base['rZ'] and all(state(tid,s)['Q']==state(tid,s)['rZ'] for s in subs(mask) if s!=mask)
        original=next(s for s in reps[tid]['minimal_coalitions'] if s['mask']==mask)
        for f in ['center_labels','Q','rZ']:assert base[f]==original[f]
        for f in ['Q_attainers','rZ_attainers']:assert base[f]==[s['mask'] for s in original[f]]
        domains=[f for f in reps[tid]['factors'] if mask&~sum(1<<i for i in f['indices'])==0 and f['gap_masks']]
        assert len(domains)==1;factor=domains[0];B=sum(1<<i for i in factor['indices'])
        for s in subs(B):
            local=sum(1<<j for j,i in enumerate(factor['indices']) if s>>i&1)
            assert factor['costs'][local]==costs[tid][s]
        source_covers={str(s):cases[tid,s]['residual_cover'] for s in base['Q_attainers']}
        emit(dict(kind='mechanism',tid=tid,mask=mask,T=T,proof=entry['proof'],certificate=p,independent=entry['independent'],review_pr=entry['review_pr'],availability=base,downward_states=[state(tid,s) for s in subs(mask)],coupled_factor_indices=factor['indices'],coupled_factor_mask=B,minimal_Q_saved_covers=source_covers))
        for A in subs(B):
            if A&mask!=mask:continue
            a=state(tid,A);gap=a['Q']-a['rZ'];extension_hist[str(gap)]+=1
            retained=sorted(set(a['Q_attainers'])&set(base['Q_attainers']));changed=not bool(retained);changed_hist[str(changed)]+=1
            probes=[]
            for s in base['Q_attainers']:
                cover=cases[tid,s]['residual_cover'];miss=[pair for pair in demands(tid,A) if not set(pair)&set(cover)]
                candidate=sorted(set(cover)|(set(T)-set(labels(T,A))))
                assert bool(miss)==any(not set(e)&set(candidate) for e in full)
                probes.append(dict(from_selection=s,to_selection=A,missed_demand_pairs=miss,feasible_as_selection_A=not bool(miss),candidate_size=len(candidate)))
                transport_failures+=bool(miss)
            witnesses=[]
            for selection in sorted(set(a['Q_attainers']+a['rZ_attainers'])):
                r=cases[tid,selection];check(tid,selection,r['residual_cover'],r['full_cover'],r['tau'],r['extra'],r['credit'],r['constraints_sha256_lf'])
                witnesses.append(dict(selection=selection,residual_cover=r['residual_cover'],full_cover=r['full_cover'],tau=r['tau'],cost=r['extra'],credit=r['credit'],constraints_sha256_lf=r['constraints_sha256_lf']))
            emit(dict(kind='extension',tid=tid,minimal_mask=mask,**a,gap=gap,minimal_Q_attainers_still_optimal=retained,forced_selection_transport_probes=probes,attainer_witnesses=witnesses,minima_status='Inherited exact source minima; envelope freshly enumerated'))
            ext_count+=1
    assert state(0,14)['Q']==state(0,15)['Q']==2 and state(0,14)['rZ']==1 and state(0,15)['rZ']==2
    emit(dict(kind='summary',mechanisms=17,source_files=10,nested_pins=34,literal_occurrences=literal_checks,distinct_union_minima=len(occurrences),duplicated_keys=sum(len(v)>1 for v in occurrences.values()),availability_source_checks=availability_checks,extension_occurrences=ext_count,extension_gap_histogram=dict(extension_hist),changed_minimal_Q_histogram=dict(changed_hist),forced_selection_transport_failures=transport_failures,universal_recovery_proved=False,assignments_complete=False))
if __name__=='__main__':run('scripts/construct_rs0003_mechanism_atlas.py',main,{},'certificates')
