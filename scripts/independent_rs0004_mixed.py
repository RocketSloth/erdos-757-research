"""Independent E12-E17 finite checks. Imports no submission algorithms."""
import argparse
from collections import Counter
from itertools import combinations, permutations, product
import hashlib
import json
from pathlib import Path

CORE=((0,1,2),(2,3,4),(1,4,5),(3,5,6),(0,6,7))
EXT=CORE+((7,8,9),(8,10,11),(9,12,13))
CASES={
 'rank2':((0,1,2),(0,3,4)),
 'rank3-star':((0,1,2),(0,3,4),(0,5,6)),
 'rank3-path':((0,1,2),(0,3,4),(1,5,6)),
 'rank4-block-branch':((0,1,2),(0,3,4),(0,5,6),(1,7,8)),
 'rank4-connector-star':((0,1,2),(0,3,4),(1,5,6),(2,7,8)),
 'rank4-connector-path':((0,1,2),(0,3,4),(1,5,6),(3,7,8)),
}
PINS={
 'core-tree-rank2.jsonl':'affa0865ec6d5d3f803be72408a77720091eff6b84f88ba4bbde9c6118d72597',
 'core-tree-rank3-star.jsonl':'d87937d78e6992812083f61682c20481868a08f3d4428ed0290d471f90fc6346',
 'core-tree-rank3-path.jsonl':'8566de14b6a1ba708951fb72fc8e18acff93a1340415e1a18fc3e1bdd0b2596e',
 'core-tree-rank4-block-branch.jsonl':'99e6fc14adf0fecf4b25d8aef7657df84c8f3236a30ba961b402f876ea15694c',
 'core-tree-rank4-connector-star.jsonl':'b69e05959a1ee2798384bb88e0a28f5f8b2525aebdec46b24a5f438a3d387d1b',
 'core-tree-rank4-connector-path.jsonl':'7500a36b66ecb6749d2860f81b65c4d8431860d1d1f87d8ccbba2c4731cb36a3',
 'direct.jsonl':'3567ef2748cfec853476cfa28cbaa5328355ca4e19a12e22524d9f904445e481',
 'mixed.jsonl':'0dc59ebb0f37cd06c0abcc4230cd6887c01cadaa1d2ce8336b49f8752510f1fb',
 'ext14-pairs.jsonl':'7cf0c15313a54bdecd36196a3c21e2e0c8e161d21f2adce91286b246b07c8f68',
}

def load(p): return [json.loads(line) for line in p.read_bytes().splitlines()]
def bm(vs): return sum(1<<v for v in vs)
def shift(es,k): return tuple(tuple(v+k for v in e) for e in es)
def choose2(n): return n*(n-1)//2

def matchings3(vertices,edges):
    es=set(edges)
    deg=Counter(v for e in es for v in e)
    total=0
    for a,b in es:
        remaining=len(es)-deg[a]-deg[b]+1
        adjacent=0
        for v in vertices:
            if v not in (a,b):
                d=deg[v]-((min(a,v),max(a,v)) in es)-((min(b,v),max(b,v)) in es)
                adjacent+=choose2(d)
        total+=choose2(remaining)-adjacent
    assert total%3==0
    return total//3

def minimum_covers(n,edges):
    for k in range(n+1):
        cs=tuple(c for c in combinations(range(n),k) if all(set(c)&set(e) for e in edges))
        if cs: return cs
    raise AssertionError('all vertices cover all edges')

def expand(connectors):
    blocks=tuple(tuple(range(3*i,3*i+3)) for i in range(2*len(connectors)+1))
    used=Counter()
    es=[]
    for con in connectors:
        es.append(tuple(blocks[i][used[i]] for i in con))
        used.update(con)
    covers=tuple(c for c in product(*blocks) if all(set(c)&set(e) for e in es))
    assert covers
    return blocks+tuple(es),covers

