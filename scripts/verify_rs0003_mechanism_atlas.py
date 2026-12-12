"""Separate direct-set envelopes and exact hitting-set recurrence; no producer mathematics."""
from pathlib import Path
from functools import lru_cache
from hashlib import sha256
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_mechanism_atlas_io import run
ROOT=Path(__file__).resolve().parents[1];D='audits/phase28-rs0003-mechanism-atlas'
def output(r):print(json.dumps(r,sort_keys=True,separators=(',',':')))
def main():
    def load(p):return [json.loads(s) for s in (ROOT/p).read_bytes().splitlines()]
    atlas=load(D+'/certificates.jsonl');original=load('audits/phase28-rs0003-all-maximum-cubes/certificates.jsonl')
    models={r['tid']:r for r in original if r['kind']=='maximum_T'};tables={r['tid']:r['costs'] for r in original if r['kind']=='T_summary'}
    source={(r['tid'],r['bits']):r for r in original if r['kind']=='case'};full=original[0]['full_edges'];union={};exact_count=0;extension_count=0;witness_count=0
    @lru_cache(None)
    def solve(edges):
        assert solve.cache_info().currsize<500000
        if not edges:return 0
        edge=min(edges,key=lambda e:(len(e),e))
        return 1+min(solve(tuple(e for e in edges if v not in e)) for v in edge)
    def exact(edges):
        # Independently split the incidence relation, then exact branch on one edge.
        remaining=[frozenset(e) for e in edges];components=[]
        while remaining:
            group=[remaining.pop()];vertices=set(group[0]);changed=True
            while changed:
                changed=False
                for e in remaining[:]:
                    if e&vertices:remaining.remove(e);group.append(e);vertices.update(e);changed=True
            components.append(group)
        total=0
        for group in components:
            minimal={e for e in group if not any(d<e for d in group)}
            total+=solve(tuple(sorted(tuple(sorted(e)) for e in minimal)))
        return total
    def pairs(tid,mask):
        T=models[tid]['T'];selected={T[i] for i in range(9) if mask&(2**i)}
        return [x['pair'] for a in models[tid]['attachment_maps'] if a['center'] in selected for x in a['incident']]
    def envelope(tid,mask):
        allowed={i for i in range(9) if mask&(2**i)};feasible=[];zero=[]
        for x,c in enumerate(tables[tid]):
            chosen={i for i in range(9) if x&(2**i)}
            if chosen<=allowed:
                feasible.append((len(chosen)-c,x))
                if c==0:zero.append((len(chosen),x))
        q=max(v for v,x in feasible);z=max(v for v,x in zero)
        return q,z,[x for v,x in feasible if v==q],[x for v,x in zero if v==z]
    def statecheck(tid,r):
        assert envelope(tid,r['mask'])==(r['Q'],r['rZ'],r['Q_attainers'],r['rZ_attainers'])
        assert r['center_labels']==[v for i,v in enumerate(models[tid]['T']) if r['mask']&(2**i)]
    for r in atlas:
        if r['kind']=='source_case':
            tid=r['tid'];mask=r['mask'];m=models[tid];edges=m['residual_edges']+pairs(tid,mask)
            value=exact(edges);assert value==r['tau']==m['base_tau']+tables[tid][mask]
            assert r['demand_pairs']==pairs(tid,mask) and r['credit']==mask.bit_count()-r['cost'] and r['cost']==tables[tid][mask]
            assert r['source_residual_cover']==source[tid,mask]['residual_cover'] and r['source_full_cover']==source[tid,mask]['full_cover']
            assert len(r['source_residual_cover'])==value and all(set(e)&set(r['source_residual_cover']) for e in edges)
            # Read original occurrence records independently, rather than trusting producer normalization.
            for o in r['source_occurrences']:
                row=load(o['path'])[o['record_index']];cover=row.get('residual_cover',row.get('saved_residual_cover'));fc=row.get('full_cover',row.get('saved_full_cover'))
                assert row['mask']==mask and row['tau']==value and row['cost']==tables[tid][mask] and row['credit']==r['credit']
                assert len(cover)==len(set(cover))==value and all(set(e)&set(cover) for e in edges)
                assert fc==sorted(set(cover)|(set(m['T'])-set(r['selected_centers']))) and all(set(e)&set(fc) for e in full)
                assert sha256((json.dumps(cover,separators=(',',':'))+'\n').encode()).hexdigest()==o['residual_cover_sha256_lf']
            union[tid,mask]=value;exact_count+=1;output(dict(kind='fresh_union_minimum',tid=tid,mask=mask,tau=value))
    mechanisms=[r for r in atlas if r['kind']=='mechanism'];assert len(mechanisms)==17
    rep=load('audits/phase28-rs0003-paid-factors/certificates.jsonl');expected={(r['tid'],m) for r in rep if r['kind']=='representative' for m in r['minimal_gap_masks']}
    assert {(r['tid'],r['mask']) for r in mechanisms}==expected
    for r in mechanisms:
        tid=r['tid'];mask=r['mask'];assert len(r['downward_states'])==2**mask.bit_count()
        for a in r['downward_states']:statecheck(tid,a);assert (tid,a['mask']) in union
        statecheck(tid,r['availability'])
        wanted={a for a in range(512) if a&~r['coupled_factor_mask']==0 and a&mask==mask}
        extensions=[a for a in atlas if a['kind']=='extension' and a['tid']==tid and a['minimal_mask']==mask]
        assert {a['mask'] for a in extensions}==wanted and len(extensions)==len(wanted)
        for a in extensions:
            statecheck(tid,a);assert a['gap']==a['Q']-a['rZ']
            assert a['minimal_Q_attainers_still_optimal']==sorted(set(a['Q_attainers'])&set(r['availability']['Q_attainers']))
            assert {w['selection'] for w in a['attainer_witnesses']}==set(a['Q_attainers']+a['rZ_attainers'])
            for w in a['attainer_witnesses']:
                s=w['selection'];original_case=source[tid,s]
                assert w['residual_cover']==original_case['residual_cover'] and w['full_cover']==original_case['full_cover']
                assert w['tau']==original_case['tau'] and w['cost']==tables[tid][s] and w['credit']==s.bit_count()-w['cost']
                assert len(w['residual_cover'])==w['tau'] and all(set(e)&set(w['residual_cover']) for e in models[tid]['residual_edges']+pairs(tid,s))
                assert all(set(e)&set(w['full_cover']) for e in full);witness_count+=1
            assert {p['from_selection'] for p in a['forced_selection_transport_probes']}==set(r['availability']['Q_attainers'])
            for p in a['forced_selection_transport_probes']:
                cover=source[tid,p['from_selection']]['residual_cover'];miss=[e for e in pairs(tid,a['mask']) if not set(e)&set(cover)]
                assert p['to_selection']==a['mask'] and p['missed_demand_pairs']==miss and p['feasible_as_selection_A']==(len(miss)==0)
            extension_count+=1
    assert envelope(0,14)[:2]==(2,1) and envelope(0,15)[:2]==(2,2)
    summary=atlas[-1];assert summary['distinct_union_minima']==exact_count and summary['extension_occurrences']==extension_count
    output(dict(kind='independent_summary',fresh_exact_union_minima=exact_count,extension_occurrences_checked=extension_count,attainer_witnesses_checked=witness_count,recurrence_cached_states=solve.cache_info().currsize,extension_minima_outside_union='Inherited pinned exact minima, not freshly recomputed',fresh_geometry=False,human_or_formal_acceptance=False))
if __name__=='__main__':run('scripts/verify_rs0003_mechanism_atlas.py',main,{'audits/phase28-rs0003-mechanism-atlas/certificates.jsonl':'46db11ff791178c02f429fe888c89ac3c0e27ef53dee483ca9acf03488cdaa07'},'independent')
