#!/usr/bin/env python3
"""Six source-pinned atoms and15 actual refined E15 equality-family examples."""
import json
from pathlib import Path
import runpy
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/construct_rs0004_refined.py'
OLD='audits/phase28-rs0004-affine-gluing/construction.jsonl'
IC='audits/phase28-rs0004-mixed-arithmetic/arithmetic.jsonl'
IEI='audits/phase28-rs0004-iei-triples/construction.jsonl'
CORE=((0,1,2),(2,3,4),(1,4,5),(3,5,6),(0,6,7))
EXT=CORE+((7,8,9),(8,10,11),(9,12,13))
CASES=((0,1,1,1,0),(0,0,2,0,1),(0,1,3,1,1),(1,2,3,1,1),(0,3,3,1,1),
       (0,1,4,1,1),(0,2,2,2,0),(0,0,4,0,2),(0,2,4,2,1),(1,2,4,1,1),
       (0,4,3,1,1),(1,0,0,0,0),(0,1,0,0,0),(0,2,0,0,0),(0,0,1,0,0))
def read(p):return [json.loads(line) for line in (ROOT/p).read_bytes().splitlines()]
def star(pairs,c):return [(*p,c) for p in pairs]
def emit():
    atoms=[]
    for atom in read(OLD)[0]['atoms']:
        atoms.append(atom|{'source_path':OLD,'source_record':0})
    assert [a['name'] for a in atoms]==['tree','core_pair','ext_pair','core']
    ic=read(IC)[0]
    assert ic['roles']=='IC' and ic['index']==0 and ic['arithmetic']['status']=='integer'
    iei=read(IEI)[3531]
    assert iei['index']==3531 and iei['raw_rows']==[28,28,56] and iei['arithmetic']['status']=='integer'
    for name,record,n,edges,T,path in (
        ('ic',ic,24,list(EXT)+[tuple(v+14 for v in e) for e in CORE]+star(ic['first_pairs'],22)+star(ic['second_pairs'],23),(22,23),IC),
        ('iei',iei,31,list(EXT)+[tuple(v+14 for v in e) for e in EXT]+[e for ps,c in zip(iei['pairs'],(28,29,30),strict=True) for e in star(ps,c)],(28,29,30),IEI)):
        result=record['arithmetic']
        translation=1-min(result['x'])
        atoms.append({'name':name,'source_path':path,'source_record':record['index'],
                      'source_vertices':list(range(n)),'translation':translation,
                      'x':[v+translation for v in result['x']],'edges':edges,'mid':result['mid'],'T':T})
    lookup={a['name']:a for a in atoms}
    M=max(v for atom in atoms for v in atom['x'])
    B=4*M+6
    print(json.dumps({'kind':'atoms','atoms':atoms,'M':M,'B':B},sort_keys=True))
    for r,a,e,y,z in CASES:
        assert min(r,a,e,y,z)>=0 and a>=y and e>=y+2*z and r+a+e>0
        p,epsilon=divmod(a-y,2)
        q=e-y-2*z
        names=['tree']*r+['core_pair']*p+['ext_pair']*q+['ic']*y+['iei']*z+['core']*epsilon
        x,edges,mid,T,copies=[],[],[],[],[]
        for j,name in enumerate(names):
            atom=lookup[name]
            offset=len(x)
            x.extend(B**(2*j)*(B+v) for v in atom['x'])
            edges.extend(tuple(v+offset for v in edge) for edge in atom['edges'])
            mid.extend(v+offset for v in atom['mid'])
            T.extend(v+offset for v in atom['T'])
            copies.append({'atom':name,'j':j,'offset':offset,'n':len(atom['x'])})
        assert len(x)==10*r+17*p+16*q+24*y+31*z+8*epsilon
        assert len(edges)==7*r+13*p+14*q+19*y+25*z+5*epsilon
        assert len(T)==r+p+2*e-z
        print(json.dumps({'kind':'family_example','r':r,'a':a,'e':e,'y':y,'z':z,'p':p,'q':q,'epsilon':epsilon,
                          'M':M,'B':B,'copies':copies,'x':x,'edges':edges,'mid':mid,'T':T,'n':len(x),'m':len(edges),
                          'b_expected':len(T),'k_expected':e-z,'tauR_expected':3*r+6*p+5*q+8*y+10*z+3*epsilon,
                          'tauH_expected':4*r+7*p+6*q+9*y+12*z+3*epsilon},sort_keys=True))
    print(json.dumps({'kind':'summary','atoms':6,'family_examples':len(CASES),'status':'constructed; separate proof and checks required'},sort_keys=True))
if __name__=='__main__':
    runpy.run_path(str(ROOT/'scripts/rs0004_refined_io.py'))['run'](SELF,emit,{},'construction')