def global_product_bad(n,split,cs,free):
    left,right=cs
    r=len(right)
    repeated=sum(1<<(r*i) for i in range(len(left)))
    one=(1<<r)-1
    vm=[sum(one<<(r*i) for i,c in enumerate(left) if v in c) for v in range(split)]
    vm.extend(sum(1<<i for i,c in enumerate(right) if v in c)*repeated for v in range(split,n))
    assert all(vm)
    hits=[vm[a]|vm[b] for a,b in free]
    index={p:i for i,p in enumerate(free)}
    bad=set()
    for i,j in combinations(range(len(free)),2):
        p,q=free[i],free[j]
        used=set(p+q)
        if len(used)!=4: continue
        common=hits[i]&hits[j]
        absent=[v for v in range(n) if v not in used and not common&vm[v]]
        for third in combinations(absent,2):
            if index.get(third,-1)>j: bad.add((p,q,third))
    return bad

def hereditary(edges):
    # For an identical union, a larger edge count dominates all smaller
    # counts. This differs from retaining every (union,count) source state.
    states={0:0}
    for e in map(bm,edges):
        for union,count in tuple(states.items()):
            new=union|e
            count+=1
            if count>new.bit_count()-2: return new
            if count>states.get(new,-1): states[new]=count
    return None

def f7_signature(edges):
    result=set()
    for five in combinations(edges,5):
        d=Counter(v for e in five for v in e)
        if sorted(d.values())==[2]*6+[3]: result.update(v for v,c in d.items() if c==3)
    return sorted(result)

def admissible(r): return r['degree_capacity'] and not r['full_f7_centers'] and r['hereditary_failure'] is None

def check_core(a):
    left=minimum_covers(8,CORE)
    assert len(left)==13 and all(len(c)==3 for c in left)
    source=load(a/'core-tree-rank2.jsonl')
    cases=[('rank0',(),source[0]),('rank1',((0,1,2),),source[1])]
    cases.extend((key,con,source[-1] if key=='rank2' else load(a/f'core-tree-{key}.jsonl')[0])
                 for key,con in CASES.items())
    total=0
    core_internal=None
    for name,con,row in cases:
        tree,right=expand(con)
        size=3*(2*len(con)+1)
        n=8+size
        edges=CORE+shift(tree,8)
        cs=(left,shift(right,8))
        assert set(map(tuple,row['residual_edges']))==set(edges)
        assert [set(map(tuple,part)) for part in row['min_covers_by_component']]==list(map(set,cs))
        free=[p for p in combinations(range(n),2) if not any(set(p)<=set(e) for e in edges)]
        assert free==list(map(tuple,row['free_pairs']))
        counts={'left':matchings3(range(8),[p for p in free if p[1]<8]),
                'right':matchings3(range(8,n),[p for p in free if p[0]>=8])}
        counts['cross']=matchings3(range(n),free)-counts['left']-counts['right']
        assert counts==row['disjoint_triples']
        observed=global_product_bad(n,8,cs,free)
        assert observed=={tuple(map(tuple,r['pairs'])) for r in row['rows']}
        hist=Counter('left' if max(sum(ps,()))<8 else 'right' if min(sum(ps,()))>=8 else 'cross' for ps in observed)
        assert {side:hist[side] for side in counts}==row['obstructions'] and hist['cross']==0
        internal={ps for ps in observed if max(sum(ps,()))<8}
        if core_internal is None: core_internal=internal
        assert internal==core_internal and len(internal)==15
        total+=counts['cross']
        print(json.dumps({'case':name,'covers':list(map(len,cs)),'triples':counts,
                          'exact_obstruction_rows':len(observed),'cross_obstructions':0},sort_keys=True),flush=True)
    # A restriction on CORE8 plus its center independently excludes all15
    # internal patterns, irrespective of the untouched residual component.
    for ps in core_internal:
        host=CORE+tuple((*p,8) for p in ps)
        fail=any(sum(set(e)<=set(vs) for e in host)>len(vs)-2
                 for k in range(2,10) for vs in combinations(range(9),k))
        assert fail
    return total

