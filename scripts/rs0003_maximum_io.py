"""Immutable input/proof pins and evidence I/O only; no mathematics."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/rs0003_maximum_io.py'
DIRECTORY='audits/phase28-rs0003-maximum-nine'
INPUT='audits/phase28-rs0003-core8-exits/next-maximum-nine-inputs.json'
INPUT_PIN='e7c4d69f4a893a846fa9bbf3ad5283e6bf51b2c8998966bd19d12125f1d3ea0a'
PROOF=DIRECTORY+'/PROOF.md'
PROOF_PIN='84ede06d30c112b429ec94d25ffbf761d92bad9cc74f427f2729ca4b00ac5fd5'
def lf(data):return data.replace(b'\r\n',b'\n')
def digest(data):return {'raw':sha256(data).hexdigest(),'lf':sha256(lf(data)).hexdigest()}
def run(program,emit,extra,stem):
    if not __debug__:raise SystemExit('Assertions must be enabled')
    parser=argparse.ArgumentParser(description=program)
    mode=parser.add_mutually_exclusive_group();mode.add_argument('--record',action='store_true');mode.add_argument('--emit',action='store_true')
    args=parser.parse_args()
    assert digest((ROOT/INPUT).read_bytes())['lf']==INPUT_PIN
    pins=json.loads((ROOT/INPUT).read_bytes())['sha256_lf']
    assert len(pins)==6 and not set(pins)&set(extra)
    pins[PROOF]=PROOF_PIN;pins.update(extra)
    files={p:digest((ROOT/p).read_bytes()) for p in (program,SELF,INPUT,*pins)}
    for p,pin in pins.items():assert files[p]['lf']==pin,p
    if args.emit:emit();return
    directory=ROOT/DIRECTORY;log=directory/(stem+'.jsonl');manifest=directory/(stem+'-manifest.json')
    if args.record and any(p.exists() for p in (log,manifest)):parser.error('Refusing to overwrite evidence')
    argv=['-I','-B',program,'--emit']
    if not args.record:
        old=json.loads(manifest.read_bytes())
        assert old['argv_after_python']==argv and old['exit']==0
        assert {p:d['lf'] for p,d in files.items()}=={p:d['lf'] for p,d in old['sources_and_inputs'].items()}
    result=subprocess.run([sys.executable,*argv],cwd=ROOT,capture_output=True)
    if result.returncode or result.stderr:
        sys.stderr.buffer.write(result.stderr);raise SystemExit(result.returncode or 1)
    info={'research_source':'1d760097bc64a31928a030d7f1025eeaa0657998',
       'evidence_base':'6e4a6fcbce01ca46a1b6a2f5ad713dc12fb2750d','executable':sys.executable,
       'python':sys.version,'argv_after_python':argv,'exit':result.returncode,
       'sources_and_inputs':files,'stdout':digest(result.stdout),'stderr':digest(result.stderr)}
    if args.record:
        log.write_bytes(lf(result.stdout));manifest.write_text(json.dumps(info,sort_keys=True,indent=2)+'\n')
    else:assert lf(result.stdout)==lf(log.read_bytes()) and info['stdout']['lf']==old['stdout']['lf']
    print(result.stdout.splitlines()[-1].decode());print(program+' PASS: '+info['stdout']['lf'])
