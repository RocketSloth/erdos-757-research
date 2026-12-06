"""Immutable input/proof pins and evidence I/O only; no mathematics."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/rs0003_coupled_edge_io.py'
DIRECTORY='audits/phase28-rs0003-coupled-edge'
INPUT='audits/phase28-rs0003-bridge-penalties/next-coupled-port-edge-inputs.json'
INPUT_PIN='c26fbdf7f91655b1f913ed4608f0f8159151a9f5731cba18133773e438e54a08'
PROOF=DIRECTORY+'/PROOF.md'
PROOF_PIN='8621df272e3c01de01ca41f39492952e5b070cb82e324fe0f3f27560e85d50b0'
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
       'evidence_base':'a9436cd1e1a84de85a1e20ede80336960582fa79','executable':sys.executable,
       'python':sys.version,'argv_after_python':argv,'exit':result.returncode,
       'sources_and_inputs':files,'stdout':digest(result.stdout),'stderr':digest(result.stderr)}
    if args.record:
        log.write_bytes(lf(result.stdout));manifest.write_text(json.dumps(info,sort_keys=True,indent=2)+'\n')
    else:assert lf(result.stdout)==lf(log.read_bytes()) and info['stdout']['lf']==old['stdout']['lf']
    print(result.stdout.splitlines()[-1].decode());print(program+' PASS: '+info['stdout']['lf'])
