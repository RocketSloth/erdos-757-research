"""Immutable source/proof pins and CLI/evidence I/O only, no mathematics."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/rs0004_refined_io.py'
DIRECTORY='audits/phase28-rs0004-refined-families'
INVENTORY='audits/phase28-rs0004-iei-triples/next-refined-family-inputs.json'
INVENTORY_PIN='7f2d5ba91a9c0e252e5771976a1bb21a69e5d0beb03a6fe6c49cc31cdb2e846e'
PROOF=DIRECTORY+'/PROOF.md'
PROOF_PIN='aa6e9425251d89ff01750d0d2ace1ac4ce51d0ec0eb5a3ae24d56574e9af6e4d'
LIB='scripts/independent_rs0004_mixed_arithmetic.py'
LIB_PIN='22d93d0185f298071e5887cda7cf13013b2e6f91fd51b0467876c0dd89f92cd8'
def lf(b):return b.replace(b'\r\n',b'\n')
def digest(b):return {'raw':sha256(b).hexdigest(),'lf':sha256(lf(b)).hexdigest()}
def run(program,emit,extra,stem):
    if not __debug__:raise SystemExit('Assertions must be enabled')
    parser=argparse.ArgumentParser(description=program)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument('--record',action='store_true')
    mode.add_argument('--emit',action='store_true')
    args=parser.parse_args()
    assert digest((ROOT/INVENTORY).read_bytes())['lf']==INVENTORY_PIN
    pins=json.loads((ROOT/INVENTORY).read_bytes())['sha256_lf']
    assert len(pins)==7 and not set(pins)&set(extra)
    pins.update({LIB:LIB_PIN,PROOF:PROOF_PIN})
    pins.update(extra)
    files={p:digest((ROOT/p).read_bytes()) for p in (program,SELF,INVENTORY,*pins)}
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
    info={'research_source':'817c171f997f62960ea675a69a0991f313bfbebe','evidence_base':'6b7acf875b40c7f0e77ac70c0e2f41da6ecc94e8',
          'executable':sys.executable,'python':sys.version,'argv_after_python':argv,'exit':result.returncode,
          'sources_and_inputs':files,'stdout':digest(result.stdout),'stderr':digest(result.stderr)}
    if args.record:
        directory.mkdir(parents=True,exist_ok=True)
        log.write_bytes(lf(result.stdout))
        manifest.write_text(json.dumps(info,sort_keys=True,indent=2)+'\n')
    else:assert lf(result.stdout)==lf(log.read_bytes()) and info['stdout']['lf']==old['stdout']['lf']
    print(result.stdout.splitlines()[-1].decode())
    print(program+' PASS: '+info['stdout']['lf'])
