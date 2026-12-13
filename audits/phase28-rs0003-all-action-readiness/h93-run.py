from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
import subprocess,sys,json
R=Path(r'C:/Users/bkbwa/.codex/worktrees/phase28-dual-kernel/erdos-757-research');D=R/'audits/phase28-rs0003-all-action-readiness'
def h(b):return dict(raw=sha256(b).hexdigest(),lf=sha256(b.replace(b'\r\n',b'\n')).hexdigest())
for stem,argv in [('producer-record',['-I','-B','scripts/construct_rs0003_all_action_readiness.py','--record']),('producer-default',['-I','-B','scripts/construct_rs0003_all_action_readiness.py']),('checker-record',['-I','-B','scripts/verify_rs0003_all_action_readiness.py','--record']),('checker-default',['-I','-B','scripts/verify_rs0003_all_action_readiness.py'])]:
 if stem=='producer-default':
  v=R/'scripts/verify_rs0003_all_action_readiness.py';t=v.read_text();assert t.count('PENDING_CERTIFICATE_PIN')==1;t=t.replace('PENDING_CERTIFICATE_PIN',h((D/'certificates.jsonl').read_bytes())['lf']);v.write_text(t);compile(t,str(v),'exec')
 assert not (D/(stem+'-execution.json')).exists()
 started=datetime.now(timezone.utc).isoformat();out=subprocess.run([sys.executable,*argv],cwd=R,capture_output=True)
 for label,b in [('stdout',out.stdout),('stderr',out.stderr)]: (D/(stem+'-'+label+'.log')).write_bytes(b)
 info=dict(started_utc=started,finished_utc=datetime.now(timezone.utc).isoformat(),executable=sys.executable,python=sys.version,argv_after_python=argv,exit=out.returncode,stdout=h(out.stdout),stderr=h(out.stderr),program=h((R/argv[2]).read_bytes()),runner=h(Path(__file__).read_bytes()),base_sha=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip())
 (D/(stem+'-execution.json')).write_text(json.dumps(info,sort_keys=True,indent=2)+'\n');print(stem,'exit',out.returncode,'stdout_bytes',len(out.stdout),'stderr_bytes',len(out.stderr),flush=True)
 if out.returncode or out.stderr:raise SystemExit(out.returncode or 1)
print('PASS all isolated record/default replays')
