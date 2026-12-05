#!/usr/bin/env python3
"""Independent exhaustive exact obstruction for the eight remaining II graphs."""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, permutations, product
import json
from math import gcd
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/prove_rs0004_internal_pair_obstruction.py'
INPUT='audits/phase28-rs0004-internal-pairs/arithmetic.jsonl'
AUDIT=ROOT/'audits/phase28-rs0004-internal-pairs'
EXT=((0,1,2),(2,3,4),(1,4,5),(3,5,6),(0,6,7),(7,8,9),(8,10,11),(9,12,13))
UNKNOWN=[45,55,65,75,76,77,78,79]

def lf(data):return data.replace(b'\r\n',b'\n')
def digest(data):return {'raw':sha256(data).hexdigest(),'lf':sha256(lf(data)).hexdigest()}
def host(row):
    return EXT+tuple(tuple(sorted((*p,c))) for key,c in zip(('first_pairs','second_pairs'),(14,15)) for p in row[key])

def quotient(edges,mid):
    # Primitive integer elimination, descending columns, only below each pivot.
    # This differs from the submitted Fraction RREF and uses no component filter.
    original=[]
    for edge,m in zip(edges,mid,strict=True):
        row=[0]*16
        for v in edge:row[v]=-2 if v==m else 1
        original.append(row)
    a=[r[:] for r in original]
    basis=[]
    for col in range(15,-1,-1):
        at=len(basis)
        options=[i for i in range(at,len(a)) if a[i][col]]
        if not options:continue
        chosen=min(options,key=lambda i:(abs(a[i][col]),-i))
        a[at],a[chosen]=a[chosen],a[at]
        pivot=a[at][col]
        for i in range(at+1,len(a)):
            if not a[i][col]:continue
            g=gcd(pivot,a[i][col])
            u,v=pivot//g,a[i][col]//g
            a[i]=[u*x-v*y for x,y in zip(a[i],a[at])]
            common=gcd(*a[i])
            if common:a[i]=[x//common for x in a[i]]
        basis.append((col,a[at]))
    pivots={c for c,r in basis}
    free=[v for v in range(16) if v not in pivots]
    assert all(not any(r) for r in a[len(basis):])
    q=[None]*16
    for v in free:q[v]=tuple(Fraction(v==f) for f in free)
    for col,row in reversed(basis):
        q[col]=tuple(-sum(Fraction(row[v])*q[v][j] for v in range(16) if v!=col and row[v])/row[col]
                     for j in range(len(free)))
    # Free-coordinate identity and all equations verify a complete kernel basis.
    assert all(q[f]==tuple(Fraction(f==g) for g in free) for f in free)
    assert all(sum(Fraction(row[v])*q[v][j] for v in range(16))==0
               for row in original for j in range(len(free)))
    return q,len(basis)

def obstruction(q):
    seen={}
    for v,value in enumerate(q):
        if value in seen:return 'collision',[seen[value],v]
        seen[value]=v
    sums={}
    for a,b in combinations(range(16),2):
        value=tuple(x+y for x,y in zip(q[a],q[b]))
        if value in sums:return 'pair_sum',[list(sums[value]),[a,b]]
        sums[value]=(a,b)
    return None,None

def orientations(edges):
    def visit(i,used,mid):
        if i==len(edges):
            yield mid
            return
        for v in edges[i]:
            if not used>>v&1:yield from visit(i+1,used|1<<v,mid+(v,))
    yield from visit(0,0,())

def automorphisms():
    incidence={v:tuple(i for i,e in enumerate(EXT) if v in e) for v in range(14)}
    blocks=defaultdict(list)
    for v,sig in incidence.items():blocks[sig].append(v)
    adj={(i,j) for i in range(8) for j in range(8) if i!=j and set(EXT[i])&set(EXT[j])}
    degree=[sum(a==i for a,b in adj) for i in range(8)]
    classes=[[i for i in range(8) if degree[i]==d] for d in sorted(set(degree))]
    out=[]
    for choices in product(*(permutations(group) for group in classes)):
        emap={a:b for group,choice in zip(classes,choices) for a,b in zip(group,choice)}
        if {(emap[a],emap[b]) for a,b in adj}!=adj:continue
        buckets=[(vs,tuple(permutations(blocks[tuple(sorted(emap[i] for i in sig))]))) for sig,vs in blocks.items()]
        for choices in product(*(opts for vs,opts in buckets)):
            vmap={a:b for (vs,_),target in zip(buckets,choices) for a,b in zip(vs,target)}
            assert {frozenset(vmap[v] for v in e) for e in EXT}==set(map(frozenset,EXT))
            out.append(tuple(vmap[v] for v in range(14)))
    assert len(set(out))==len(out)==32
    return out

def emit(data):
    rows=list(map(json.loads,data.splitlines()))
    assert len(rows)==80 and [r['index'] for r in rows if r['arithmetic']['status']=='undecided']==UNKNOWN
    # Positive controls use actual, already independently validated certificates.
    for i in (0,1,20):
        q,rank=quotient(host(rows[i]),rows[i]['arithmetic']['mid'])
        assert obstruction(q)==(None,None)
    counts=Counter()
    ranks=Counter()
    for mid in orientations(host(rows[45])):
        q,rank=quotient(host(rows[45]),mid)
        reason,witness=obstruction(q)
        assert reason is not None,mid
        counts[reason]+=1
        ranks[rank]+=1
        print(json.dumps({'mid':mid,'rank':rank,'forced':reason,'witness':witness},sort_keys=True))
    assert sum(counts.values())==3232
    autos=automorphisms()
    maps=[]
    target=set(map(frozenset,host(rows[45])))
    for i in UNKNOWN:
        options=[]
        for auto in autos:
            for flip in (False,True):
                perm=auto+((15,14) if flip else (14,15))
                assert sorted(perm)==list(range(16))
                if {frozenset(perm[v] for v in e) for e in host(rows[i])}==target:options.append(perm)
        assert options,i
        maps.append({'index':i,'map_to_45':min(options)})
    print(json.dumps({'summary':'no pair-sum-distinct real realization','orientations':sum(counts.values()),
                      'failures':dict(counts),'rank_counts':dict(ranks),'residual_automorphisms':len(autos),
                      'positive_controls':[0,1,20],'nonrealizable_rows':maps},sort_keys=True))

def main():
    if not __debug__:raise SystemExit('Assertions must be enabled')
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument('--emit',action='store_true')
    mode.add_argument('--record',action='store_true')
    args=parser.parse_args()
    data=(ROOT/INPUT).read_bytes()
    assert sha256(lf(data)).hexdigest()=='05d80110d7cfd43dcacbd0561ce231e9ef9bea89207cc0b8eec7939af3e9a910'
    if args.emit:
        emit(data)
        return
    log,manifest=AUDIT/'orientation-obstructions.jsonl',AUDIT/'obstruction-manifest.json'
    if args.record and (log.exists() or manifest.exists()):parser.error('Refusing to overwrite evidence')
    files={p:digest((ROOT/p).read_bytes()) for p in (SELF,INPUT)}
    argv=['-I','-B',SELF,'--emit']
    if not args.record:
        old=json.loads(manifest.read_bytes())
        assert old['argv_after_python']==argv and old['exit']==0
        assert {p:d['lf'] for p,d in files.items()}=={p:d['lf'] for p,d in old['sources_and_inputs'].items()}
    run=subprocess.run([sys.executable,*argv],cwd=ROOT,capture_output=True)
    if run.returncode or run.stderr:
        sys.stderr.buffer.write(run.stderr)
        raise SystemExit(run.returncode or 1)
    info={'argv_after_python':argv,'python':sys.version,'exit':run.returncode,
          'sources_and_inputs':files,'stdout':digest(run.stdout),'stderr':digest(run.stderr)}
    if args.record:
        log.write_bytes(lf(run.stdout))
        manifest.write_text(json.dumps(info,indent=2,sort_keys=True)+'\n')
    else:
        assert lf(run.stdout)==lf(log.read_bytes()) and info['stdout']['lf']==old['stdout']['lf']
    print(run.stdout.splitlines()[-1].decode())
    print('Independent internal-pair obstruction PASS: '+info['stdout']['lf'])

if __name__=='__main__':main()
