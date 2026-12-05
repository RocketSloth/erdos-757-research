#!/usr/bin/env python3
"""Separate six-atom, direct mixed geometry and refined-family identity checks."""
from collections import Counter
from functools import cache
from itertools import combinations,product
import json
from math import comb
from pathlib import Path
import runpy
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/verify_rs0004_refined.py'
INPUT='audits/phase28-rs0004-refined-families/construction.jsonl'
INPUT_PIN='7c5c8a2e81c7d96f0d7e4d38a23d38dcc630def4668d484153ed4880eef987de'
CORE=((0,1,2),(2,3,4),(1,4,5),(3,5,6),(0,6,7))
EXT=CORE+((7,8,9),(8,10,11),(9,12,13))
TREE=((0,3,6),(0,1,2),(3,4,5),(6,7,8))
def shifted(es,d):return tuple(tuple(v+d for v in e) for e in es)
def read(p):return [json.loads(s) for s in (ROOT/p).read_bytes().splitlines()]
def components(vertices,edges):
    left=set(vertices)
    result=[]
    while left:
        seen={min(left)}
        while True:
            new=seen|{v for edge in edges if seen&set(edge) for v in edge}
            if new==seen:break
            seen=new
        assert seen<=left
        result.append(tuple(sorted(seen)))
        left-=seen
    return tuple(result)
def geometry(x,edges,mid):
    n=len(x)
    assert len(set(x))==n and all(type(v)is int and v>0 for v in x)
    sums={x[a]+x[b]:(a,b) for a,b in combinations(range(n),2)}
    assert len(sums)==comb(n,2)
    actual={(tuple(sorted((*sums[2*x[m]],m))),m) for m in range(n) if 2*x[m] in sums}
    assert actual==set(zip(edges,mid,strict=True))
    assert len(mid)==len(set(mid))==len(edges)
    for a,b,c,d in combinations(x,4):
        assert len({abs(b-a),abs(c-a),abs(d-a),abs(c-b),abs(d-b),abs(d-c)})>=5
    return comb(n,4)
def minimum_covers(vertices,edges):
    for size in range(len(vertices)+1):
        found=[c for c in combinations(vertices,size) if all(set(c)&set(e) for e in edges)]
        if found:return size,found
    raise AssertionError('No cover')
def exact_cover(edges):
    incidence={v:sum(1<<i for i,e in enumerate(edges) if v in e) for v in {v for e in edges for v in e}}
    @cache
    def solve(left):
        if not left:return ()
        i=max((i for i in range(len(edges)) if left>>i&1),key=lambda i:sum((left&incidence[v]).bit_count() for v in edges[i]))
        candidates=[tuple(sorted((v,)+solve(left&~incidence[v]))) for v in edges[i]]
        return min(candidates,key=lambda c:(len(c),c))
    cover=solve((1<<len(edges))-1)
    assert len(cover)==len(set(cover)) and all(set(e)&set(cover) for e in edges)
    return cover
def multiplicities(r,a,e,y,z):
    assert all(type(v)is int and v>=0 for v in (r,a,e,y,z))
    assert a>=y and e>=y+2*z and r+a+e>0
    p,epsilon=divmod(a-y,2)
    return {'tree':r,'core_pair':p,'ext_pair':e-y-2*z,'ic':y,'iei':z,'core':epsilon}
