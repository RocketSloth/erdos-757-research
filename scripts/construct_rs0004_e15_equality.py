#!/usr/bin/env python3
"""One actual43-point integer host testing equality in the scoped E15 count."""
from hashlib import sha256
import json
from pathlib import Path
import runpy
ROOT=Path(__file__).resolve().parents[1]
SELF='scripts/construct_rs0004_e15_equality.py'
IO='scripts/rs0004_e15_io.py'
IO_PIN='a34a111b5ac3c4f5dfd5a5083c9a217222fc831754927248242733b066b2c960'
KERNEL='scripts/audit_rs0002_core8.py'
CORE=((0,1,2),(2,3,4),(1,4,5),(3,5,6),(0,6,7))
EXT=CORE+((7,8,9),(8,10,11),(9,12,13))
TREE=((0,3,6),(0,1,2),(3,4,5),(6,7,8))
def read(path):return [json.loads(line) for line in (ROOT/path).read_bytes().splitlines()]
def emit():
    low=read('audits/phase28-rs0004-core-low-arithmetic/certificates.jsonl')[0]
    assert low['rank']==1 and low['raw_row']==17 and low['status']=='integer'
    tree_pairs=tuple(tuple(v-8 for v in p) for p in low['pairs'])
    tree_edges=TREE+tuple((*p,9) for p in tree_pairs)
    tree_mid=tuple(v-8 for v in low['mid'][5:])
    recovery=json.loads((ROOT/'audits/recovery-2026-12-04/rs0002-full.stdout.txt').read_bytes())
    cc=recovery['two_core']['rows'][10]
    assert cc['cross'] and not cc['full_f7_centers'] and cc['hall_witness'] is None
    cc_edges=CORE+tuple(tuple(v+8 for v in e) for e in CORE)+tuple((*p,16) for p in map(tuple,cc['pairs']))
    cc_mid=tuple(cc['arithmetic']['witness']['mid'])
    ii=read('audits/phase28-rs0004-internal-pairs/arithmetic.jsonl')[0]
    assert ii['index']==0 and ii['roles']=='II' and ii['arithmetic']['status']=='integer'
    ii_edges=EXT+tuple((*p,c) for name,c in (('first_pairs',14),('second_pairs',15)) for p in map(tuple,ii[name]))
    ii_mid=tuple(ii['arithmetic']['mid'])
    blocks=[{'name':'tree','n':10,'edges':tree_edges,'mid':tree_mid,'T':(9,),
             'source':'audits/phase28-rs0004-core-low-arithmetic/certificates.jsonl','record':0},
            {'name':'core_pair','n':17,'edges':cc_edges,'mid':cc_mid,'T':(16,),
             'source':'audits/recovery-2026-12-04/rs0002-full.stdout.txt','row':10},
            {'name':'ext_pair','n':16,'edges':ii_edges,'mid':ii_mid,'T':(14,15),
             'source':'audits/phase28-rs0004-internal-pairs/arithmetic.jsonl','record':0}]
    edges,mid,T=(),(),()
    offset=0
    for block in blocks:
        assert len(block['mid'])==len(set(block['mid']))==len(block['edges'])
        assert all(m in e for e,m in zip(block['edges'],block['mid'],strict=True))
        block['offset']=offset
        edges+=tuple(tuple(v+offset for v in e) for e in block['edges'])
        mid+=tuple(v+offset for v in block['mid'])
        T+=tuple(v+offset for v in block['T'])
        offset+=block['n']
    assert offset==43 and len(edges)==34 and T==(9,26,41,42)
    # Re-realize the whole43-point system; do not paste independently chosen
    # local coordinate lists or assume their union has no new differences/APs.
    kernel=runpy.run_path(str(ROOT/KERNEL))
    result=kernel['realize'](43,edges,[mid])
    assert 'witness' in result,result
    raw_x=result['witness']['x']
    shift=1-min(raw_x)
    x=tuple(v+shift for v in raw_x)
    print(json.dumps({'kind':'integer_host','n':43,'m':34,'edges':edges,'T':T,'mid':mid,'raw_x':raw_x,
                      'translation':shift,'x':x,'blocks':blocks,'midpoint_choices_tried':1},sort_keys=True))
    print(json.dumps({'kind':'summary','status':'integer_constructed','n':43,'m':34,'t':4,
                      'scoped_equality_status':'requires_separate_verification'},sort_keys=True))
if __name__=='__main__':
    assert sha256((ROOT/IO).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==IO_PIN
    runpy.run_path(str(ROOT/IO))['run'](SELF,emit,{},'construction')
