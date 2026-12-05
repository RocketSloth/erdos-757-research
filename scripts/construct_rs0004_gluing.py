#!/usr/bin/env python3
"""Explicit affine images of verified atoms for13 named equality-family examples."""
from hashlib import sha256
import json
from pathlib import Path
import runpy
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/construct_rs0004_gluing.py'
IO='scripts/rs0004_gluing_io.py'
IO_PIN='68c931e144ed9fda93af7d3ad708a53ad7f176244c22a5f5ba5364a9e08cd2a8'
SOURCE='audits/phase28-rs0004-e15-equality/construction.jsonl'
CASES=((1,0,0),(0,2,0),(0,0,1),(0,1,0),(1,2,1),(2,0,0),(0,4,0),(0,0,2),
       (1,3,1),(2,3,1),(1,1,1),(0,3,2),(2,4,2))
def emit():
    old=json.loads((ROOT/SOURCE).read_text().splitlines()[0])
    assert old['n']==43 and old['m']==34 and old['T']==[9,26,41,42]
    old_edges=tuple(map(tuple,old['edges']))
    old_mid=dict(zip(old_edges,old['mid'],strict=True))
    atoms=[]
    for name,vertices in (('tree',tuple(range(10))),('core_pair',tuple(range(10,27))),
                          ('ext_pair',tuple(range(27,43))),('core',tuple(range(10,18)))):
        local={v:i for i,v in enumerate(vertices)}
        edge_sources=[e for e in old_edges if set(e)<=set(vertices)]
        translation=1-min(old['x'][v] for v in vertices)
        atoms.append({'name':name,'source_vertices':vertices,'translation':translation,
                      'x':[old['x'][v]+translation for v in vertices],
                      'edges':[tuple(local[v] for v in e) for e in edge_sources],
                      'mid':[local[old_mid[e]] for e in edge_sources],
                      'T':[local[v] for v in old['T'] if v in local]})
    assert [(len(a['x']),len(a['edges']),len(a['T'])) for a in atoms]==[(10,7,1),(17,13,1),(16,14,2),(8,5,0)]
    bound=max(v for atom in atoms for v in atom['x'])
    B=4*bound+6
    lookup={a['name']:a for a in atoms}
    print(json.dumps({'kind':'atoms','source':SOURCE,'M':bound,'B':B,'atoms':atoms},sort_keys=True))
    for r,a,e in CASES:
        p,epsilon=divmod(a,2)
        names=['tree']*r+['core_pair']*p+['ext_pair']*e+['core']*epsilon
        x,edges,mid,T=[],[],[],[]
        copies=[]
        for j,name in enumerate(names):
            atom=lookup[name]
            offset=len(x)
            scale=B**(2*j)
            x.extend(scale*(B+v) for v in atom['x'])
            edges.extend(tuple(v+offset for v in edge) for edge in atom['edges'])
            mid.extend(v+offset for v in atom['mid'])
            T.extend(v+offset for v in atom['T'])
            copies.append({'atom':name,'j':j,'offset':offset,'n':len(atom['x'])})
        assert len(x)==10*r+17*p+16*e+8*epsilon
        assert len(edges)==7*r+13*p+14*e+5*epsilon
        assert len(T)==r+p+2*e
        print(json.dumps({'kind':'family_example','r':r,'a':a,'e':e,'p':p,'epsilon':epsilon,'M':bound,'B':B,
                          'n':len(x),'m':len(edges),'copies':copies,'x':x,'edges':edges,'mid':mid,'T':T,
                          'tauR_expected':3*r+6*p+5*e+3*epsilon,'tauH_expected':4*r+7*p+6*e+3*epsilon,
                          'b_expected':r+p+2*e,'k_expected':e},sort_keys=True))
    print(json.dumps({'kind':'summary','atoms':4,'family_examples':len(CASES),
                      'status':'constructed; proof and separate geometry/cover checks required'},sort_keys=True))
if __name__=='__main__':
    assert sha256((ROOT/IO).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==IO_PIN
    runpy.run_path(str(ROOT/IO))['run'](SELF,emit,{},'construction')
