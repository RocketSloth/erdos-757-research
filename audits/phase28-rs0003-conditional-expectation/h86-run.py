from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
import subprocess,sys,json
R=Path(r'C:/Users/bkbwa/.codex/worktrees/phase28-dual-kernel/erdos-757-research');D=R/'audits/phase28-rs0003-conditional-expectation'
def h(b):return dict(raw=sha256(b).hexdigest(),lf=sha256(b.replace(b'\r\n',b'\n')).hexdigest())
v=R/'scripts/verify_rs0003_conditional_expectation.py';text=v.read_text();assert text.count('PENDING_CERTIFICATE_PIN')==1;text=text.replace('PENDING_CERTIFICATE_PIN',h((D/'certificates.jsonl').read_bytes())['lf']);v.write_text(text);compile(text,str(v),'exec')
for stem,argv in [('producer-default',['-I','-B','scripts/construct_rs0003_conditional_expectation.py']),('checker-record',['-I','-B','scripts/verify_rs0003_conditional_expectation.py','--record']),('checker-default',['-I','-B','scripts/verify_rs0003_conditional_expectation.py'])]:
    assert not (D/(stem+'-execution.json')).exists()
    started=datetime.now(timezone.utc).isoformat();r=subprocess.run([sys.executable,*argv],cwd=R,capture_output=True)
    for label,b in [('stdout',r.stdout),('stderr',r.stderr)]: (D/(stem+'-'+label+'.log')).write_bytes(b)
    info=dict(started_utc=started,finished_utc=datetime.now(timezone.utc).isoformat(),executable=sys.executable,python=sys.version,argv_after_python=argv,exit=r.returncode,stdout=h(r.stdout),stderr=h(r.stderr),program=h((R/argv[2]).read_bytes()),runner=h(Path(__file__).read_bytes()),base_sha=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip())
    (D/(stem+'-execution.json')).write_text(json.dumps(info,sort_keys=True,indent=2)+'\n')
    print(stem,r.returncode,r.stdout.decode().strip(),r.stderr.decode().strip(),flush=True)
    if r.returncode or r.stderr:raise SystemExit(r.returncode or 1)
print('PASS all isolated record/default replays')
