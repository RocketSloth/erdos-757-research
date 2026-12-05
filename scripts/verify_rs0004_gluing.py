#!/usr/bin/env python3
"""Adversarial signed-form/four-point census and separate E15-family checking."""
from collections import Counter
from hashlib import sha256
from itertools import combinations
import json
from math import comb
from pathlib import Path
import runpy
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/verify_rs0004_gluing.py'
IO='scripts/rs0004_gluing_io.py'
IO_PIN='68c931e144ed9fda93af7d3ad708a53ad7f176244c22a5f5ba5364a9e08cd2a8'
INPUT='audits/phase28-rs0004-affine-gluing/construction.jsonl'
INPUT_PIN='60d99c246e5c4d5fb5924644542a0b1c6f94e3ceb9f90a3f0b5fbe5a5209f5f1'
OLD='audits/phase28-rs0004-e15-equality/construction.jsonl'
LIB='scripts/independent_rs0004_mixed_arithmetic.py'
CORE=((0,1,2),(2,3,4),(1,4,5),(3,5,6),(0,6,7))
EXT=CORE+((7,8,9),(8,10,11),(9,12,13))
TREE=((0,3,6),(0,1,2),(3,4,5),(6,7,8))
def shifted(edges,offset):return tuple(tuple(v+offset for v in e) for e in edges)
def distances(values):return {abs(a-b) for a,b in combinations(values,2)}
def aps(values):
    result=set()
    for triple in combinations(range(len(values)),3):
        a,b,c=sorted(triple,key=values.__getitem__)
        if values[a]+values[c]==2*values[b]:result.add((triple,b))
    return result
def geometry(edges,values,mid):
    n=len(values)
    assert len(set(values))==n and all(type(v)is int and v>0 for v in values)
    assert len(mid)==len(set(mid))==len(edges)
    assert len({values[a]+values[b] for a,b in combinations(range(n),2)})==comb(n,2)
    assert aps(values)==set(zip(edges,mid,strict=True))
    for four in combinations(values,4):assert len(distances(four))>=5
    return comb(n,4)
def covers(vertices,edges):
    masks=[sum(1<<v for v in e) for e in edges]
    for size in range(len(vertices)+1):
        found=[]
        for selected in combinations(vertices,size):
            bits=sum(1<<v for v in selected)
            if all(bits&m for m in masks):found.append(selected)
        if found:return size,found
    raise AssertionError('No cover')
def census():
    total_forms=total_fours=total_bad=0
    for M in range(1,9):
        B=4*M+6
        points=[(j,x) for j in range(4) for x in range(1,M+1)]
        values=[(B+x)*B**(2*j) for j,x in points]
        assert len(set(values))==len(values)
        powers=[B**i for i in range(8)]
        vectors=[]
        for j,x in points:
            row=[0]*8
            row[2*j],row[2*j+1]=x,1
            vectors.append(tuple(row))
        pair_indices=list(combinations(range(len(points)),2))
        forms=[]
        signed=[]
        for a,b in pair_indices:
            f=tuple(u-v for u,v in zip(vectors[a],vectors[b]))
            assert any(f) and sum(abs(v) for v in f)<=2*(M+1)
            value=values[a]-values[b]
            assert sum(v*p for v,p in zip(f,powers))==value!=0
            forms.append(f)
            signed.append(value)
        count=max_norm=0
        for i,j in combinations(range(len(pair_indices)),2):
            a,b=pair_indices[i]
            c,d=pair_indices[j]
            if points[a][0]==points[b][0]==points[c][0]==points[d][0]:continue
            for sign in (-1,1):
                f=tuple(u-sign*v for u,v in zip(forms[i],forms[j]))
                assert any(f)
                norm=sum(abs(v) for v in f)
                assert norm<=4*M+4
                value=sum(v*p for v,p in zip(f,powers))
                assert value==signed[i]-sign*signed[j] and value!=0
                max_norm=max(max_norm,norm)
                count+=1
        expected=2*(comb(comb(4*M,2),2)-4*comb(comb(M,2),2))
        assert count==expected and max_norm==4*M+4
        expected_aps=set()
        for triple in combinations(range(len(points)),3):
            a,b,c=triple
            if points[a][0]==points[b][0]==points[c][0] and points[a][1]+points[c][1]==2*points[b][1]:
                expected_aps.add((triple,b))
        assert aps(values)==expected_aps
        partitions=Counter()
        least={}
        bad=0
        for four in combinations(range(len(points)),4):
            multiplicities=tuple(sorted(Counter(points[i][0] for i in four).values(),reverse=True))
            label='+'.join(map(str,multiplicities))
            actual=len(distances([values[i] for i in four]))
            if multiplicities==(4,):
                assert actual==len(distances([points[i][1] for i in four]))
                bad+=actual<5
            else:
                assert actual>=5
                if multiplicities!=(3,1):assert actual==6
            least[label]=min(least.get(label,6),actual)
            partitions[label]+=1
        expected_partitions={'4':4*comb(M,4),'3+1':12*comb(M,3)*M,'2+2':6*comb(M,2)**2,
                             '2+1+1':12*comb(M,2)*M*M,'1+1+1+1':M**4}
        assert dict(partitions)=={k:v for k,v in expected_partitions.items() if v}
        assert sum(partitions.values())==comb(4*M,4)
        total_forms+=count
        total_fours+=sum(partitions.values())
        total_bad+=bad
        print(json.dumps({'kind':'complete_small_domain','M':M,'B':B,'tagged_points':4*M,'coordinate_pairs':len(pair_indices),
                          'proper_signed_forms':count,'max_coefficient_l1':max_norm,'four_subsets':sum(partitions.values()),
                          'partition_counts':dict(partitions),'least_distances':least,'retained_APs':len(expected_aps),
                          'bad_intrablock_fours_preserved':bad},sort_keys=True))
    assert total_fours==74292
    assert len(distances((1,2,101,102)))==4
    print(json.dumps({'kind':'failed_weaker_rule','rule':'translation alone','local_sets':[[1,2,3],[101,102,103]],
                      'bad_four':[1,2,101,102],'distinct_distances':4},sort_keys=True))
    bad=[1,2,3,4]
    images=[22+x for x in bad]
    assert len(distances(bad))==len(distances(images))==3
    print(json.dumps({'kind':'hypothesis_control','local_set':bad,'affine_image':images,
                      'distinct_distances':3,'reason':'a bad local four remains bad'},sort_keys=True))
    return total_forms,total_fours,total_bad
