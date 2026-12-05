#!/usr/bin/env python3
"""Extended local arithmetic replay for the remaining rank-two orbit."""
import argparse
import hashlib
import json
from pathlib import Path
import runpy
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SELF = 'scripts/replay_rs0004_rank2_remaining.py'
AUDIT = ROOT / 'audits/phase28-rs0004-rank2-arithmetic'
INPUT = 'audits/phase28-rs0004/rank2.jsonl'
PINS = {
    'scripts/verify_rs0004_ext14.py': '30d3e7eb0d76004fd9deb9ba7a38d21fc2ffe216d02cfaf8c678f4a435727f37',
    'scripts/audit_rs0002_core8.py': '7639cbeb4b9cb4b1af597d42eef328eded7537e760eb9e2b11b713b56eb26d3c',
    INPUT: '0155c8d33cf558657f315e96b21f5afe601af4274560169d1c48681ef4a8f74a',
}

def lf(data):
    return data.replace(b'\r\n', b'\n')

def digest(data):
    return {'raw': hashlib.sha256(data).hexdigest(), 'lf': hashlib.sha256(lf(data)).hexdigest()}

def main():
    if not __debug__:
        raise SystemExit('Assertions must be enabled')
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--emit', action='store_true')
    mode.add_argument('--record', action='store_true')
    args = parser.parse_args()
    files = {p: digest((ROOT/p).read_bytes()) for p in (SELF, *PINS)}
    for p, pin in PINS.items():
        assert files[p]['lf'] == pin, p
    if args.emit:
        solver = runpy.run_path(str(ROOT/'scripts/verify_rs0004_ext14.py'))
        table = json.loads((ROOT/INPUT).read_text().splitlines()[0])
        unknown = [i for i,r in enumerate(table['rows']) if r.get('arithmetic',{}).get('status')=='undecided']
        assert unknown == [152,153,159,160,168,169,175,176,183,184,187,188,191,192,195,196]
        tree = ((0,1,2),(3,4,5),(6,7,8),(9,10,11),(12,13,14),(0,3,6),(1,9,12))
        assert tuple(map(tuple,table['residual_edges'])) == solver['EXT'] + tuple(tuple(v+14 for v in e) for e in tree)
        row = table['rows'][152]
        star = tuple(tuple(sorted((a-14,b-14,15))) for a,b in row['pairs'])
        result = solver['arithmetic'](((15,tree),),tree,star,16,100000)
        record = {'index':152,'budget':100000,'source_budget':128,'pairs':row['pairs'],'arithmetic':result}
        if result['status']=='integer':
            mid = solver['viable'](14,solver['EXT'])[0]+tuple(v+14 for v in result['mid'])
            full_edges = solver['EXT']+tuple(tuple(v+14 for v in e) for e in tree+star)
            full = solver['kernel_solver']()['realize'](30,full_edges,[mid])
            assert 'witness' in full
            record['full_host_witness'] = full['witness']
        print(json.dumps(record,sort_keys=True),flush=True)
        return
    log, manifest = AUDIT/'arithmetic.jsonl', AUDIT/'manifest.json'
    if args.record and (log.exists() or manifest.exists()):
        parser.error('Refusing to overwrite evidence')
    argv = ['-I', '-B', SELF, '--emit']
    if not args.record:
        old = json.loads(manifest.read_bytes())
        assert old['argv_after_python'] == argv and old['exit'] == 0
        assert {p: d['lf'] for p, d in files.items()} == {
            p: d['lf'] for p, d in old['sources_and_inputs'].items()}
    result = subprocess.run([sys.executable, *argv], cwd=ROOT, capture_output=True)
    if result.returncode or result.stderr:
        sys.stderr.buffer.write(result.stderr)
        raise SystemExit(result.returncode or 1)
    info = {'source_commit': '817c171f997f62960ea675a69a0991f313bfbebe',
            'argv_after_python': argv, 'exit': result.returncode, 'python': sys.version,
            'sources_and_inputs': files, 'stdout': digest(result.stdout), 'stderr': digest(result.stderr)}
    if args.record:
        AUDIT.mkdir(parents=True, exist_ok=True)
        log.write_bytes(lf(result.stdout))
        manifest.write_text(json.dumps(info, indent=2, sort_keys=True)+'\n')
    else:
        assert all(info[k]['lf'] == old[k]['lf'] for k in ('stdout', 'stderr'))
        assert lf(result.stdout) == lf(log.read_bytes())
    rows = list(map(json.loads, result.stdout.splitlines()))
    print(json.dumps({'cases': len(rows), 'status_counts': {
        status: sum(r['arithmetic']['status'] == status for r in rows)
        for status in ('integer', 'impossible', 'undecided')},
        'orientations_tested': sum(r['arithmetic']['tried'] for r in rows)}, sort_keys=True))
    print('RS0004 rank2 representative replay PASS: '+info['stdout']['lf'])

if __name__ == '__main__':
    main()
