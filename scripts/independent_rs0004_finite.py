"""Independent finite EXT14 audit. Imports no research implementation."""
import argparse
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
import hashlib
import json
from pathlib import Path

EXT = ((0,1,2),(2,3,4),(1,4,5),(3,5,6),(0,6,7),(7,8,9),(8,10,11),(9,12,13))
INPUT_PINS = {
    'capacity.jsonl': '3cabad1c134ededcd59a119010cadc3bf3bef14e4ad0c700b183267af55fcc7c',
    'direct.jsonl': '3567ef2748cfec853476cfa28cbaa5328355ca4e19a12e22524d9f904445e481',
    'extended.jsonl': '5578ad9931e2293a731146b329b33a445212af8e195d716aa585dc07ed4e70b2',
    'followup.jsonl': '86ec85cf263147dcf65daeb3ed75eb76df06a7b2bbbce040e725380fc3db2d01',
    'mixed.jsonl': '0dc59ebb0f37cd06c0abcc4230cd6887c01cadaa1d2ce8336b49f8752510f1fb',
    'rank2.jsonl': '0155c8d33cf558657f315e96b21f5afe601af4274560169d1c48681ef4a8f74a',
}

def matchings(vertices):
    if not vertices:
        yield ()
    else:
        a = vertices[0]
        for j in range(1,len(vertices)):
            for rest in matchings(vertices[1:j]+vertices[j+1:]):
                yield ((a,vertices[j]),)+rest

def read_rows(path):
    return [json.loads(line) for line in path.read_bytes().splitlines()]

def mask(vertices):
    return sum(1<<v for v in vertices)