def emit():
    total_forms,small_fours,bad_preserved=census()
    library=runpy.run_path(str(ROOT/LIB))
    data=[json.loads(line) for line in (ROOT/INPUT).read_bytes().splitlines()]
    old=json.loads((ROOT/OLD).read_text().splitlines()[0])
    assert len(data)==15 and data[0]['kind']=='atoms' and data[-1]['kind']=='summary'
    atoms={a['name']:a for a in data[0]['atoms']}
    literal={
      'tree':(tuple(range(10)),TREE+((0,4,9),(1,7,9),(2,8,9)),(9,),1,0,0),
      'core_pair':(tuple(range(10,27)),CORE+shifted(CORE,8)+((0,4,16),(7,15,16),(8,12,16)),(16,),0,2,0),
      'ext_pair':(tuple(range(27,43)),EXT+((0,4,14),(7,10,14),(8,12,14),(6,9,15),(10,12,15),(11,13,15)),(14,15),0,0,1),
      'core':(tuple(range(10,18)),CORE,(),0,1,0),
    }
    assert set(atoms)==set(literal)
    stats={}
    for name,(vertices,edges,T,r,a,e) in literal.items():
        atom=atoms[name]
        assert tuple(atom['source_vertices'])==vertices and tuple(map(tuple,atom['edges']))==edges and tuple(atom['T'])==T
        assert atom['translation']==1-min(old['x'][v] for v in vertices)
        assert atom['x']==[old['x'][v]+atom['translation'] for v in vertices]
        geometry(edges,atom['x'],tuple(atom['mid']))
        degree=Counter(v for edge in edges for v in edge)
        assert max(degree.values())<=3 and all(degree[c]==3 for c in T)
        assert all(len(set(edge)&set(T))<=1 for edge in edges)
        assert all(len(set(edge)&set(other))<=1 for edge,other in combinations(edges,2))
        assert all(any(v in edge and set(edge)&set(T) for edge in edges) for v in degree if degree[v]==3 and v not in T)
        assert all(sorted(Counter(v for edge in five for v in edge).values())!=[2]*6+[3] for five in combinations(edges,5))
        library['hereditary'](len(atom['x']),edges)
        residual=tuple(edge for edge in edges if not set(edge)&set(T))
        rv=tuple(v for v in range(len(atom['x'])) if v not in T)
        tau_r,minimum_r=covers(rv,residual)
        tau_h,minimum_h=covers(tuple(range(len(atom['x']))),edges)
        for c in T:
            ps=[set(edge)-{c} for edge in edges if c in edge]
            assert len(ps)==3 and len(set.union(*ps))==6
            assert not any(all(set(cover)&p for p in ps) for cover in minimum_r)
        expected={'tree':(3,4,1),'core_pair':(6,7,1),'ext_pair':(5,6,2),'core':(3,3,0)}[name]
        assert (tau_r,tau_h,len(T))==expected
        stats[name]={'tauR':tau_r,'tauH':tau_h,'b':len(T),'r':r,'a':a,'e':e,
                     'coverR':minimum_r[0],'coverH':minimum_h[0]}
        print(json.dumps({'kind':'verified_atom','name':name,'n':len(atom['x']),'m':len(edges),'t':len(T),'r':r,'a':a,'e':e,
                          'tauR':tau_r,'tauH':tau_h,'minimum_residual_cover_count':len(minimum_r),
                          'minimum_host_cover_count':len(minimum_h),'individually_obstructed':len(T)},sort_keys=True))
    M=max(v for atom in atoms.values() for v in atom['x'])
    B=4*M+6
    assert data[0]['M']==M and data[0]['B']==B
    cases=((1,0,0),(0,2,0),(0,0,1),(0,1,0),(1,2,1),(2,0,0),(0,4,0),(0,0,2),
           (1,3,1),(2,3,1),(1,1,1),(0,3,2),(2,4,2))
    records=data[1:-1]
    assert [(c['r'],c['a'],c['e']) for c in records]==list(cases)
    family_fours=0
    for c in records:
        r,a,e=c['r'],c['a'],c['e']
        p,epsilon=divmod(a,2)
        names=['tree']*r+['core_pair']*p+['ext_pair']*e+['core']*epsilon
        values=[]
        edges,mid,T,coverR,coverH=[],[],[],[],[]
        tauR=tauH=b=rank=cores=exts=0
        for j,name in enumerate(names):
            atom=atoms[name]
            offset=len(values)
            assert c['copies'][j]=={'atom':name,'j':j,'offset':offset,'n':len(atom['x'])}
            values.extend((v+B)*B**(2*j) for v in atom['x'])
            edges.extend(tuple(v+offset for v in edge) for edge in atom['edges'])
            mid.extend(v+offset for v in atom['mid'])
            T.extend(v+offset for v in atom['T'])
            coverR.extend(v+offset for v in stats[name]['coverR'])
            coverH.extend(v+offset for v in stats[name]['coverH'])
            tauR+=stats[name]['tauR'];tauH+=stats[name]['tauH'];b+=stats[name]['b']
            rank+=stats[name]['r'];cores+=stats[name]['a'];exts+=stats[name]['e']
        assert c['M']==M and c['B']==B and c['x']==values and c['edges']==list(map(list,edges)) and c['mid']==mid and c['T']==T
        assert len(c['copies'])==len(names) and (rank,cores,exts)==(r,a,e)
        assert c['n']==len(values)==10*r+17*p+16*e+8*epsilon and c['m']==len(edges)==7*r+13*p+14*e+5*epsilon
        family_fours+=geometry(tuple(edges),values,tuple(mid))
        assert len(coverR)==tauR and len(coverH)==tauH
        assert all(set(edge)&set(coverH) for edge in edges)
        assert all(set(edge)&set(coverR) for edge in edges if not set(edge)&set(T))
        assert tauR==c['tauR_expected']==3*r+6*p+5*e+3*epsilon
        assert tauH==c['tauH_expected']==4*r+7*p+6*e+3*epsilon
        k=len(T)-(tauH-tauR)
        assert b==c['b_expected']==len(T)==r+p+2*e and k==c['k_expected']==e
        assert b==r+a//2+2*e
        slack=88*len(values)+53*len(edges)-300*tauH
        assert slack==51*r+85*p+350*e+69*epsilon and slack>0
        print(json.dumps({'kind':'verified_family_example','r':r,'a':a,'e':e,'p':p,'epsilon':epsilon,'n':len(values),'m':len(edges),
                          't':len(T),'b':b,'y':0,'z':0,'E15_expression':r+a//2+2*e,'tauR':tauR,'tauH':tauH,'k':k,
                          'weighted_slack':slack,'minimum_host_cover':coverH,'minimum_residual_cover':coverR,
                          'four_subsets':comb(len(values),4),'cover_method':'verified atomic minima and exact disjoint AP partition'},sort_keys=True))
    print(json.dumps({'kind':'summary','small_M_max':8,'small_block_labels':4,'complete_small_four_subsets':small_fours,
                      'proper_signed_forms':total_forms,'bad_local_fours_preserved':bad_preserved,'atoms':4,
                      'family_examples':13,'family_four_subsets':family_fours,
                      'universal_proof':'separate written integer-polynomial proof; finite tests are not the proof',
                      'review_status':'AI proof/checks; distinct human/formal review not asserted'},sort_keys=True))
if __name__=='__main__':
    assert sha256((ROOT/IO).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==IO_PIN
    runpy.run_path(str(ROOT/IO))['run'](SELF,emit,{INPUT:INPUT_PIN},'independent')
