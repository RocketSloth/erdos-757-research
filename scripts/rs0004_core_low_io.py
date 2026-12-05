"""Only CLI/evidence I/O shared by construction, math check and coverage delta."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/rs0004_core_low_io.py'
DIRECTORY='audits/phase28-rs0004-core-low-arithmetic'
AUDIT=ROOT/DIRECTORY
PINS=DIRECTORY+'/input-pins.json'
PIN='1cd51f31b6d9422d903278c6f7bce05786ab66630a335eeef12b0a69ab464c61'
def lf(b):return b.replace(b'\r\n',b'\n')
def digest(b):return {'raw':sha256(b).hexdigest(),'lf':sha256(lf(b)).hexdigest()}
def run(program,emit,extra,stem,remaining=False):
    if not __debug__:raise SystemExit('Assertions must be enabled')
    parser=argparse.ArgumentParser(description=program)
    group=parser.add_mutually_exclusive_group()
    group.add_argument('--record',action='store_true')
    group.add_argument('--emit',action='store_true')
    args=parser.parse_args()
    assert digest((ROOT/PINS).read_bytes())['lf']==PIN
    pins=json.loads((ROOT/PINS).read_bytes())['sha256_lf']
    assert len(pins)==9 and not set(pins)&set(extra)
    pins.update(extra)
    files={p:digest((ROOT/p).read_bytes()) for p in (program,SELF,PINS,*pins)}
    for p,expected in pins.items():assert files[p]['lf']==expected,p
    if args.emit:
        emit()
        return
    log,manifest=AUDIT/(stem+'.jsonl'),AUDIT/(stem+'-manifest.json')
    gaps=AUDIT/'remaining-gaps.jsonl'
    targets=(log,manifest,gaps) if remaining else (log,manifest)
    if args.record and any(p.exists() for p in targets):parser.error('Refusing to overwrite evidence')
    argv=['-I','-B',program,'--emit']
    if not args.record:
        old=json.loads(manifest.read_bytes())
        assert old['argv_after_python']==argv and old['exit']==0
        assert {p:d['lf'] for p,d in files.items()}=={p:d['lf'] for p,d in old['sources_and_inputs'].items()}
    result=subprocess.run([sys.executable,*argv],cwd=ROOT,capture_output=True)
    if result.returncode or result.stderr:
        sys.stderr.buffer.write(result.stderr)
        raise SystemExit(result.returncode or 1)
    info={'research_source':'817c171f997f62960ea675a69a0991f313bfbebe','coverage_base':'5b61dea2f002d09826ec3281d6852a0f67b65e25',
          'executable':sys.executable,'python':sys.version,'argv_after_python':argv,'exit':result.returncode,
          'sources_and_inputs':files,'stdout':digest(result.stdout),'stderr':digest(result.stderr)}
    gap_bytes=b''.join(line+b'\n' for line in lf(result.stdout).splitlines() if json.loads(line).get('outcome')=='unmapped') if remaining else None
    if remaining:info['remaining_gaps']=digest(gap_bytes)
    if args.record:
        log.write_bytes(lf(result.stdout))
        if remaining:gaps.write_bytes(gap_bytes)
        manifest.write_text(json.dumps(info,sort_keys=True,indent=2)+'\n')
    else:
        assert lf(result.stdout)==lf(log.read_bytes()) and info['stdout']['lf']==old['stdout']['lf']
        if remaining:assert gap_bytes==lf(gaps.read_bytes()) and info['remaining_gaps']['lf']==old['remaining_gaps']['lf']
    print(result.stdout.splitlines()[-1].decode())
    print(program+' PASS: '+info['stdout']['lf'])
