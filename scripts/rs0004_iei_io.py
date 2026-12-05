"""CLI and immutable evidence I/O only; no shared mathematical functions."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/rs0004_iei_io.py'
DIRECTORY='audits/phase28-rs0004-iei-triples'
PINS={
 'audits/phase28-rs0004/direct.jsonl':'3567ef2748cfec853476cfa28cbaa5328355ca4e19a12e22524d9f904445e481',
 'audits/phase28-rs0004/mixed.jsonl':'0dc59ebb0f37cd06c0abcc4230cd6887c01cadaa1d2ce8336b49f8752510f1fb',
 'audits/phase28-rs0004/ext14-pairs.jsonl':'7cf0c15313a54bdecd36196a3c21e2e0c8e161d21f2adce91286b246b07c8f68',
 'audits/phase28-rs0004-mixed-arithmetic/arithmetic.jsonl':'087a4d5315fcfb3ee1b3ecbfaf5d1240dc91f7ea1141537dd7a62385eb1c44d3',
 'scripts/audit_rs0002_core8.py':'7639cbeb4b9cb4b1af597d42eef328eded7537e760eb9e2b11b713b56eb26d3c',
 'scripts/independent_rs0004_mixed_arithmetic.py':'22d93d0185f298071e5887cda7cf13013b2e6f91fd51b0467876c0dd89f92cd8',
}
def lf(b):return b.replace(b'\r\n',b'\n')
def digest(b):return {'raw':sha256(b).hexdigest(),'lf':sha256(lf(b)).hexdigest()}
def run(program,emit,extra,stem):
    if not __debug__:raise SystemExit('Assertions must be enabled')
    parser=argparse.ArgumentParser(description=program)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument('--record',action='store_true')
    mode.add_argument('--emit',action='store_true')
    args=parser.parse_args()
    pins=PINS|extra
    assert not set(PINS)&set(extra)
    files={p:digest((ROOT/p).read_bytes()) for p in (program,SELF,*pins)}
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
    info={'research_source':'817c171f997f62960ea675a69a0991f313bfbebe','evidence_base':'693e1cefc0b2fdc0367b9acc1c11ff071f1c8b70',
          'executable':sys.executable,'python':sys.version,'argv_after_python':argv,'exit':result.returncode,
          'sources_and_inputs':files,'stdout':digest(result.stdout),'stderr':digest(result.stderr)}
    if args.record:
        directory.mkdir(parents=True,exist_ok=True)
        log.write_bytes(lf(result.stdout))
        manifest.write_text(json.dumps(info,sort_keys=True,indent=2)+'\n')
    else:assert lf(result.stdout)==lf(log.read_bytes()) and info['stdout']['lf']==old['stdout']['lf']
    print(result.stdout.splitlines()[-1].decode())
    print(program+' PASS: '+info['stdout']['lf'])
