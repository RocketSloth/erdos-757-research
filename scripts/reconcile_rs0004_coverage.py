#!/usr/bin/env python3
"""Identity/provenance ledger for stored RS0004 rows; not a new geometry solver."""
import argparse
from collections import Counter
from hashlib import sha256
from itertools import permutations,product
import json
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/reconcile_rs0004_coverage.py'
DIRECTORY='audits/phase28-rs0004-coverage'
AUDIT=ROOT/DIRECTORY
PINS=DIRECTORY+'/input-pins.json'
PIN='dae6772c98a8e211f2ea57ac9c2a0607e0d9910de3275959786205a23f70c788'
INVENTORY='audits/phase28-rs0004-rank4-star-arithmetic/next-coverage-inputs.json'
CLAW=((0,3,6),(0,1,2),(3,4,5),(6,7,8),(1,4,9),(2,7,9),(5,8,9))

def lf(data):return data.replace(b'\r\n',b'\n')
def digest(data):return {'raw':sha256(data).hexdigest(),'lf':sha256(lf(data)).hexdigest()}
def read(path):return [json.loads(line) for line in (ROOT/path).read_bytes().splitlines()]
def key(pairs):return tuple(tuple(p) for p in pairs)
def pair_key(row):return key(row['first_pairs']),key(row['second_pairs'])
def edgeset(edges):return set(map(frozenset,edges))
def host(table,row):
    residual=tuple(map(tuple,table['residual_edges']))
    if 'centers' in table:
        added=tuple(tuple(sorted((*p,c))) for field,c in zip(('first_pairs','second_pairs'),table['centers'],strict=True) for p in row[field])
    else:
        center=table.get('n_residual',1+max(v for e in residual for v in e))
        added=tuple(tuple(sorted((*p,center))) for p in row['pairs'])
    return residual+added
def inverse(p):
    assert sorted(p)==list(range(len(p)))
    return tuple(p.index(v) for v in range(len(p)))
def embedding(pattern,mapping,target):
    assert len(mapping)==len(set(mapping))==1+max(v for e in pattern for v in e)
    assert {frozenset(mapping[v] for v in e) for e in pattern}<=edgeset(target)
def certificate(arithmetic,edges):
    # Structural sanity only. Prior pinned geometry verifiers/CI validate APs
    # and all four-subsets; this reconciliation does not rerun that mathematics.
    n=1+max(v for e in edges for v in e)
    x,mid=arithmetic['x'],arithmetic['mid']
    assert len(x)==len(set(x))==n and all(type(v)is int for v in x)
    assert len(mid)==len(set(mid))==len(edges) and all(m in e for e,m in zip(edges,mid,strict=True))
def filter_reason(row):
    assert type(row['degree_capacity'])is bool
    if not row['degree_capacity']:return 'degree_capacity'
    if row.get('linear',True) is False:return 'linearity'
    assert 'full_f7_centers' in row and 'hereditary_failure' in row
    if row['full_f7_centers']:return 'full_F7'
    if row['hereditary_failure'] is not None:return 'hereditary'
    return None
def proof_summary(path,number,rank,counts):
    records=read(path)
    assert len(records)==number+1
    assert Counter(r['forced'] for r in records[:-1])==counts
    assert Counter(r['rank'] for r in records[:-1])=={rank:number}
    summary=records[-1]
    assert summary['orientations']==number and summary['failures']==dict(counts)
    return summary
def claw_map(target):
    # The ext-claw local blocks occupy14..22, with connector14,17,20.
    for ports in permutations((14,17,20)):
        for others in product(*(permutations((p+1,p+2)) for p in ports)):
            mapping=tuple(v for p,vs in zip(ports,others) for v in (p,*vs))+(23,)
            if {frozenset(mapping[v] for v in e) for e in CLAW}<=edgeset(target):return mapping
    raise AssertionError('No checked claw embedding')

