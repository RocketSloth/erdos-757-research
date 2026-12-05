#!/usr/bin/env python3
"""Bounded joint arithmetic validation of the 16 IC and 16 IE submitted hosts."""
import argparse
import hashlib
import json
from pathlib import Path
import runpy
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SELF = 'scripts/replay_rs0004_mixed_arithmetic.py'
AUDIT = ROOT / 'audits/phase28-rs0004-mixed-arithmetic'
INPUT = 'audits/phase28-rs0004/ext14-pairs.jsonl'
PINS = {
    'scripts/verify_rs0004_ext14.py': '30d3e7eb0d76004fd9deb9ba7a38d21fc2ffe216d02cfaf8c678f4a435727f37',
    'scripts/audit_rs0002_core8.py': '7639cbeb4b9cb4b1af597d42eef328eded7537e760eb9e2b11b713b56eb26d3c',
    INPUT: '7cf0c15313a54bdecd36196a3c21e2e0c8e161d21f2adce91286b246b07c8f68',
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
        tables = [json.loads(s) for s in (ROOT/INPUT).read_text().splitlines()]
        for table in tables:
            roles = table['roles']
            if roles not in ('IC', 'IE'):
                continue
            rows = [r for r in table['rows'] if r['linear'] and r['degree_capacity']
                    and r.get('full_f7_centers') == [] and r.get('hereditary_failure') is None]
            assert len(rows) == 16
            parts = ((14, solver['EXT']), (8, solver['CORE'])) if roles == 'IC' else (
                (14, solver['EXT']), (14, solver['EXT']))
            edges = tuple(map(tuple, table['residual_edges']))
            for i, row in enumerate(rows):
                star = tuple((*pair, c) for key, c in zip(
                    ('first_pairs', 'second_pairs'), table['centers'], strict=True) for pair in row[key])
                result = solver['arithmetic'](parts, edges, star, table['centers'][-1]+1, 512)
                print(json.dumps({'roles': roles, 'index': i, 'budget': 512,
                                  'first_pairs': row['first_pairs'], 'second_pairs': row['second_pairs'],
                                  'arithmetic': result}, sort_keys=True), flush=True)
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
    print('RS0004 mixed joint arithmetic replay PASS: '+info['stdout']['lf'])

if __name__ == '__main__':
    main()
