#!/usr/bin/env python3
"""Construct actual low-rank CORE8 union restrictions and local forbidden maps."""
from collections import Counter
from hashlib import sha256
from itertools import permutations,product
import json
from pathlib import Path
import runpy
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/restrict_rs0004_core_low.py'
IO='scripts/rs0004_core_low_io.py'
IO_PIN='2edcb77cd55f5f25f34b6d154980e063d8eb0cff75a1e40fb61fe6c1b667154e'
GAPS='audits/phase28-rs0004-coverage/gaps.jsonl'
SOURCE='audits/phase28-rs0004/core-tree-rank2.jsonl'
MIXED='audits/phase28-rs0004/mixed.jsonl'
RANK2='audits/phase28-rs0004/rank2.jsonl'
CLAW=((0,3,6),(0,1,2),(3,4,5),(6,7,8),(1,4,9),(2,7,9),(5,8,9))
TREE2=tuple(tuple(range(3*i,3*i+3)) for i in range(5))+((0,3,6),(1,9,12))
PATTERN2=TREE2+((0,10,15),(2,13,15),(11,14,15))
def read(path):return [json.loads(line) for line in (ROOT/path).read_bytes().splitlines()]
def pairs_key(ps):return tuple(tuple(p) for p in ps)
def host(table,row):
    residual=tuple(map(tuple,table['residual_edges']))
    center=1+max(v for e in residual for v in e)
    return residual+tuple(tuple(sorted((*p,center))) for p in row['pairs'])
def contains(pattern,mapping,target):
    assert len(mapping)==len(set(mapping))==1+max(v for e in pattern for v in e)
    return {frozenset(mapping[v] for v in e) for e in pattern}<=set(map(frozenset,target))
def emit():
    tables=read(SOURCE)
    gaps=read(GAPS)
    assert len(gaps)==96 and Counter(g['record'] for g in gaps)=={1:32,2:64}
    parents={1:(MIXED,2,read(MIXED)[2]),2:(RANK2,0,read(RANK2)[0])}
    proof=read('audits/phase28-rs0004-rank2-arithmetic/orientation-obstructions.jsonl')[-1]
    maps={r['raw_row']:r['local_map_to_152'] for r in proof['nonrealizable_rows']}
    assert len(maps)==16 and proof['orientations']==4149
    canonical=host(parents[2][2],parents[2][2]['rows'][152])[8:]
    assert tuple(tuple(v-14 for v in e) for e in canonical)==PATTERN2
    claw_negative={pairs_key(r['pairs']) for r in read('audits/phase28-rs0004/followup.jsonl')[0]['restricted_claw_negative_certificates']}
    counts=Counter()
    for gap in gaps:
        rank=gap['record']
        assert gap['path']==SOURCE and rank in (1,2)
        raw=gap['raw_row']
        table=tables[rank]
        row=table['rows'][raw]
        assert table['rank']==rank and row['pairs']==gap['labeled_pairs']['pairs']
        assert sha256(json.dumps(row,sort_keys=True,separators=(',',':')).encode()).hexdigest()==gap['raw_row_sha256']
        assert row['degree_capacity'] and not row['full_f7_centers'] and row['hereditary_failure'] is None
        parent_path,parent_record,parent_table=parents[rank]
        target_parent=tuple(tuple(v+6 for v in p) for p in row['pairs'])
        matches=[j for j,r in enumerate(parent_table['rows']) if pairs_key(r['pairs'])==target_parent]
        assert len(matches)==1
        parent_raw=matches[0]
        parent=parent_table['rows'][parent_raw]
        assert parent['degree_capacity'] and not parent['full_f7_centers'] and parent['hereditary_failure'] is None
        full_parent=host(parent_table,parent)
        keep=tuple(range(8))+tuple(range(14,1+max(v for e in full_parent for v in e)))
        to_new={v:i for i,v in enumerate(keep)}
        edges=host(table,row)
        assert len(keep)==(18 if rank==1 else 24)
        assert {frozenset(to_new[v] for v in e) for e in full_parent if all(v in to_new for v in e)}==set(map(frozenset,edges))
        result={'kind':'host','source_path':SOURCE,'record':rank,'raw_row':raw,'rank':rank,'pairs':row['pairs'],
                'raw_row_sha256':gap['raw_row_sha256'],'parent_path':parent_path,'parent_record':parent_record,
                'parent_raw_row':parent_raw,'parent_arithmetic':parent['arithmetic']['status'],'new_to_parent':keep}
        if parent['arithmetic']['status']=='integer':
            arithmetic=parent['arithmetic']
            mid_by_edge=dict(zip(full_parent,arithmetic['mid'],strict=True))
            result.update(status='integer',x=[arithmetic['x'][v] for v in keep],
                          mid=[to_new[mid_by_edge[tuple(sorted(keep[v] for v in e))]] for e in edges])
        else:
            assert parent['arithmetic']['status']=='undecided' and parent['arithmetic']['tried']==128
            if rank==1:
                assert pairs_key(parent['pairs']) in claw_negative
                candidates=[]
                for ports in permutations((8,11,14)):
                    for others in product(*(permutations((p+1,p+2)) for p in ports)):
                        mapping=tuple(v for port,vs in zip(ports,others) for v in (port,*vs))+(17,)
                        if contains(CLAW,mapping,edges):candidates.append(mapping)
                assert candidates
                mapping=min(candidates)
                pattern='claw10'
            else:
                perm=maps[parent_raw]
                assert sorted(perm)==list(range(16))
                mapping=tuple(8+perm.index(v) for v in range(16))
                assert contains(PATTERN2,mapping,edges)
                pattern='rank2-local16'
            result.update(status='excluded',pattern=pattern,pattern_to_source=mapping)
        counts[(rank,result['status'])]+=1
        print(json.dumps(result,sort_keys=True))
    assert counts=={(1,'integer'):24,(1,'excluded'):8,(2,'integer'):48,(2,'excluded'):16}
    print(json.dumps({'kind':'summary','classified':96,'integer':72,'excluded':24,'new_midpoint_searches':0,
                      'by_rank':{str(rank):{status:counts[(rank,status)] for status in ('integer','excluded')} for rank in (1,2)}},sort_keys=True))
if __name__=='__main__':
    assert sha256((ROOT/IO).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==IO_PIN
    runpy.run_path(str(ROOT/IO))['run'](SELF,emit,{},'certificates')
