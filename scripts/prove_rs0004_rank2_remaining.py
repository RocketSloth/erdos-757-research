#!/usr/bin/env python3
"""Exhaustive exact local obstruction for the16 old rank-two internal rows."""
import argparse
from collections import Counter,defaultdict
from hashlib import sha256
from itertools import combinations,permutations,product
import json
from pathlib import Path
import runpy
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/prove_rs0004_rank2_remaining.py'
INPUT='audits/phase28-rs0004/rank2.jsonl'
LIB='scripts/prove_rs0004_internal_pair_obstruction.py'
AUDIT=ROOT/'audits/phase28-rs0004-rank2-arithmetic'
PINS={INPUT:'0155c8d33cf558657f315e96b21f5afe601af4274560169d1c48681ef4a8f74a',
      LIB:'1cebebd63ca56cb75554fd583a40782ca2fbccd7229e39abdd614e3db22a412f'}
TREE=((0,1,2),(3,4,5),(6,7,8),(9,10,11),(12,13,14),(0,3,6),(1,9,12))
EXT=((0,1,2),(2,3,4),(1,4,5),(3,5,6),(0,6,7),(7,8,9),(8,10,11),(9,12,13))
ROWS=[152,153,159,160,168,169,175,176,183,184,187,188,191,192,195,196]
def lf(b):return b.replace(b'\r\n',b'\n')
def digest(b):return {'raw':sha256(b).hexdigest(),'lf':sha256(lf(b)).hexdigest()}
def host(row):
    return TREE+tuple(tuple(sorted((a-14,b-14,15))) for a,b in row['pairs'])

def autos():
    incidence={v:tuple(i for i,e in enumerate(TREE) if v in e) for v in range(15)}
    blocks=defaultdict(list)
    for v,sig in incidence.items():blocks[sig].append(v)
    adj={(i,j) for i in range(7) for j in range(7) if i!=j and set(TREE[i])&set(TREE[j])}
    degrees=[sum(i==a for a,b in adj) for i in range(7)]
    classes=[[i for i in range(7) if degrees[i]==d] for d in sorted(set(degrees))]
    output=[]
    for choices in product(*(permutations(group) for group in classes)):
        emap={a:b for group,choice in zip(classes,choices) for a,b in zip(group,choice)}
        if {(emap[a],emap[b]) for a,b in adj}!=adj:continue
        buckets=[(vs,tuple(permutations(blocks[tuple(sorted(emap[i] for i in sig))]))) for sig,vs in blocks.items()]
        for choices in product(*(opts for vs,opts in buckets)):
            mapper={a:b for (vs,_),target in zip(buckets,choices) for a,b in zip(vs,target)}
            assert {frozenset(mapper[v] for v in e) for e in TREE}==set(map(frozenset,TREE))
            output.append(tuple(mapper[v] for v in range(15))+(15,))
    assert len(set(output))==len(output)==128
    return output

def check_positive(row,lib):
    arithmetic=row['arithmetic']
    x=arithmetic['x'][14:]
    mids=tuple(v-14 for v in arithmetic['mid'][8:])
    edges=host(row)
    assert len(x)==len(set(x))==16 and len(mids)==len(set(mids))==10
    assert len({x[a]+x[b] for a,b in combinations(range(16),2)})==120
    actual=set()
    for triple in combinations(range(16),3):
        a,b,c=sorted(triple,key=x.__getitem__)
        if x[a]+x[c]==2*x[b]:actual.add((triple,b))
    assert actual==set(zip(edges,mids,strict=True))
    assert all(len({abs(x[a]-x[b]) for a,b in combinations(four,2)})>=5 for four in combinations(range(16),4))
    q,rank=lib['quotient'](edges,mids)
    assert lib['obstruction'](q)==(None,None)
    return rank

def emit(table):
    assert table['case']=='ext-rank2' and table['n_residual']==29 and len(table['rows'])==239
    residual=EXT+tuple(tuple(v+14 for v in e) for e in TREE)
    assert tuple(map(tuple,table['residual_edges']))==residual
    assert [i for i,r in enumerate(table['rows']) if r.get('arithmetic',{}).get('status')=='undecided']==ROWS
    for i in ROWS:
        r=table['rows'][i]
        assert r['arithmetic']['tried']==128 and not r['component_endpoints'][0]
        assert r['degree_capacity'] and not r['full_f7_centers'] and r['hereditary_failure'] is None
    # Only the pinned prior independent algebra library is reused, never submission routines.
    lib=runpy.run_path(str(ROOT/LIB))
    positives=[i for i,r in enumerate(table['rows']) if r.get('arithmetic',{}).get('status')=='integer'
               and not r['component_endpoints'][0]]
    assert len(positives)==48
    controls=positives[:3]
    for i in controls:check_positive(table['rows'][i],lib)
    representative=host(table['rows'][152])
    counts,ranks=Counter(),Counter()
    for mid in lib['orientations'](representative):
        q,rank=lib['quotient'](representative,mid)
        reason,witness=lib['obstruction'](q)
        assert reason is not None,mid
        counts[reason]+=1
        ranks[rank]+=1
        print(json.dumps({'mid':mid,'rank':rank,'forced':reason,'witness':witness},sort_keys=True))
    assert sum(counts.values())==4149
    target=set(map(frozenset,representative))
    transformations=autos()
    maps=[]
    for i in ROWS:
        candidates=[p for p in transformations if {frozenset(p[v] for v in e) for e in host(table['rows'][i])}==target]
        assert candidates,i
        perm=min(candidates)
        assert sorted(perm)==list(range(16)) and perm[15]==15
        full_perm=tuple(range(14))+tuple(v+14 for v in perm)
        full_edges=residual+tuple(tuple(sorted((*p,29))) for p in table['rows'][i]['pairs'])
        full_target=set(map(frozenset,residual+tuple(tuple(sorted((*p,29))) for p in table['rows'][152]['pairs'])))
        assert {frozenset(full_perm[v] for v in e) for e in full_edges}==full_target
        maps.append({'raw_row':i,'local_map_to_152':perm})
    print(json.dumps({'summary':'sixteen rank2 rows have no(4,5) realization','orientations':sum(counts.values()),
                      'failures':dict(counts),'rank_counts':dict(ranks),'tree_automorphisms':len(transformations),
                      'positive_controls_raw_rows':controls,'positive_control_four_subsets':3*1820,
                      'nonrealizable_rows':maps},sort_keys=True))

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
        emit(json.loads((ROOT/INPUT).read_text().splitlines()[0]))
        return
    log,manifest=AUDIT/'orientation-obstructions.jsonl',AUDIT/'obstruction-manifest.json'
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
        AUDIT.mkdir(parents=True,exist_ok=True)
        log.write_bytes(lf(run.stdout))
        manifest.write_text(json.dumps(info,indent=2,sort_keys=True)+'\n')
    else:assert lf(run.stdout)==lf(log.read_bytes()) and info['stdout']['lf']==old['stdout']['lf']
    print(run.stdout.splitlines()[-1].decode())
    print('Independent rank2 obstruction PASS: '+info['stdout']['lf'])

if __name__=='__main__':main()
