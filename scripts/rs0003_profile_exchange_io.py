"""Immutable pin checking, isolated execution and evidence I/O only."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
import argparse,json,subprocess,sys
ROOT=Path(__file__).resolve().parents[1];DIRECTORY='audits/phase28-rs0003-profile-exchange'
SELF='scripts/rs0003_profile_exchange_io.py';INPUT='audits/phase28-rs0003-conditional-expectation/next-profile-exchange-inputs.json';INPUT_PIN='04cb8866abb254e6eb45c44e56ef1de1f1ce2bfb07e80a39725f038b173d9206'
PROOF=DIRECTORY+'/PROOF.md';PROOF_PIN='f44f53ee7ebbf86fed561d1dd9a098d693486438060adc96694dabebea633f48';GATE='audits/phase28-rs0003-final-quadruples/geometry-replay-manifest.json';GATE_PIN='83f4993bfd6063b91e682280032109af7578e4b2091cca68c744cc7720ee8b6a'
def lf(b):return b.replace(b'\r\n',b'\n')
def digest(b):return dict(raw=sha256(b).hexdigest(),lf=sha256(lf(b)).hexdigest())
def run(program,emit,extra,stem):
    if not __debug__:raise SystemExit('Assertions must be enabled')
    p=argparse.ArgumentParser(description=program);group=p.add_mutually_exclusive_group();group.add_argument('--record',action='store_true');group.add_argument('--emit',action='store_true');args=p.parse_args()
    assert digest((ROOT/INPUT).read_bytes())['lf']==INPUT_PIN
    pins=json.loads((ROOT/INPUT).read_bytes())['sha256_lf'];assert len(pins)==11 and not set(pins)&set(extra)
    for x,h in pins.items():assert digest((ROOT/x).read_bytes())['lf']==h,x
    inventory=json.loads((ROOT/json.loads((ROOT/INPUT).read_bytes())['inventory_path']).read_bytes())
    nested=inventory['sha256_lf'];assert len(nested)==34
    for x,h in nested.items():assert digest((ROOT/x).read_bytes())['lf']==h,x
    pins.update(nested)
    pins.update(extra);pins.update({PROOF:PROOF_PIN,GATE:GATE_PIN})
    files={x:digest((ROOT/x).read_bytes()) for x in (program,SELF,INPUT,*pins)}
    for x,h in pins.items():assert files[x]['lf']==h,x
    gate=json.loads((ROOT/GATE).read_bytes());assert gate['exit']==0 and gate['stderr']['lf']==sha256(b'').hexdigest()
    for name in ('stdout','stderr'):assert digest(((ROOT/GATE).parent/('geometry-replay-'+name+'.log')).read_bytes())['lf']==gate[name]['lf']
    if args.emit:emit();return
    D=ROOT/DIRECTORY;log=D/(stem+'.jsonl');manifest=D/(stem+'-manifest.json');argv=['-I','-B',program,'--emit']
    if args.record and (log.exists() or manifest.exists()):p.error('Refusing to overwrite evidence')
    if not args.record:
        old=json.loads(manifest.read_bytes());assert old['argv_after_python']==argv and old['exit']==0 and {x:d['lf'] for x,d in files.items()}=={x:d['lf'] for x,d in old['sources_and_inputs'].items()}
    started=datetime.now(timezone.utc).isoformat();out=subprocess.run([sys.executable,*argv],cwd=ROOT,capture_output=True)
    info=dict(research_source='1d760097bc64a31928a030d7f1025eeaa0657998',evidence_base='3d39a9c09cecd769f7aebe343f79a93542d55ce2',started_utc=started,finished_utc=datetime.now(timezone.utc).isoformat(),executable=sys.executable,python=sys.version,argv_after_python=argv,exit=out.returncode,sources_and_inputs=files,stdout=digest(out.stdout),stderr=digest(out.stderr))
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