def emit():
    inventory=json.loads((ROOT/INVENTORY).read_bytes())
    assert len(inventory['inputs'])==18 and sum(e['jsonl_records'] for e in inventory['inputs'])==58
    sources={e['path']:read(e['path']) for e in inventory['inputs']}
    assert all(len(sources[e['path']])==e['jsonl_records'] for e in inventory['inputs'])
    source=lambda name:sources['audits/phase28-rs0004/'+name]
    pair_tables=source('ext14-pairs.jsonl')
    prior={}
    def add(where,outcome,evidence):
        assert where not in prior,where
        prior[where]=(outcome,evidence)

    # Two-center certificates are indexed within their own admitted list.
    # Join by both labeled pair triples, never by an unrelated raw row index.
    for directory,roles in (('mixed-arithmetic',('IC','IE')),('internal-pairs',('II',))):
        path=f'audits/phase28-rs0004-{directory}/arithmetic.jsonl'
        records=read(path)
        independent={ (r.get('roles','II'),r['index']):r for r in read(f'audits/phase28-rs0004-{directory}/independent.jsonl') if 'index' in r }
        if directory=='internal-pairs':
            ppath='audits/phase28-rs0004-internal-pairs/orientation-obstructions.jsonl'
            summary=proof_summary(ppath,3232,14,Counter(collision=692,pair_sum=2540))
            negative={r['index']:r['map_to_45'] for r in summary['nonrealizable_rows']}
            pattern=host(pair_tables[0],records[45])
        for index,record in enumerate(records):
            role=record['roles']
            assert role in roles and record['index']==(index if role=='II' else sum(r['roles']==role for r in records[:index]))
            ti=('II','IC','IE').index(role)
            table=pair_tables[ti]
            matches=[j for j,row in enumerate(table['rows']) if pair_key(row)==pair_key(record)]
            assert len(matches)==1
            raw=matches[0]
            assert filter_reason(table['rows'][raw]) is None
            result=record['arithmetic']['status']
            info={'path':path,'record':index,'audit_index':record['index']}
            if result=='integer':
                certificate(record['arithmetic'],host(table,record))
                checked=independent[(role,record['index'])]
                assert checked['n']==len(record['arithmetic']['x']) and checked['m']==len(host(table,record))
                if role=='II':assert checked['arithmetic_status']=='integer'
                else:assert checked['roles']==role
                add(('ext14-pairs.jsonl',ti,raw),'integer',info)
            else:
                assert role=='II' and result=='undecided' and record['index'] in negative
                mapping=inverse(negative[record['index']])
                embedding(pattern,mapping,host(table,record))
                info.update(proof=ppath,pattern_to_source=mapping)
                add(('ext14-pairs.jsonl',ti,raw),'excluded',info)

    # The old rank-two exclusion is a16-point local restriction, not an
    # inference from nonrealizability of a larger EXT14 union.
    rank2=source('rank2.jsonl')[0]
    rpath='audits/phase28-rs0004-rank2-arithmetic/orientation-obstructions.jsonl'
    rsummary=proof_summary(rpath,4149,10,Counter(collision=432,pair_sum=3717))
    rowmaps={r['raw_row']:r['local_map_to_152'] for r in rsummary['nonrealizable_rows']}
    pattern=tuple(tuple(v-14 for v in e) for e in host(rank2,rank2['rows'][152])[8:])
    canonical,=read('audits/phase28-rs0004-rank2-arithmetic/arithmetic.jsonl')
    assert canonical['index']==152 and key(canonical['pairs'])==key(rank2['rows'][152]['pairs'])
    assert canonical['arithmetic']['status']=='impossible'
    assert len(rowmaps)==16
    for raw in sorted(rowmaps):
        assert rank2['rows'][raw]['arithmetic']['status']=='undecided'
        mapping=tuple(v+14 for v in inverse(rowmaps[raw]))
        embedding(pattern,mapping,host(rank2,rank2['rows'][raw]))
        add(('rank2.jsonl',0,raw),'excluded',{'path':rpath,'raw_row':raw,'pattern_to_source':mapping})

    # Five later internal-domain audits retain both raw identities and the
    # independently checked final status, including each forbidden embedding.
    first_claw_proof=None
    for label,filename in (('rank3-path','core-tree-rank3-path.jsonl'),('rank3-star','core-tree-rank3-star.jsonl'),
                           ('rank4-block','core-tree-rank4-block-branch.jsonl'),('rank4-path','core-tree-rank4-connector-path.jsonl'),
                           ('rank4-star','core-tree-rank4-connector-star.jsonl')):
        prefix=f'audits/phase28-rs0004-{label}-arithmetic/'
        construction={r['raw_row']:r for r in read(prefix+'search.jsonl') if r['kind']=='host'}
        checked=read(prefix+'independent.jsonl')
        proof=[r for r in checked if r.get('kind')=='claw_obstruction']
        assert len(proof)==282 and Counter(r['forced'] for r in proof)=={'collision':30,'pair_sum':252}
        assert all(r['rank']==7 for r in proof)
        if first_claw_proof is None:first_claw_proof=proof
        else:assert proof==first_claw_proof
        table=source(filename)[0]
        for index,record in enumerate(checked):
            if record.get('kind')!='classified_host':continue
            raw=record['raw_row']
            c=construction[raw]
            assert key(tuple(tuple(v+8 for v in p) for p in c['local_pairs']))==key(table['rows'][raw]['pairs'])
            status=record['status']
            info={'path':prefix+'independent.jsonl','record':index,'construction':prefix+'search.jsonl','raw_row':raw}
            if status=='integer':
                assert c['status']=='integer'
                certificate(c,host(table,table['rows'][raw]))
            else:
                assert status=='excluded' and c['status']=='undecided'
                mapping=tuple(v+8 for v in record['claw_to_local'])
                embedding(CLAW,mapping,host(table,table['rows'][raw]))
                info['claw_to_source']=mapping
            add((filename,0,raw),status,info)

    # Original followup certificates are aliases of eight original mixed rows.
    # Check actual mandatory-edge embeddings into the source host.
    claw=source('mixed.jsonl')[2]
    for index,record in enumerate(source('followup.jsonl')[0]['restricted_claw_negative_certificates']):
        matches=[j for j,r in enumerate(claw['rows']) if key(r['pairs'])==key(record['pairs'])]
        assert len(matches)==1 and record['status']=='impossible' and record['tried']==282
        raw=matches[0]
        mapping=claw_map(host(claw,claw['rows'][raw]))
        embedding(CLAW,mapping,host(claw,claw['rows'][raw]))
        add(('mixed.jsonl',2,raw),'excluded',{'path':'audits/phase28-rs0004/followup.jsonl','record':0,
                                         'certificate_index':index,'claw_to_source':mapping,
                                         'prior_complete_proof':'audits/phase28-rs0004-rank3-path-arithmetic/independent.jsonl'})

    # The first pair witness is an auxiliary alias, never an additional row.
    witness=source('followup.jsonl')[1]['first_integer_witness_only']
    witness_raw=[j for j,r in enumerate(pair_tables[0]['rows']) if pair_key(r)==pair_key(witness)]
    assert len(witness_raw)==1 and prior[('ext14-pairs.jsonl',0,witness_raw[0])][0]=='integer'
    records_out=[]
    rows_out=[]
    domains=[]
    used=set()
    totals=Counter()
    for path,tables in sources.items():
        name=Path(path).name
        for ti,table in enumerate(tables):
            label={k:table[k] for k in ('case','rank','representative','roles') if k in table}
            record={'kind':'source_record','path':path,'record':ti,'labels':label,
                    'classification':'canonical_row_table' if 'rows' in table else 'auxiliary_summary_or_projection',
                    'fields':sorted(table)}
            if name=='followup.jsonl' and ti==1:
                record['first_witness_alias']={'path':'audits/phase28-rs0004/ext14-pairs.jsonl','record':0,'raw_row':witness_raw[0]}
            records_out.append(record)
            if 'rows' not in table:continue
            counts=Counter()
            pair_ids=set()
            for raw,row in enumerate(table['rows']):
                identity=(name,ti,raw)
                labeled={k:row[k] for k in ('pairs','first_pairs','second_pairs') if k in row}
                pair_identity=json.dumps(labeled,sort_keys=True)
                assert pair_identity not in pair_ids
                pair_ids.add(pair_identity)
                reason=filter_reason(row)
                original=row.get('arithmetic',{}).get('status','untested')
                if reason:
                    assert identity not in prior and original=='untested'
                    outcome='filtered'
                    evidence={'filter':reason}
                elif identity in prior:
                    outcome,evidence=prior[identity]
                    used.add(identity)
                    assert original in ('untested','undecided')
                elif original=='integer':
                    certificate(row['arithmetic'],host(table,row))
                    outcome='integer'
                    evidence={'path':path,'record':ti,'raw_row':raw,'field':'arithmetic','origin':'embedded_source_certificate'}
                else:
                    assert original in ('untested','undecided')
                    outcome='unmapped'
                    evidence={'reason':'No exact labeled arithmetic certificate/exclusion link registered in this reconciliation.'}
                counts[outcome]+=1
                totals[outcome]+=1
                rows_out.append({'kind':'source_row','path':path,'record':ti,'raw_row':raw,'labels':label,
                                 'labeled_pairs':labeled,'original_arithmetic':original,'outcome':outcome,'evidence':evidence,
                                 'raw_row_sha256':sha256(json.dumps(row,sort_keys=True,separators=(',',':')).encode()).hexdigest()})
            domains.append({'kind':'domain_summary','path':path,'record':ti,'labels':label,'raw_rows':len(table['rows']),'outcomes':dict(counts)})
    assert used==set(prior)
    assert len(records_out)==58 and len(domains)==27 and len(rows_out)==4488
    assert totals=={'integer':952,'excluded':176,'unmapped':96,'filtered':3264},(dict(totals),domains)
    gaps=[r for r in rows_out if r['outcome']=='unmapped']
    assert Counter((r['path'],r['record']) for r in gaps)=={('audits/phase28-rs0004/core-tree-rank2.jsonl',1):32,
                                                         ('audits/phase28-rs0004/core-tree-rank2.jsonl',2):64}
    assert all(not any(v<8 for p in r['labeled_pairs']['pairs'] for v in p) for r in gaps)
    for record in records_out+rows_out+domains:print(json.dumps(record,sort_keys=True))
    print(json.dumps({'kind':'summary','source_files':18,'source_records':58,'row_tables':27,'auxiliary_records':31,
                      'row_instances':len(rows_out),'admitted_row_instances':1224,'outcomes':dict(totals),
                      'prior_linked_rows':len(prior),'new_geometry_or_exclusion_proofs':0},sort_keys=True))

