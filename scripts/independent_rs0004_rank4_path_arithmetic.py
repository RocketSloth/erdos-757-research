#!/usr/bin/env python3
"""Direct geometry and checked forbidden-pattern embeddings for128 connector-path rows."""
import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations,permutations,product
import json
from pathlib import Path
import runpy
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/independent_rs0004_rank4_path_arithmetic.py'
INPUT='audits/phase28-rs0004/core-tree-rank4-connector-path.jsonl'
SEARCH='audits/phase28-rs0004-rank4-path-arithmetic/search.jsonl'
ALGEBRA='scripts/prove_rs0004_internal_pair_obstruction.py'
COVERS='scripts/independent_rs0004_mixed_arithmetic.py'
AUDIT=ROOT/'audits/phase28-rs0004-rank4-path-arithmetic'
PINS={INPUT:'7500a36b66ecb6749d2860f81b65c4d8431860d1d1f87d8ccbba2c4731cb36a3',
      SEARCH:'a80913a3ba92f756f03127dfc3240d63f9ab21bbabae706db3f0039cd83ea323',
      ALGEBRA:'1cebebd63ca56cb75554fd583a40782ca2fbccd7229e39abdd614e3db22a412f',
      COVERS:'22d93d0185f298071e5887cda7cf13013b2e6f91fd51b0467876c0dd89f92cd8'}
CORE=((0,1,2),(2,3,4),(1,4,5),(3,5,6),(0,6,7))
TREE=tuple(tuple(range(3*i,3*i+3)) for i in range(9))+((0,3,6),(1,9,12),(4,15,18),(10,21,24))
CLAW=((0,3,6),(0,1,2),(3,4,5),(6,7,8),(1,4,9),(2,7,9),(5,8,9))
def lf(b):return b.replace(b'\r\n',b'\n')
def digest(b):return {'raw':sha256(b).hexdigest(),'lf':sha256(lf(b)).hexdigest()}
def host(pairs):return TREE+tuple((*p,27) for p in pairs)
def full(pairs):return CORE+tuple(tuple(v+8 for v in e) for e in host(pairs))
def collision(q):
    seen={}
    for v,value in enumerate(q):
        if value in seen:return 'collision',[seen[value],v]
        seen[value]=v
    seen={}
    for a,b in combinations(range(len(q)),2):
        value=tuple(x+y for x,y in zip(q[a],q[b]))
        if value in seen:
            assert len({a,b,*seen[value]})==4
            return 'pair_sum',[list(seen[value]),[a,b]]
        seen[value]=(a,b)
    return None,None
def geometry(edges,x,mids):
    n=len(x)
    assert all(type(v)is int for v in x) and len(set(x))==n
    assert len(mids)==len(set(mids))==len(edges)
    assert len({x[a]+x[b] for a,b in combinations(range(n),2)})==n*(n-1)//2
    actual=set()
    for triple in combinations(range(n),3):
        a,b,c=sorted(triple,key=x.__getitem__)
        if x[a]+x[c]==2*x[b]:actual.add((triple,b))
    assert actual==set(zip(edges,mids,strict=True))
    assert all(len({abs(x[a]-x[b]) for a,b in combinations(four,2)})>=5 for four in combinations(range(n),4))
    assert collision(tuple((v,) for v in x))==(None,None)

