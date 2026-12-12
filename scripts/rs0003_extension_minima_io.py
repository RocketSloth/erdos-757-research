"""Immutable pin checking, isolated execution and evidence I/O only."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
import argparse,json,subprocess,sys
ROOT=Path(__file__).resolve().parents[1];DIRECTORY='audits/phase28-rs0003-extension-minima'
SELF='scripts/rs0003_extension_minima_io.py';INPUT='audits/phase28-rs0003-mechanism-atlas/next-extension-recertification-inputs.json';INPUT_PIN='345e4d5908d26555d41187078ba60c0d753821214e0f1e05b3f9c47447c87282'
PROOF=DIRECTORY+'/PROOF.md';PROOF_PIN='19285cfbd345001598d3f1cfeb1d8ccfd8b79c3b80308b819611738584f273cf';GATE='audits/phase28-rs0003-final-quadruples/geometry-replay-manifest.json';GATE_PIN='83f4993bfd6063b91e682280032109af7578e4b2091cca68c744cc7720ee8b6a'
def lf(b):return b.replace(b'\r\n',b'\n')
def digest(b):return dict(raw=sha256(b).hexdigest(),lf=sha256(lf(b)).hexdigest())
def run(program,emit,extra,stem):
    if not __debug__:raise SystemExit('Assertions must be enabled')
    p=argparse.ArgumentParser(description=program);group=p.add_mutually_exclusive_group();group.add_argument('--record',action='store_true');group.add_argument('--emit',action='store_true');args=p.parse_args()
    assert digest((ROOT/INPUT).read_bytes())['lf']==INPUT_PIN
    pins=json.loads((ROOT/INPUT).read_bytes())['sha256_lf'];assert len(pins)==9 and not set(pins)&set(extra)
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
    info=dict(research_source='1d760097bc64a31928a030d7f1025eeaa0657998',evidence_base='2dcc2eef6b6ef4e09b3ee18bdffd34d1f56fab50',started_utc=started,finished_utc=datetime.now(timezone.utc).isoformat(),executable=sys.executable,python=sys.version,argv_after_python=argv,exit=out.returncode,sources_and_inputs=files,stdout=digest(out.stdout),stderr=digest(out.stderr))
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