def main():
    if not __debug__:raise SystemExit('Assertions must be enabled')
    parser=argparse.ArgumentParser(description=__doc__)
    group=parser.add_mutually_exclusive_group()
    group.add_argument('--record',action='store_true')
    group.add_argument('--emit',action='store_true')
    args=parser.parse_args()
    assert digest((ROOT/PINS).read_bytes())['lf']==PIN
    pins=json.loads((ROOT/PINS).read_bytes())['sha256_lf']
    assert len(pins)==36
    files={p:digest((ROOT/p).read_bytes()) for p in (SELF,PINS,*pins)}
    for p,expected in pins.items():assert files[p]['lf']==expected,p
    if args.emit:
        emit()
        return
    log,manifest,gaps=AUDIT/'ledger.jsonl',AUDIT/'manifest.json',AUDIT/'gaps.jsonl'
    if args.record and any(p.exists() for p in (log,manifest,gaps)):parser.error('Refusing to overwrite evidence')
    argv=['-I','-B',SELF,'--emit']
    if not args.record:
        old=json.loads(manifest.read_bytes())
        assert old['argv_after_python']==argv and old['exit']==0
        assert {p:d['lf'] for p,d in files.items()}=={p:d['lf'] for p,d in old['sources_and_inputs'].items()}
    run=subprocess.run([sys.executable,*argv],cwd=ROOT,capture_output=True)
    if run.returncode or run.stderr:
        sys.stderr.buffer.write(run.stderr)
        raise SystemExit(run.returncode or 1)
    gap_bytes=b''.join(line+b'\n' for line in lf(run.stdout).splitlines() if json.loads(line).get('outcome')=='unmapped')
    info={'research_source':'817c171f997f62960ea675a69a0991f313bfbebe','evidence_base':'df35f47c5b9fcd078dfbe8cde4d8170847ee97e1',
          'python':sys.version,'executable':sys.executable,'argv_after_python':argv,'exit':run.returncode,
          'sources_and_inputs':files,'stdout':digest(run.stdout),'stderr':digest(run.stderr),'gaps':digest(gap_bytes)}
    if args.record:
        log.write_bytes(lf(run.stdout))
        gaps.write_bytes(gap_bytes)
        manifest.write_text(json.dumps(info,sort_keys=True,indent=2)+'\n')
    else:
        assert lf(log.read_bytes())==lf(run.stdout) and info['stdout']['lf']==old['stdout']['lf']
        assert lf(gaps.read_bytes())==gap_bytes and info['gaps']['lf']==old['gaps']['lf']
    print(run.stdout.splitlines()[-1].decode())
    print('RS0004 coverage reconciliation PASS: '+info['stdout']['lf'])
if __name__=='__main__':main()
