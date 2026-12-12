"""Immutable pin checking, isolated execution and evidence I/O only."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
import argparse,json,subprocess,sys
ROOT=Path(__file__).resolve().parents[1];DIRECTORY='audits/phase28-rs0003-shared-payment-corrected'
SELF='scripts/rs0003_shared_payment_io.py';INPUT='audits/phase28-rs0003-cover-mechanism/next-shared-payment-inputs.json';INPUT_PIN='b6cfcf679268793c21cf6fe39774b3efd4f62176e5bab5c091437e62391da49c'
PROOF='audits/phase28-rs0003-shared-payment/PROOF.md';PROOF_PIN='8c7eb20021b33890d9f17a76cc93c7b96c461d963e716ac22baa0b04156f7c0a';GATE=DIRECTORY+'/geometry-replay-manifest.json';GATE_PIN='66370a5b7205f4d2eab5f748aba617908820b0ddc12fba041e5a8d8dd5d3f873'
def lf(b):return b.replace(b'\r\n',b'\n')
def digest(b):return dict(raw=sha256(b).hexdigest(),lf=sha256(lf(b)).hexdigest())
def run(program,emit,extra,stem):
    if not __debug__:raise SystemExit('Assertions must be enabled')
    p=argparse.ArgumentParser(description=program);group=p.add_mutually_exclusive_group();group.add_argument('--record',action='store_true');group.add_argument('--emit',action='store_true');args=p.parse_args()
    assert digest((ROOT/INPUT).read_bytes())['lf']==INPUT_PIN
    pins=json.loads((ROOT/INPUT).read_bytes())['sha256_lf'];assert len(pins)==6 and not set(pins)&set(extra)
    pins.update(extra);pins.update({PROOF:PROOF_PIN,GATE:GATE_PIN})
    files={x:digest((ROOT/x).read_bytes()) for x in (program,SELF,INPUT,*pins)}
    for x,h in pins.items():assert files[x]['lf']==h,x
    gate=json.loads((ROOT/GATE).read_bytes());assert gate['exit']==0 and gate['stderr']['lf']==sha256(b'').hexdigest()
    for name in ('stdout','stderr'):assert digest((ROOT/DIRECTORY/('geometry-replay-'+name+'.log')).read_bytes())['lf']==gate[name]['lf']
    if args.emit:emit();return
    D=ROOT/DIRECTORY;log=D/(stem+'.jsonl');manifest=D/(stem+'-manifest.json');argv=['-I','-B',program,'--emit']
    if args.record and (log.exists() or manifest.exists()):p.error('Refusing to overwrite evidence')
    if not args.record:
        old=json.loads(manifest.read_bytes());assert old['argv_after_python']==argv and old['exit']==0 and {x:d['lf'] for x,d in files.items()}=={x:d['lf'] for x,d in old['sources_and_inputs'].items()}
    started=datetime.now(timezone.utc).isoformat();out=subprocess.run([sys.executable,*argv],cwd=ROOT,capture_output=True)
    info=dict(research_source='1d760097bc64a31928a030d7f1025eeaa0657998',evidence_base='0eba3ee20f2b094aeb771f0f148aaf259348cb12',started_utc=started,finished_utc=datetime.now(timezone.utc).isoformat(),executable=sys.executable,python=sys.version,argv_after_python=argv,exit=out.returncode,sources_and_inputs=files,stdout=digest(out.stdout),stderr=digest(out.stderr))
    if args.record:
        attempt=1
        while (D/(stem+'-attempt'+str(attempt)+'.json')).exists():attempt+=1
        prefix=stem+'-attempt'+str(attempt)
        for name,value in [('stdout',out.stdout),('stderr',out.stderr)]: (D/(prefix+'-'+name+'.log')).write_bytes(value)
        (D/(prefix+'.json')).write_text(json.dumps(info,sort_keys=True,indent=2)+'\n')
    if out.returncode or out.stderr:sys.stderr.buffer.write(out.stderr);raise SystemExit(out.returncode or 1)
    if args.record:log.write_bytes(lf(out.stdout));manifest.write_text(json.dumps(info,sort_keys=True,indent=2)+'\n')
    else:assert lf(out.stdout)==lf(log.read_bytes()) and info['stdout']['lf']==old['stdout']['lf']
    print(out.stdout.splitlines()[-1].decode());print(program+' PASS: '+info['stdout']['lf'])