def claw_embeddings(edges):
    target=set(map(frozenset,edges))
    found=[]
    for connector in TREE[9:]:
        for ports in permutations(connector):
            remainders=[tuple(v for v in range(3*(p//3),3*(p//3)+3) if v!=p) for p in ports]
            for choices in product(*(permutations(vs) for vs in remainders)):
                mapping=tuple(v for port,others in zip(ports,choices) for v in (port,*others))+(27,)
                assert len(set(mapping))==10
                if {frozenset(mapping[v] for v in e) for e in CLAW}<=target:found.append(mapping)
    return found

def emit():
    algebra=runpy.run_path(str(ROOT/ALGEBRA))
    covers=runpy.run_path(str(ROOT/COVERS))
    table=json.loads((ROOT/INPUT).read_text().splitlines()[0])
    assert table['rank']==4 and table['representative']=='connector-path' and len(table['rows'])==335
    assert tuple(map(tuple,table['residual_edges']))==full(())
    rows={i:tuple(tuple(v-8 for v in p) for p in r['pairs']) for i,r in enumerate(table['rows'])
          if r['degree_capacity'] and not r['full_f7_centers'] and r['hereditary_failure'] is None}
    assert len(rows)==128 and all(0<=v<27 for ps in rows.values() for p in ps for v in p)
    proof=Counter()
    for mid in algebra['orientations'](CLAW):
        # The old exact16-point library is used only on a10-point graph with
        # six explicit isolates, never on a28-point graph or truncated system.
        padded,rank=algebra['quotient'](CLAW,mid)
        assert rank==7 and all(len(v)==9 for v in padded)
        assert all(c==0 for v in padded[:10] for c in v[-6:])
        assert all(v[:3]==(Fraction(0),)*3 for v in padded[10:])
        assert [v[-6:] for v in padded[10:]]==[tuple(Fraction(i==j) for j in range(6)) for i in range(6)]
        q=[v[:3] for v in padded[:10]]
        reason,witness=collision(q)
        assert reason is not None
        proof[reason]+=1
        print(json.dumps({'kind':'claw_obstruction','mid':mid,'rank':rank,'forced':reason,'witness':witness},sort_keys=True))
    assert sum(proof.values())==282
    records=list(map(json.loads,(ROOT/SEARCH).read_text().splitlines()))
    orbit_records={r['representative']:r for r in records if r['kind']=='orbit'}
    hosts={r['raw_row']:r for r in records if r['kind']=='host'}
    assert len(orbit_records)==21 and set(hosts)==set(rows) and len(hosts)==128
    local_checks=0
    for rep,r in orbit_records.items():
        result=r['result']
        assert 1<=result['tried']<=r['budget']==256
        assert result['tried']==sum(result['failures'].values())+(result['status']=='integer')
        if result['status']=='integer':
            geometry(host(rows[rep]),result['local_witness']['x'],tuple(result['local_witness']['mid']))
            assert hosts[rep]['x']==result['full_witness']['x'] and hosts[rep]['mid']==result['full_witness']['mid']
            local_checks+=20475
        else:assert result['status']=='undecided' and result['tried']==256
    counts=Counter()
    full_checks=0
    for i,ps in rows.items():
        record=hosts[i]
        assert tuple(map(tuple,record['local_pairs']))==ps
        p=tuple(record['local_map_to_rep'])
        assert sorted(p)==list(range(28)) and p[27]==27
        rep=record['representative']
        assert {frozenset(p[v] for v in e) for e in host(ps)}==set(map(frozenset,host(rows[rep])))
        local=host(ps)
        edges=full(ps)
        assert all(len(set(e)&set(f))<=1 for e,f in combinations(edges,2))
        assert max(Counter(v for e in edges for v in e).values())<=3
        for five in combinations(edges,5):
            assert sorted(Counter(v for e in five for v in e).values())!=[2]*6+[3]
        covers['hereditary'](36,edges)
        assert covers['tau'](full(()))==12 and covers['tau'](edges)==13
        embeddings=claw_embeddings(local)
        if record['status']=='integer':
            assert not embeddings
            geometry(edges,record['x'],tuple(record['mid']))
            status='integer'
            witness=None
            full_checks+=58905
        else:
            assert record['status']=='undecided' and embeddings
            status='excluded'
            witness=min(embeddings)
            assert len(set(witness))==10 and {frozenset(witness[v] for v in e) for e in CLAW}<=set(map(frozenset,local))
        counts[status]+=1
        print(json.dumps({'kind':'classified_host','raw_row':i,'status':status,'n':36,'m':21,
                          'tau_residual':12,'tau_host_graph':13,'k_graph':0,'claw_to_local':witness},sort_keys=True))
    assert sum(counts.values())==128 and set(counts)=={'integer','excluded'}
    print(json.dumps({'kind':'summary','classified':dict(counts),'claw_orientations':sum(proof.values()),
                      'claw_failures':dict(proof),'full_four_subsets':full_checks,
                      'local_rep_four_subsets':local_checks,'orbits':len(orbit_records)},sort_keys=True))

def main():
    if not __debug__:raise SystemExit('Assertions must be enabled')
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument('--emit',action='store_true')
    mode.add_argument('--record',action='store_true')
    args=parser.parse_args()
    files={p:digest((ROOT/p).read_bytes()) for p in (SELF,*PINS)}
    for p,pin in PINS.items():assert files[p]['lf']==pin,p
    if args.emit:
        emit()
        return
    log,manifest=AUDIT/'independent.jsonl',AUDIT/'independent-manifest.json'
    if args.record and (log.exists() or manifest.exists()):parser.error('Refusing to overwrite evidence')
    argv=['-I','-B',SELF,'--emit']
    if not args.record:
        old=json.loads(manifest.read_bytes())
        assert old['argv_after_python']==argv and old['exit']==0
        assert {p:d['lf'] for p,d in files.items()}=={p:d['lf'] for p,d in old['sources_and_inputs'].items()}
    run=subprocess.run([sys.executable,*argv],cwd=ROOT,capture_output=True)
    if run.returncode or run.stderr:
        sys.stderr.buffer.write(run.stderr)
        raise SystemExit(run.returncode or 1)
    info={'source_commit':'817c171f997f62960ea675a69a0991f313bfbebe','argv_after_python':argv,
          'python':sys.version,'exit':run.returncode,'sources_and_inputs':files,
          'stdout':digest(run.stdout),'stderr':digest(run.stderr)}
    if args.record:
        log.write_bytes(lf(run.stdout))
        manifest.write_text(json.dumps(info,indent=2,sort_keys=True)+'\n')
    else:assert lf(run.stdout)==lf(log.read_bytes()) and info['stdout']['lf']==old['stdout']['lf']
    print(run.stdout.splitlines()[-1].decode())
    print('Independent rank4 path arithmetic PASS: '+info['stdout']['lf'])
if __name__=='__main__':main()
