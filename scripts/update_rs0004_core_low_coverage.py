#!/usr/bin/env python3
"""Apply exactly96 freshly verified labeled links to the preserved PR28 ledger."""
from collections import Counter,defaultdict
from hashlib import sha256
import json
from pathlib import Path
import runpy
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/update_rs0004_core_low_coverage.py'
IO='scripts/rs0004_core_low_io.py'
IO_PIN='2edcb77cd55f5f25f34b6d154980e063d8eb0cff75a1e40fb61fe6c1b667154e'
OLD='audits/phase28-rs0004-coverage/ledger.jsonl'
PREFIX='audits/phase28-rs0004-core-low-arithmetic/'
CERT=PREFIX+'certificates.jsonl'
VERIFY=PREFIX+'independent.jsonl'
EXTRA={CERT:'b3351f67852df58e0d77836e098978c56fd34efd575dcf5b32a7386c9b806e04',
       VERIFY:'d1aced3cae4be2da242574c8f98d31a24246ff1a2e7d9e8f95942ffc3627a8d9'}
def read(path):return [json.loads(line) for line in (ROOT/path).read_bytes().splitlines()]
def identity(r,source=False):return (r['source_path'] if source else r['path'],r['record'],r['raw_row'])
def emit():
    old=read(OLD)
    assert len(old)==4574 and old[-1]['outcomes']=={'excluded':176,'filtered':3264,'integer':952,'unmapped':96}
    certificates={identity(r,True):(i,r) for i,r in enumerate(read(CERT)) if r['kind']=='host'}
    checks={identity(r,True):(i,r) for i,r in enumerate(read(VERIFY)) if r['kind']=='classified_host'}
    assert len(certificates)==len(checks)==96 and set(certificates)==set(checks)
    replacement={}
    domains=defaultdict(Counter)
    totals=Counter()
    changed=Counter()
    unchanged=0
    for original in old:
        if original['kind']!='source_row':continue
        row=original
        key=identity(row)
        if row['outcome']=='unmapped':
            ci,c=certificates[key]
            vi,v=checks[key]
            assert c['pairs']==row['labeled_pairs']['pairs'] and c['rank']==row['labels']['rank']
            assert c['raw_row_sha256']==row['raw_row_sha256'] and c['status']==v['status']
            assert v['status'] in ('integer','excluded')
            row=dict(original,outcome=v['status'],evidence={'path':CERT,'record':ci,'verification':VERIFY,
                     'verification_record':vi,'origin':'checked_coordinate_restriction' if v['status']=='integer' else 'checked_local_forbidden_embedding'})
            assert {k:val for k,val in original.items() if k not in ('outcome','evidence')}=={k:val for k,val in row.items() if k not in ('outcome','evidence')}
            changed[v['status']]+=1
            replacement[key]=row
        else:unchanged+=1
        domains[(row['path'],row['record'])][row['outcome']]+=1
        totals[row['outcome']]+=1
    assert set(replacement)==set(certificates) and changed=={'integer':72,'excluded':24}
    assert unchanged==4392 and totals=={'filtered':3264,'integer':1024,'excluded':200}
    domain_changes=0
    for original in old:
        result=original
        if original['kind']=='source_row':result=replacement.get(identity(original),original)
        elif original['kind']=='domain_summary':
            counts=dict(domains[(original['path'],original['record'])])
            if counts!=original['outcomes']:
                domain_changes+=1
                assert original['path']=='audits/phase28-rs0004/core-tree-rank2.jsonl' and original['record'] in (1,2)
                result=dict(original,outcomes=counts)
        elif original['kind']=='summary':
            assert domain_changes==2
            result=dict(original,outcomes={**dict(totals),'unmapped':0},linked_admitted_row_instances=1224,
                        new_integer_restrictions=72,new_local_exclusions=24,new_arithmetic_links=96,
                        previous_ledger=OLD,previous_ledger_sha256_lf='0b046745e846d78b07c017dc79668eba969a7c1c83c5c46c4396acf6583b1eb2')
            del result['new_geometry_or_exclusion_proofs']
        print(json.dumps(result,sort_keys=True))
if __name__=='__main__':
    assert sha256((ROOT/IO).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==IO_PIN
    runpy.run_path(str(ROOT/IO))['run'](SELF,emit,EXTRA,'coverage',remaining=True)