def emit():
    # Only the older independent matching implementation is reused. No
    # producer/submitted solver/previous gluing-verifier import occurs.
    library=runpy.run_path(str(ROOT/'scripts/independent_rs0004_mixed_arithmetic.py'))
    data=read(INPUT)
    assert len(data)==17 and data[0]['kind']=='atoms' and data[-1]['kind']=='summary'
    atoms={a['name']:a for a in data[0]['atoms']}
    old={a['name']:a for a in read('audits/phase28-rs0004-affine-gluing/construction.jsonl')[0]['atoms']}
    assert set(atoms)==set(old)|{'ic','iei'}
    for name,atom in old.items():
        assert {k:atoms[name][k] for k in atom}==atom
    ic=read('audits/phase28-rs0004-mixed-arithmetic/arithmetic.jsonl')[0]
    iei=read('audits/phase28-rs0004-iei-triples/construction.jsonl')[3531]
    assert ic['roles']=='IC' and ic['index']==0 and iei['raw_rows']==[28,28,56]
    for name,row in [('ic',ic),('iei',iei)]:
        translation=1-min(row['arithmetic']['x'])
        assert atoms[name]['translation']==translation
        assert atoms[name]['x']==[v+translation for v in row['arithmetic']['x']]
        assert atoms[name]['mid']==row['arithmetic']['mid']
        assert atoms[name]['source_record']==row['index']
    literal={
      'tree':(TREE+((0,4,9),(1,7,9),(2,8,9)),(9,),((tuple(range(9)),TREE,'tree'),)),
      'core_pair':(CORE+shifted(CORE,8)+((0,4,16),(7,15,16),(8,12,16)),(16,),
                   ((tuple(range(8)),CORE,'core'),(tuple(range(8,16)),shifted(CORE,8),'core'))),
      'ext_pair':(EXT+((0,4,14),(7,10,14),(8,12,14),(6,9,15),(10,12,15),(11,13,15)),(14,15),((tuple(range(14)),EXT,'ext'),)),
      'core':(CORE,(),((tuple(range(8)),CORE,'core'),)),
      'ic':(EXT+shifted(CORE,14)+((0,8,22),(10,12,22),(11,13,22),(4,6,23),(7,21,23),(14,18,23)),(22,23),
             ((tuple(range(14)),EXT,'ext'),(tuple(range(14,22)),shifted(CORE,14),'core'))),
      'iei':(EXT+shifted(EXT,14)+((0,8,28),(10,12,28),(11,13,28),(14,22,29),(24,26,29),(25,27,29),(4,6,30),(7,21,30),(18,20,30)),(28,29,30),
              ((tuple(range(14)),EXT,'ext'),(tuple(range(14,28)),shifted(EXT,14),'ext'))),
    }
    expected={'tree':(10,7,1,3,4,1,0,0,0,0),'core_pair':(17,13,1,6,7,0,2,0,0,0),
              'ext_pair':(16,14,2,5,6,0,0,1,0,0),'core':(8,5,0,3,3,0,1,0,0,0),
              'ic':(24,19,2,8,9,0,1,1,1,0),'iei':(31,25,3,10,12,0,0,2,0,1)}
    stats={}
    atom_fours=0
    for name,(edges,T,parts) in literal.items():
        atom=atoms[name]
        n=len(atom['x'])
        assert tuple(map(tuple,atom['edges']))==edges and tuple(atom['T'])==T
        atom_fours+=geometry(atom['x'],edges,tuple(atom['mid']))
        assert components(range(n),edges)==(tuple(range(n)),)
        degree=Counter(v for e in edges for v in e)
        assert set(degree)==set(range(n)) and max(degree.values())<=3 and all(degree[c]==3 for c in T)
        assert all(len(set(e)&set(f))<=1 for e,f in combinations(edges,2))
        assert all(len(set(e)&set(T))<=1 for e in edges)
        assert all(any(v in e and set(e)&set(T) for e in edges) for v in range(n) if degree[v]==3 and v not in T)
        assert all(sorted(Counter(v for e in five for v in e).values())!=[2]*6+[3] for five in combinations(edges,5))
        library['hereditary'](n,edges)
        residual=tuple(e for e in edges if not set(e)&set(T))
        rv=tuple(v for v in range(n) if v not in T)
        assert components(rv,residual)==tuple(part[0] for part in parts)
        assert set(residual)==set(e for _,es,_ in parts for e in es)
        families=[]
        tauR=0
        coverR=[]
        for vs,es,tag in parts:
            tau,cs=minimum_covers(vs,es)
            tauR+=tau
            coverR.extend(cs[0])
            families.append(cs)
        full_family=[frozenset(v for c in selected for v in c) for selected in product(*families)]
        assert all(len(c)==tauR and all(set(e)&c for e in residual) for c in full_family)
        labels={v:tag for vs,_,tag in parts for v in vs}
        counts=Counter(tag for _,_,tag in parts)
        yy=zz=0
        for center in T:
            pairs=[set(e)-{center} for e in edges if center in e]
            assert len(pairs)==3 and len(set.union(*pairs))==6
            assert all(not p<=set(e) for p in pairs for e in residual)
            assert not any(all(p&cover for p in pairs) for cover in full_family)
            touched={i for i,(vs,_,_) in enumerate(parts) if set(vs)&set.union(*pairs)}
            tags=sorted(parts[i][2] for i in touched)
            yy+=tags==['core','ext']
            zz+=tags==['ext','ext']
        coverH=exact_cover(edges)
        tauH=len(coverH)
        result=(n,len(edges),len(T),tauR,tauH,counts['tree'],counts['core'],counts['ext'],yy,zz)
        assert result==expected[name],(name,result)
        stats[name]=dict(zip(('n','m','b','tauR','tauH','r','a','e','y','z'),result,strict=True))|{'coverR':coverR,'coverH':coverH}
        print(json.dumps({'kind':'verified_atom','name':name,**stats[name],'residual_minimum_cover_count':len(full_family),
                          'four_subsets':comb(n,4),'five_edge_subsets':comb(len(edges),5)},sort_keys=True))
    # Finite algebra checks include both parity classes, boundary/interior
    # incidence constraints and zero multiplicities. The written proof is
    # what establishes the parameter identities without these small cutoffs.
    algebra_cases=0
    for r,a,e,y,z in product(range(5),range(8),range(8),range(8),range(5)):
        if a<y or e<y+2*z or r+a+e==0:continue
        mult=multiplicities(r,a,e,y,z)
        totals={key:sum(mult[name]*s[key] for name,s in stats.items()) for key in ('n','m','b','tauR','tauH','r','a','e','y','z')}
        assert (totals['r'],totals['a'],totals['e'],totals['y'],totals['z'])==(r,a,e,y,z)
        assert totals['b']==r+(a-y)//2+2*e-z
        assert totals['b']-totals['tauH']+totals['tauR']==e-z
        assert 88*totals['n']+53*totals['m']-300*totals['tauH']>0
        algebra_cases+=1
    invalid=((0,0,0,0,0),(0,0,1,1,0),(0,1,0,1,0),(0,0,1,0,1),(-1,0,0,0,0))
    for values in invalid:
        try:multiplicities(*values)
        except AssertionError:pass
        else:raise AssertionError(('invalid input admitted',values))
    M=max(v for atom in atoms.values() for v in atom['x'])
    B=4*M+6
    assert data[0]['M']==M and data[0]['B']==B
    cases=((0,1,1,1,0),(0,0,2,0,1),(0,1,3,1,1),(1,2,3,1,1),(0,3,3,1,1),
           (0,1,4,1,1),(0,2,2,2,0),(0,0,4,0,2),(0,2,4,2,1),(1,2,4,1,1),
           (0,4,3,1,1),(1,0,0,0,0),(0,1,0,0,0),(0,2,0,0,0),(0,0,1,0,0))
    assert [tuple(row[k] for k in ('r','a','e','y','z')) for row in data[1:-1]]==list(cases)
    family_fours=0
    for row in data[1:-1]:
        r,a,e,y,z=(row[k] for k in ('r','a','e','y','z'))
        mult=multiplicities(r,a,e,y,z)
        names=[name for name,count in mult.items() for _ in range(count)]
        values,edges,mid,T,coverR,coverH=[],[],[],[],[],[]
        component_sets=[]
        totals=Counter()
        for j,name in enumerate(names):
            atom=atoms[name]
            offset=len(values)
            assert row['copies'][j]=={'atom':name,'j':j,'offset':offset,'n':len(atom['x'])}
            values.extend((B+v)*B**(2*j) for v in atom['x'])
            edges.extend(tuple(v+offset for v in es) for es in atom['edges'])
            mid.extend(v+offset for v in atom['mid'])
            T.extend(v+offset for v in atom['T'])
            coverR.extend(v+offset for v in stats[name]['coverR'])
            coverH.extend(v+offset for v in stats[name]['coverH'])
            component_sets.append(tuple(range(offset,len(values))))
            totals.update({k:stats[name][k] for k in ('n','m','b','tauR','tauH','r','a','e','y','z')})
        assert row['x']==values and row['edges']==list(map(list,edges)) and row['mid']==mid and row['T']==T
        assert row['M']==M and row['B']==B and len(row['copies'])==len(names)
        assert components(range(len(values)),edges)==tuple(component_sets)
        assert (totals['r'],totals['a'],totals['e'],totals['y'],totals['z'])==(r,a,e,y,z)
        assert len(values)==totals['n']==row['n'] and len(edges)==totals['m']==row['m']
        p,epsilon=divmod(a-y,2)
        q=e-y-2*z
        assert (row['p'],row['q'],row['epsilon'])==(p,q,epsilon)
        assert row['n']==10*r+17*p+16*q+24*y+31*z+8*epsilon
        assert row['m']==7*r+13*p+14*q+19*y+25*z+5*epsilon
        assert len(T)==totals['b']==row['b_expected']==r+p+2*e-z
        assert len(coverR)==totals['tauR']==row['tauR_expected']==3*r+6*p+5*q+8*y+10*z+3*epsilon
        assert len(coverH)==totals['tauH']==row['tauH_expected']==4*r+7*p+6*q+9*y+12*z+3*epsilon
        assert all(set(es)&set(coverH) for es in edges)
        assert all(set(es)&set(coverR) for es in edges if not set(es)&set(T))
        k=len(T)-totals['tauH']+totals['tauR']
        assert k==row['k_expected']==e-z
        slack=88*len(values)+53*len(edges)-300*totals['tauH']
        assert slack==51*r+85*p+350*q+419*y+453*z+69*epsilon>0
        family_fours+=geometry(values,tuple(edges),tuple(mid))
        print(json.dumps({'kind':'verified_family_example',**dict(totals),'t':len(T),'k':k,'weighted_slack':slack,
                          'H_components':len(names),'minimum_residual_cover':coverR,'minimum_host_cover':coverH,
                          'four_subsets':comb(len(values),4),'method':'direct geometry and verified exact disjoint atomic decomposition'},sort_keys=True))
    print(json.dumps({'kind':'summary','atoms':6,'examples':15,'atomic_four_subsets':atom_fours,'family_four_subsets':family_fours,
                      'small_parameter_algebra_cases':algebra_cases,'invalid_domain_controls':len(invalid),
                      'proof_scope':'uniform written refined E15 equality-family construction, pending distinct review',
                      'universal_density_result':False},sort_keys=True))
if __name__=='__main__':
    runpy.run_path(str(ROOT/'scripts/rs0004_refined_io.py'))['run'](SELF,emit,{INPUT:INPUT_PIN},'independent')
