"""Independent graph counts and full-product EXT14 cross checks; no source imports."""
import argparse
from collections import Counter
from itertools import combinations, permutations, product
import hashlib
import json
from pathlib import Path

EXT=((0,1,2),(2,3,4),(1,4,5),(3,5,6),(0,6,7),(7,8,9),(8,10,11),(9,12,13))
PINS={'rank3-cross.jsonl':'2cc2734bc5949bf964b47e406323eb79d311960322e73e7ccc49ba1b22dca094',
      'rank4-cross.jsonl':'570b88419f1133f7cef52a80dec8f0e2d7e977874fe049cb123847c3ca0baa65'}

def rows(path): return [json.loads(x) for x in path.read_bytes().splitlines()]
def choose2(n): return n*(n-1)//2

def triple_matchings(vertices,edges):
    """Count 3-matchings through each possible first edge, then divide by 3."""
    vertices=tuple(vertices)
    edge_set={tuple(sorted(e)) for e in edges}
    deg=Counter(v for e in edge_set for v in e)
    total=0
    for a,b in edge_set:
        m=len(edge_set)-deg[a]-deg[b]+1
        adjacent=0
        for v in vertices:
            if v not in (a,b):
                d=deg[v]-((min(a,v),max(a,v)) in edge_set)-((min(b,v),max(b,v)) in edge_set)
                adjacent+=choose2(d)
        total+=choose2(m)-adjacent
    assert total%3==0
    return total//3

def template(connectors):
    blocks=tuple(tuple(range(3*i,3*i+3)) for i in range(2*len(connectors)+1))
    used=Counter()
    expanded=[]
    for c in connectors:
        expanded.append(tuple(blocks[b][used[b]] for b in c))
        used.update(c)
    covers=tuple(c for c in product(*blocks) if all(set(c)&set(e) for e in expanded))
    assert covers
    return blocks,tuple(expanded),covers

def exhaustive_product(free,left_covers,right_covers,n):
    """Explicit Cartesian cover bitsets, independent of local endpoint routing."""
    r=len(right_covers)
    repeated=sum(1<<(r*i) for i in range(len(left_covers)))
    right_all=(1<<r)-1
    vertex=[0]*n
    for v in range(14):
        vertex[v]=sum(right_all<<(r*i) for i,c in enumerate(left_covers) if v in c)
    for v in range(14,n):
        local=sum(1<<i for i,c in enumerate(right_covers) if v in c)
        vertex[v]=local*repeated
    assert all(vertex)
    pair_covers=[vertex[a]|vertex[b] for a,b in free]
    free_index={p:i for i,p in enumerate(free)}
    observed=set()
    for i,j in combinations(range(len(free)),2):
        p,q=free[i],free[j]
        used=set(p+q)
        if len(used)!=4: continue
        common=pair_covers[i]&pair_covers[j]
        absent=[v for v,vm in enumerate(vertex) if not common&vm and v not in used]
        # Exactly those free third pairs with neither endpoint in any common
        # cover fail. Form them on the unsupported vertices, not a tail mask.
        for third in combinations(absent,2):
            k=free_index.get(third,-1)
            if k<=j: continue
            support=used|set(third)
            if min(support)<14<=max(support): observed.add((p,q,third))
    return observed

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('audit',type=Path)
    a=p.parse_args().audit
    for name,want in PINS.items():
        assert hashlib.sha256((a/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==want,name
    # Check the counting formula against direct enumerations on every graph
    # on four vertices and all <=3-edge graphs on six vertices.
    controls=0
    for n,cap in ((4,6),(6,3)):
        universe=list(combinations(range(n),2))
        for k in range(cap+1):
            for es in combinations(universe,k):
                direct=sum(len(set(sum(triple,())))==6 for triple in combinations(es,3))
                assert triple_matchings(range(n),es)==direct
                controls+=1
    left=[]
    for k in range(15):
        left=[c for c in combinations(range(14),k) if all(set(c)&set(e) for e in EXT)]
        if left: break
    assert k==5 and len(left)==73
    total=0
    for rank in (3,4):
        batch=rows(a/f'rank{rank}-cross.jsonl')[1:-1]
        assert len(batch)=={3:2,4:3}[rank]
        for index,row in enumerate(batch):
            blocks,connectors,right=template(row['connectors'])
            n=14+3*len(blocks)
            edges=EXT+tuple(tuple(v+14 for v in e) for e in blocks+connectors)
            right=tuple(tuple(v+14 for v in c) for c in right)
            free=[(u,v) for u,v in combinations(range(n),2) if not any(u in e and v in e for e in edges)]
            cross=triple_matchings(range(n),free)
            cross-=triple_matchings(range(14),[e for e in free if e[1]<14])
            cross-=triple_matchings(range(14,n),[e for e in free if e[0]>=14])
            assert len(free)==row['free_pairs'] and [len(left),len(right)]==row['min_covers']
            assert cross==row['cross_triples']
            expected={tuple(zip(pendant,perm)) for pendant in ((8,10,11),(9,12,13))
                      for block in blocks for perm in permutations(tuple(v+14 for v in block))}
            observed={tuple(map(tuple,r['pairs'])) for r in row['rows']}
            assert observed==expected and len(observed)==row['cross_obstructions']
            for r in row['rows']:
                ps=r['pairs']
                # Each side's three endpoints form an edge hit exactly once
                # by each minimum cover. Together they form centered F7.
                l=tuple(pair[0] for pair in ps)
                rr=tuple(pair[1] for pair in ps)
                assert tuple(sorted(l)) in EXT and tuple(sorted(rr)) in edges
                assert all(len(set(c)&set(l))==1 for c in left)
                assert all(len(set(c)&set(rr))==1 for c in right)
                assert r['center_f7'] and n in r['full_f7_centers']
            full=(rank,index) in ((3,1),(4,2))
            if full: assert exhaustive_product(free,left,right,n)==expected
            total+=cross
            print(json.dumps({'rank':rank,'representative':index,'minimum_covers':len(right),
                              'cross_triples':cross,'obstruction_pattern_rows':len(expected),
                              'independent_full_product_exhausted':full},sort_keys=True),flush=True)
    assert total==185343846
    print(json.dumps({'independent_count_controls':controls,'total_cross_triples':total,
                      'full_product_representatives':[[3,1],[4,2]],'input_lf_sha256':PINS},sort_keys=True))
    print('INDEPENDENT HIGHER EXT14 AUDIT PASS')

if __name__=='__main__':
    if not __debug__: raise SystemExit('Assertions required')
    main()
