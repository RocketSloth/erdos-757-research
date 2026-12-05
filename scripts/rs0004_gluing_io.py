"""Shared CLI/evidence I/O only for the affine-gluing proof audit."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/rs0004_gluing_io.py'
DIRECTORY='audits/phase28-rs0004-affine-gluing'
PINS=DIRECTORY+'/input-pins.json'
PIN='84f740cf0fba5a65f18a775b0aab6b66bceaa4e54f35c130cbedfe4262b8ebff'
def lf(b):return b.replace(b'\r\n',b'\n')
def digest(b):return {'raw':sha256(b).hexdigest(),'lf':sha256(lf(b)).hexdigest()}
def run(program,emit,extra,stem):
    if not __debug__:raise SystemExit('Assertions must be enabled')
    parser=argparse.ArgumentParser(description=program)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument('--record',action='store_true')
    mode.add_argument('--emit',action='store_true')
    args=parser.parse_args()
    assert digest((ROOT/PINS).read_bytes())['lf']==PIN
    pins=json.loads((ROOT/PINS).read_bytes())['sha256_lf']
    assert len(pins)==4 and not set(pins)&set(extra)
    pins.update(extra)
    files={p:digest((ROOT/p).read_bytes()) for p in (program,SELF,PINS,*pins)}
    for p,pin in pins.items():assert files[p]['lf']==pin,p
    if args.emit:
        emit()
        return
    directory=ROOT/DIRECTORY
    log,manifest=directory/(stem+'.jsonl'),directory/(stem+'-manifest.json')
    if args.record and any(p.exists() for p in (log,manifest)):parser.error('Refusing to overwrite evidence')
    argv=['-I','-B',program,'--emit']
    if not args.record:
        old=json.loads(manifest.read_bytes())
        assert old['argv_after_python']==argv and old['exit']==0
        assert {p:d['lf'] for p,d in files.items()}=={p:d['lf'] for p,d in old['sources_and_inputs'].items()}
    result=subprocess.run([sys.executable,*argv],cwd=ROOT,capture_output=True)
    if result.returncode or result.stderr:
        sys.stderr.buffer.write(result.stderr)
        raise SystemExit(result.returncode or 1)
    info={'research_source':'817c171f997f62960ea675a69a0991f313bfbebe','evidence_base':'7e7561f0eace1cde3127a71eafd4b16c6c445d79',
          'executable':sys.executable,'python':sys.version,'argv_after_python':argv,'exit':result.returncode,
          'sources_and_inputs':files,'stdout':digest(result.stdout),'stderr':digest(result.stderr)}
    if args.record:
        log.write_bytes(lf(result.stdout))
        manifest.write_text(json.dumps(info,sort_keys=True,indent=2)+'\n')
    else:assert lf(result.stdout)==lf(log.read_bytes()) and info['stdout']['lf']==old['stdout']['lf']
    print(result.stdout.splitlines()[-1].decode())
    print(program+' PASS: '+info['stdout']['lf'])
