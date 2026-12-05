#!/usr/bin/env python3
"""Bounded local construction and full CORE8-union certificates for rank4 block-branch."""
import argparse
from collections import Counter
from hashlib import sha256
from itertools import islice
import json
from pathlib import Path
import runpy
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/replay_rs0004_rank4_block_arithmetic.py'
DATA='scripts/rs0004_rank4_block_data.py'
KERNEL='scripts/audit_rs0002_core8.py'
INPUT='audits/phase28-rs0004/core-tree-rank4-block-branch.jsonl'
AUDIT=ROOT/'audits/phase28-rs0004-rank4-block-arithmetic'
PINS={DATA:'38916ce18e8b646f358093d03f511e3cea998017d024cf2998877d7d224307d0',
      KERNEL:'7639cbeb4b9cb4b1af597d42eef328eded7537e760eb9e2b11b713b56eb26d3c',
      INPUT:'99e6fc14adf0fecf4b25d8aef7657df84c8f3236a30ba961b402f876ea15694c'}
def lf(b):return b.replace(b'\r\n',b'\n')
def digest(b):return {'raw':sha256(b).hexdigest(),'lf':sha256(lf(b)).hexdigest()}
def emit():
    data=runpy.run_path(str(ROOT/DATA))
    kernel=runpy.run_path(str(ROOT/KERNEL))
    rows=data['inventory']()
    orbits=data['orbits'](rows)
    core_mid=(0,2,1,3,6)
    assert 'witness' in kernel['realize'](8,data['CORE'],[core_mid])
    results={}
    for orbit in orbits:
        rep=orbit['representative']
        host=data['local_host'](rows[rep])
        tried=0
        failures=Counter()
        result=None
        for mid in islice(kernel['oriented'](host),256):
            tried+=1
            attempt=kernel['realize'](28,host,[mid])
            if 'witness' in attempt:
                full_mid=core_mid+tuple(v+8 for v in attempt['witness']['mid'])
                full=kernel['realize'](36,data['full_host'](rows[rep]),[full_mid])
                assert 'witness' in full
                result={'status':'integer','tried':tried,'failures':dict(failures),
                        'local_witness':attempt['witness'],'full_witness':full['witness']}
                break
            failures.update(attempt['none'])
        if result is None:
            assert tried==256
            result={'status':'undecided','tried':tried,'failures':dict(failures)}
        results[rep]=result
        print(json.dumps({'kind':'orbit','representative':rep,'budget':256,'members':orbit['members'],
                          'result':result},sort_keys=True))
    counts=Counter()
    for orbit in orbits:
        rep=orbit['representative']
        result=results[rep]
        for member in orbit['members']:
            i=member['raw_row']
            perm=tuple(member['local_map_to_rep'])
            record={'kind':'host','raw_row':i,'representative':rep,'local_pairs':rows[i],
                    'local_map_to_rep':perm,'status':result['status']}
            if result['status']=='integer':
                full_perm=tuple(range(8))+tuple(v+8 for v in perm)
                inverse={v:i for i,v in enumerate(full_perm)}
                target_mids=dict(zip(data['full_host'](rows[rep]),result['full_witness']['mid'],strict=True))
                record['x']=[result['full_witness']['x'][full_perm[v]] for v in range(36)]
                record['mid']=[inverse[target_mids[tuple(sorted(full_perm[v] for v in edge))]] for edge in data['full_host'](rows[i])]
            counts[record['status']]+=1
            print(json.dumps(record,sort_keys=True))
    print(json.dumps({'kind':'summary','host_status_counts':dict(counts),'orbits':len(orbits),
                      'orientations_tested':sum(r['tried'] for r in results.values())},sort_keys=True))

def main():
    if not __debug__:raise SystemExit('Assertions must be enabled')
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument('--emit',action='store_true')
    mode.add_argument('--record',action='store_true')
    args=parser.parse_args()
    files={p:digest((ROOT/p).read_bytes()) for p in (SELF,*PINS)}
    for p,pin in PINS.items():assert files[p]['lf']==pin,p
    if args.emit:
        emit()
        return
    log,manifest=AUDIT/'search.jsonl',AUDIT/'search-manifest.json'
    if args.record and (log.exists() or manifest.exists()):parser.error('Refusing to overwrite evidence')
    argv=['-I','-B',SELF,'--emit']
    if not args.record:
        old=json.loads(manifest.read_bytes())
        assert old['argv_after_python']==argv and old['exit']==0
        assert {p:d['lf'] for p,d in files.items()}=={p:d['lf'] for p,d in old['sources_and_inputs'].items()}
    run=subprocess.run([sys.executable,*argv],cwd=ROOT,capture_output=True)
    if run.returncode or run.stderr:
        sys.stderr.buffer.write(run.stderr)
        raise SystemExit(run.returncode or 1)
    info={'source_commit':'817c171f997f62960ea675a69a0991f313bfbebe','argv_after_python':argv,
          'python':sys.version,'exit':run.returncode,'sources_and_inputs':files,
          'stdout':digest(run.stdout),'stderr':digest(run.stderr)}
    if args.record:
        AUDIT.mkdir(parents=True,exist_ok=True)
        log.write_bytes(lf(run.stdout))
        manifest.write_text(json.dumps(info,indent=2,sort_keys=True)+'\n')
    else:assert lf(run.stdout)==lf(log.read_bytes()) and info['stdout']['lf']==old['stdout']['lf']
    print(run.stdout.splitlines()[-1].decode())
    print('Rank4 block arithmetic replay PASS: '+info['stdout']['lf'])
if __name__=='__main__':main()