def check_pairs(a):
    control=a.parent/'recovery-2026-12-04/rs0002-full.stdout.txt'
    assert hashlib.sha256(control.read_bytes().replace(b'\r\n',b'\n')).hexdigest()=='3dc2ba2df687a8b77628e98fc0f1fa0830460b9e51bee26360ebe7abaeba12cd'
    core_core=[r for r in json.loads(control.read_bytes())['two_core']['rows']
               if not r['full_f7_centers'] and r['hall_witness'] is None]
    assert len(core_core)==4 and all({4,12}<=set(sum(r['pairs'],[])) for r in core_core)
    tables={r['case']:r for file in ('direct.jsonl','mixed.jsonl') for r in load(a/file)}
    patterns={role:tuple(sorted(tuple(map(tuple,r['pairs'])) for r in tables[name]['rows']
                               if admissible(r) and all(r['component_endpoints'])))
              for role,name in (('I','ext'),('C','ext-core'),('E','ext-ext'))}
    assert list(map(len,patterns.values()))==[48,4,4]
    assert all({4,7}<=set(sum(ps,())) for role in ('C','E') for ps in patterns[role])
    assert all(18 in sum(ps,()) for ps in patterns['C'])
    assert all({18,21}<=set(sum(ps,())) for ps in patterns['E'])
    results=[]
    for case in load(a/'ext14-pairs.jsonl'):
        roles,neighbors=case['roles'],case['neighbors']
        components={0:EXT}
        for role,j in zip(roles,neighbors):
            if role!='I':
                es=CORE if role=='C' else EXT
                assert j not in components or components[j]==es
                components[j]=es
        offset={}
        edges=()
        n=0
        for j,es in sorted(components.items()):
            offset[j]=n
            edges+=shift(es,n)
            n+=8 if es==CORE else 14
        assert tuple(map(tuple,case['residual_edges']))==edges and case['centers']==[n,n+1]
        def relabel(ps,j): return tuple(tuple(v if v<14 else offset[j]+v-14 for v in p) for p in ps)
        same=roles[0]==roles[1] and neighbors[0]==neighbors[1]
        choices=combinations(patterns[roles[0]],2) if same else product(*(patterns[r] for r in roles))
        supplied={(tuple(map(tuple,r['first_pairs'])),tuple(map(tuple,r['second_pairs']))):r for r in case['rows']}
        stats=Counter(dict.fromkeys(case['counts'],0))
        seen=set()
        for first,second in choices:
            ps,qs=relabel(first,neighbors[0]),relabel(second,neighbors[1])
            key=(ps,qs)
            assert key in supplied and key not in seen
            seen.add(key)
            row=supplied[key]
            host=edges+tuple((*p,n) for p in ps)+tuple((*p,n+1) for p in qs)
            linear=all(len(set(e)&set(f))<=1 for e,f in combinations(host,2))
            cap=max(Counter(v for e in host for v in e).values())<=3
            assert linear==row['linear'] and cap==row['degree_capacity']
            stats['candidates']+=1
            stats['linear']+=linear
            stats['degree_capacity']+=cap
            if linear and cap:
                stats['linear_capacity_pass']+=1
                f7=f7_signature(host)
                bad=hereditary(host)
                assert f7==row['full_f7_centers'] and (bad is None)==(row['hereditary_failure'] is None)
                if row['hereditary_failure'] is not None:
                    s=set(row['hereditary_failure'])
                    assert sum(set(e)<=s for e in host)>len(s)-2
                stats['f7_free_after_linear_capacity']+=not f7
                stats['hereditary_after_linear_capacity']+=bad is None
                stats['joint_survivors']+=not f7 and bad is None
        assert seen==set(supplied) and dict(stats)==case['counts']
        results.append({'roles':roles,'neighbors':neighbors,'counts':dict(sorted(stats.items()))})
        print(json.dumps(results[-1],sort_keys=True),flush=True)
    assert len(results)==8
    return sum(r['counts']['candidates'] for r in results)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('audit',type=Path)
    a=p.parse_args().audit
    for name,want in PINS.items():
        assert hashlib.sha256((a/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==want,name
    # Positive control: six bijections between singleton triples, all bad.
    free=list(product(range(3),range(3,6)))
    expected={tuple(zip(range(3),perm)) for perm in permutations(range(3,6))}
    assert global_product_bad(6,3,(((0,),(1,),(2,)),((3,),(4,),(5,))),free)==expected
    total=check_core(a)
    candidates=check_pairs(a)
    print(json.dumps({'core_tree_cross_triples_checked':total,'core_tree_templates':8,
                      'pair_candidates_checked':candidates,'core_internal_patterns_hereditarily_excluded':15,
                      'arithmetic_tested':0,'input_lf_sha256':PINS},sort_keys=True))
    print('INDEPENDENT CORE8 AND MIXED PAIR AUDIT PASS')

if __name__=='__main__':
    if not __debug__: raise SystemExit('Assertions required')
    main()