def positive(x, edges, four_points=True):
    n=len(x)
    assert len(set(x))==n
    assert len({a+b for a,b in combinations(x,2)})==n*(n-1)//2
    actual=set()
    mids=[]
    for tri in combinations(range(n),3):
        i,j,k=sorted(tri,key=x.__getitem__)
        if x[i]+x[k]==2*x[j]:
            actual.add(tri)
            mids.append(j)
    assert actual=={tuple(sorted(e)) for e in edges}
    assert len(set(mids))==len(mids)
    assert all(len(set(a)&set(b))<=1 for a,b in combinations(edges,2))
    count=0
    if four_points:
        for a,b,c,d in combinations(sorted(x),4):
            assert len({b-a,c-a,d-a,c-b,d-b,d-c})>=5
            count+=1
    return count

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('audit',type=Path)
    a=p.parse_args().audit
    for name, expected in INPUT_PINS.items():
        assert hashlib.sha256((a/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==expected, name
    data=[*read_rows(a/'direct.jsonl'),*read_rows(a/'mixed.jsonl'),read_rows(a/'rank2.jsonl')[0]]
    direct=data[0]
    assert tuple(map(tuple,direct['residual_edges']))==EXT
    # A different traversal from the source: six-vertex supports, then all
    # perfect matchings. Check every candidate against explicit minimum covers.
    covers=[]
    for size in range(15):
        covers=[frozenset(c) for c in combinations(range(14),size)
                if all(set(c)&set(e) for e in EXT)]
        if covers: break
    assert size==5 and len(covers)==73
    assert set(covers)==set(map(frozenset,direct['min_covers_by_component'][0]))
    free={pair for pair in combinations(range(14),2) if not any(set(pair)<=set(e) for e in EXT)}
    pairs=[]
    obstructed=set()
    for vertices in combinations(tuple(range(14)),6):
        for ps in matchings(vertices):
            if all(pair in free for pair in ps):
                pairs.append(ps)
                if not any(all(c.intersection(pair) for pair in ps) for c in covers):
                    obstructed.add(tuple(sorted(ps)))
    assert (len(free),len(pairs),len(obstructed))==(67,18083,67)
    assert obstructed=={tuple(map(tuple,r['pairs'])) for r in direct['rows']}
    # Direct-host hereditary test by vertex sets, independent of edge unions.
    for r in direct['rows']:
        host=EXT+tuple((*pair,14) for pair in r['pairs'])
        em=list(map(mask,host))
        fail=any(sum((s&e)==e for e in em)>s.bit_count()-2
                 for s in range(1<<15) if s.bit_count()>=2)
        assert fail==(r['hereditary_failure'] is not None)
    print(json.dumps({'direct_census':{'covers':73,'free_pairs':67,'triples':18083,'obstructions':67,
                                      'all_direct_hereditary_flags_agree':True}},sort_keys=True),flush=True)
    # Validate every supplied row without source helpers, and all positive
    # integer certificates directly from coordinates.
    certificates=four_tests=0
    pool=set()
    for case in data:
        es=tuple(map(tuple,case['residual_edges']))
        n=case['n_residual']
        local=[tuple(map(frozenset,cs)) for cs in case['min_covers_by_component']]
        component_vertices=[set().union(*cs) for cs in local]
        owner={v:i for i,vs in enumerate(component_vertices) for v in vs}
        assert set(owner)==set(range(n))
        # Prove each saved family is the complete minimum-cover list on its
        # component by fresh increasing-cardinality subset enumeration.
        for vs,cs in zip(component_vertices,local):
            component_edges=[set(e) for e in es if set(e)<=vs]
            for k in range(len(vs)+1):
                found={frozenset(c) for c in combinations(sorted(vs),k)
                       if all(set(c)&e for e in component_edges)}
                if found: break
            assert found==set(cs)
        for r in case['rows']:
            ps=r['pairs']
            assert len(set(sum(ps,[])))==6
            # Route all eight choices without forming a Cartesian product of
            # cover families. No successful routing may exist.
            for choice in product(*ps):
                req=[{v for v in choice if owner[v]==i} for i in range(len(local))]
                assert not all(any(need<=c for c in cs) for need,cs in zip(req,local))
            host=es+tuple((*pair,n) for pair in ps)
            degrees=Counter(v for e in host for v in e)
            assert r['degree_capacity']==(max(degrees.values())<=3)
            # In a linear 3-graph this five-edge signature characterizes F7.
            f7=set()
            for five in combinations(host,5):
                d=Counter(v for e in five for v in e)
                if sorted(d.values())==[2]*6+[3]:
                    f7.update(v for v,k in d.items() if k==3)
            assert sorted(f7)==r['full_f7_centers']
            assert (n in f7)==r['center_f7']
            ar=r.get('arithmetic',{})
            if ar.get('status')=='integer':
                four_tests+=positive(ar['x'],host)
                certificates+=1
            if 'arithmetic' in r:
                assert not f7 and r['degree_capacity'] and r['hereditary_failure'] is None
                if r['component_endpoints'][0]:
                    pool.add(frozenset(r['component_endpoints'][0]))
                if case['case']=='ext-ext' and r['component_endpoints'][1]:
                    pool.add(frozenset(v-14 for v in r['component_endpoints'][1]))
        print(json.dumps({'case':case['case'],'recorded_rows_checked':len(case['rows'])},sort_keys=True),flush=True)
    # Independent packing certificate: enumerate all multisets of three
    # supports (including repetition), rather than the recursive source DP.
    cap=Counter({v:3-sum(v in e for e in EXT) for v in range(14)})
    patterns=sorted(pool,key=lambda s:tuple(sorted(s)))
    def fits(ps):
        used=Counter(v for s in ps for v in s)
        return all(used[v]<=cap[v] for v in used)
    triples=list(combinations_with_replacement(patterns,3))
    assert not any(fits(ps) for ps in triples)
    two=next(ps for ps in combinations_with_replacement(patterns,2) if fits(ps))
    follow=read_rows(a/'followup.jsonl')[1]['first_integer_witness_only']
    host=EXT+tuple((*p,14) for p in follow['first_pairs'])+tuple((*p,15) for p in follow['second_pairs'])
    four_tests+=positive(follow['x'],host)
    isolate=read_rows(a/'extended.jsonl')[-1]['isolate_example']
    # Exhaust all 8,783,390 four-point subsets as a separate finite check.
    isolate_four=positive(isolate['coordinates'],isolate['ap_edges'])
    centers=set(isolate['centers'])
    assert len(centers)==18 and all(sum(v in centers for v in e)<=1 for e in isolate['ap_edges'])
    assert {tuple(e) for e in isolate['ap_edges'] if not centers.intersection(e)}==set(EXT)
    assert all(sum(c in e for e in isolate['ap_edges'])==3 for c in centers)
    for c in centers:
        assert sum(c in e and all(v>=14 and v not in centers for v in e if v!=c)
                   for e in isolate['ap_edges'])>=2
    print(json.dumps({'positive_row_certificates':certificates,'row_and_two_center_four_subsets':four_tests,
                      'pooled_patterns':len(patterns),'capacity_triples_checked':len(triples),
                      'packing_max':2,'packing_example':list(map(sorted,two)),
                      'isolated_host_four_subsets':isolate_four,
                      'input_lf_sha256':{p.name:hashlib.sha256(p.read_bytes().replace(b'\r\n',b'\n')).hexdigest()
                                        for p in (a/name for name in sorted(INPUT_PINS))}},sort_keys=True),flush=True)
    print('INDEPENDENT RS0004 FINITE AUDIT PASS')

if __name__=='__main__':
    if not __debug__: raise SystemExit('Assertions required')
    main()
