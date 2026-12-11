#!/usr/bin/env python3
"""Independent intersection matching DP and literal small-universe covers."""
from pathlib import Path
from functools import cache
from itertools import combinations
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/verify_rs0003_arbitrary_forcing.py'
CERT='audits/phase28-rs0003-arbitrary-forcing/certificates.jsonl';CERT_PIN='64fcd65364ad3fa51712c43c8125f060f007e3ecad2a0670b4338e469fa1d464';SOURCE='audits/phase28-rs0003-zero-cost-families/certificates.jsonl';PRIOR='audits/phase28-rs0003-positive-cost/certificates.jsonl'
def say(**r):print(json.dumps(r,sort_keys=True))
@cache
def table(es):
    adj=[sum(1<<j for j,f in enumerate(es) if i!=j and set(e)&set(f)) for i,e in enumerate(es)];dp=[0]*(1<<len(es))
    for s in range(1,len(dp)):
        b=s&-s;i=b.bit_length()-1;r=s^b;best=dp[r];nb=adj[i]&r
        while nb:
            c=nb&-nb;nb-=c;best=max(best,1+dp[r^c])
        dp[s]=best
    return dp
def verify(vs,es,tau,rows):
    assert vs==sorted(set(vs)) and all(len(e)==len(set(e))==3 and set(e)<=set(vs) for e in es) and max(Counter(v for e in es for v in e).values(),default=0)<=2 and all(len(set(e)&set(f))<=1 for e,f in combinations(es,2))
    dp=table(tuple(map(tuple,es)));full=len(dp)-1;assert tau==len(es)-dp[full];expected=[F for k in range(3) for F in combinations(vs,k)];assert [tuple(r['forced']) for r in rows]==expected;hist=Counter();degreehist=Counter();wrong=0;degree=Counter(v for e in es for v in e)
    for F,r in zip(expected,rows,strict=True):
        hits=[j for j,e in enumerate(es) if set(e)&set(F)];D=sum(1<<j for j in hits);loss=dp[full]-dp[full^D];correction=len(F)-len(hits);extra=correction+loss;C=r['cover']
        assert r['hit_edges']==hits and r['matching_loss']==loss and r['correction']==correction and r['extra']==extra>=0 and len(C)==len(set(C))==tau+extra and set(F)<=set(C)<=set(vs) and all(set(e)&set(C) for e in es)
        hist[len(F),extra,correction]+=1;degreehist[str(tuple(sorted(degree[v] for v in F)))]+=1;wrong+=extra!=loss
    return hist,degreehist,wrong,len(dp)
def brute(n,es,F=()):
    F=set(F)
    for k in range(len(F),n+1):
        for C in combinations(range(n),k):
            if F<=set(C) and all(set(e)&set(C) for e in es):return k
    raise AssertionError('nonempty edge assumption')
def emit():
    a=[json.loads(s) for s in (ROOT/CERT).read_bytes().splitlines()];src=[json.loads(s) for s in (ROOT/SOURCE).read_bytes().splitlines()];prior=[json.loads(s) for s in (ROOT/PRIOR).read_bytes().splitlines()];cs=[r for r in a if r['kind']=='component'];olds=[r for r in src if r['kind']=='component'];ps=[r for r in prior if r['kind']=='component'];hist=Counter();degrees=Counter();total=recovered=wrong=states=0
    assert len(cs)==len(olds)==len(ps)==679
    for i,(c,old,p) in enumerate(zip(cs,olds,ps,strict=True)):
        assert c['id']==old['id']==p['id']==i and c['vertices']==old['vertices']==p['vertices'] and c['edges']==old['edges']==p['edges'] and c['tau']==old['tau']==p['tau'];h,d,w,n=verify(c['vertices'],c['edges'],c['tau'],c['profiles']);hist.update(h);degrees.update(d);wrong+=w;states+=n;total+=len(c['profiles']);lookup={tuple(r['forced']):r for r in c['profiles']}
        for r in p['profiles']:
            if len(r['representatives'])<=2:assert lookup[tuple(r['representatives'])]['extra']==r['extra'];recovered+=1
        say(kind='component_checked',id=i,forced_subsets=len(c['profiles']),matching_states=n)
    # A separate binary include/exclude traversal enumerates every eligible small hypergraph.
    expected=set()
    for n in range(7):
        triples=list(combinations(range(n),3))
        def visit(j,chosen,deg):
            if j==len(triples):expected.add((n,tuple(chosen)));return
            visit(j+1,chosen,deg);e=triples[j]
            if all(deg[v]<2 for v in e) and all(len(set(e)&set(f))<=1 for f in chosen):
                nd=deg.copy()
                for v in e:nd[v]+=1
                visit(j+1,chosen+[e],nd)
        visit(0,[],[0]*n)
    controls=[r for r in a if r['kind']=='small_control'];seen=set();csets=0;ch=Counter()
    for c in controls:
        n,es=c['n'],c['edges'];key=n,tuple(map(tuple,es));assert key not in seen;seen.add(key);verify(list(range(n)),es,c['tau'],c['profiles']);assert brute(n,es)==c['tau']
        for r in c['profiles']:assert brute(n,es,r['forced'])==c['tau']+r['extra'];csets+=1
        ch[n,len(es)]+=1
    assert seen==expected
    g=next(r for r in a if r['kind']=='grouped_or_control');assert g['vertices']==list(range(6)) and g['edges']==[[0,1,2],[3,4,5]] and g['groups']==[[0,3],[0,4],[1,3],[1,4]] and g['tau']==brute(6,g['edges'])==2 and len(g['profiles'])==16
    for bits,r in enumerate(g['profiles']):
        es=g['edges']+[e for j,e in enumerate(g['groups']) if bits>>j&1];minimum=brute(6,es);C=r['cover'];assert r['bits']==bits and r['extra']==minimum-2==int(bits==15) and len(C)==len(set(C))==minimum and set(C)<=set(range(6)) and all(set(e)&set(C) for e in es)
    assert g['force_union']==[0,1,3,4] and g['force_union_extra']==brute(6,g['edges'],g['force_union'])-2==2
    s=a[-1];assert total==29136 and recovered==6045 and s['source_forced_subsets']==total and s['recovered_private_entries']==recovered and s['uncorrected_matching_loss_mismatches']==wrong and s['source_histogram']=={str(k):v for k,v in hist.items()} and s['forced_degree_histogram']==dict(degrees) and s['small_control_hypergraphs']==len(seen) and s['small_control_forced_subsets']==csets and s['control_by_n_m']=={str(k):v for k,v in ch.items()}
    say(kind='summary',components=679,source_forced_subsets=total,recovered_private_entries=recovered,source_matching_states=states,uncorrected_matching_loss_mismatches=wrong,source_histogram={str(k):v for k,v in hist.items()},forced_degree_histogram=dict(degrees),small_control_hypergraphs=len(seen),small_control_forced_subsets=csets,grouped_four_demands_extra=1,forcing_group_union_extra=2,scope='independent matching minima and exhaustive small-universe covers;finite checks are not general proof or human/formal validation;no grouped/source recovery claim')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_arbitrary_forcing_io.py'))['run'](SELF,emit,{CERT:CERT_PIN},'independent')
