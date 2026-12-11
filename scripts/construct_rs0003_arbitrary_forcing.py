#!/usr/bin/env python3
"""Direct forced covers on all source vertices and exhaustive small residuals."""
from pathlib import Path
from functools import cache
from itertools import combinations
from collections import Counter
import json,runpy
ROOT=Path(__file__).resolve().parents[1];SELF='scripts/construct_rs0003_arbitrary_forcing.py'
SOURCE='audits/phase28-rs0003-zero-cost-families/certificates.jsonl';PRIOR='audits/phase28-rs0003-positive-cost/certificates.jsonl'
def say(**r):print(json.dumps(r,sort_keys=True))
def mask(vs):return sum(1<<v for v in set(vs))
@cache
def cover(es):
    if not es:return 0
    bits=es[0];choices=[]
    while bits:
        b=bits&-bits;bits-=b;choices.append(b|cover(tuple(e for e in es if not e&b)))
    return min(choices,key=lambda C:(C.bit_count(),C))
def profile(vs,edges):
    es=tuple(sorted(edges));tau=cover(es).bit_count();out=[]
    for k in range(3):
        for F in combinations(vs,k):
            A=mask(F);B=[j for j,e in enumerate(edges) if e&A];C=A|cover(tuple(e for e in es if not e&A));remaining=tuple(e for e in es if not e&A);remaining_tau=cover(remaining).bit_count();loss=len(B)+remaining_tau-tau
            e=C.bit_count()-tau;assert e==len(F)-len(B)+loss>=0
            out.append(dict(forced=F,hit_edges=B,extra=e,matching_loss=loss,correction=len(F)-len(B),cover=[v for v in vs if C>>v&1]))
    return tau,out
def emit():
    src=[json.loads(s) for s in (ROOT/SOURCE).read_bytes().splitlines()];cs=[r for r in src if r['kind']=='component'];prior=[json.loads(s) for s in (ROOT/PRIOR).read_bytes().splitlines()];old=[r for r in prior if r['kind']=='component'];hist=Counter();degreehist=Counter();total=recovered=incorrect=0
    say(kind='setup',components=679,source=SOURCE,finite_forcing='all actual-vertex subsets of size0,1,2 including isolates',controls='all labelled linear 3-uniform point-degree<=2 hypergraphs on0..6 vertices;all forced subsets of size<=2')
    for c,p in zip(cs,old,strict=True):
        assert c['id']==p['id'] and c['vertices']==p['vertices'] and c['edges']==p['edges'];tau,rows=profile(c['vertices'],[mask(e) for e in c['edges']]);assert tau==c['tau'];lookup={tuple(r['forced']):r for r in rows};degree=Counter(v for e in c['edges'] for v in e)
        for r in p['profiles']:
            if len(r['representatives'])<=2:assert lookup[tuple(r['representatives'])]['extra']==r['extra'];recovered+=1
        for r in rows:
            hist[len(r['forced']),r['extra'],r['correction']]+=1;degreehist[str(tuple(sorted(degree[v] for v in r['forced'])))]+=1;incorrect+=r['extra']!=r['matching_loss'];total+=1
        say(kind='component',id=c['id'],vertices=c['vertices'],edges=c['edges'],tau=tau,profiles=rows)
    control_graphs=control_sets=0;ch=Counter()
    for n in range(7):
        triples=list(combinations(range(n),3))
        for m in range(2*n//3+1):
            for es in combinations(triples,m):
                deg=Counter(v for e in es for v in e)
                if max(deg.values(),default=0)>2 or any(len(set(e)&set(f))>1 for e,f in combinations(es,2)):continue
                tau,rows=profile(list(range(n)),list(map(mask,es)));control_graphs+=1;control_sets+=len(rows);ch[n,m]+=1
                say(kind='small_control',n=n,edges=es,tau=tau,profiles=rows)
    # Constraint control only: these are residual OR-demands,not a full source/arithmetic host.
    vs=list(range(6));edges=[(0,1,2),(3,4,5)];groups=[(0,3),(0,4),(1,3),(1,4)];base=cover(tuple(sorted(map(mask,edges)))).bit_count();group_rows=[]
    for bits in range(16):
        active=[g for j,g in enumerate(groups) if bits>>j&1];C=cover(tuple(sorted(map(mask,edges+active))));e=C.bit_count()-base;assert e==int(bits==15);group_rows.append(dict(bits=bits,extra=e,cover=[v for v in vs if C>>v&1]))
    union=sorted(set(v for g in groups for v in g));A=mask(union);forced=A|cover(tuple(e for e in map(mask,edges) if not e&A));assert forced.bit_count()-base==2
    say(kind='grouped_or_control',vertices=vs,edges=edges,groups=groups,tau=base,profiles=group_rows,force_union=union,force_union_extra=2,scope='auxiliary residual hitting-constraint control;no arithmetic/prescribed/full-source host or ledger inherited')
    assert len(cs)==679 and total==29136
    say(kind='summary',components=679,source_forced_subsets=total,recovered_private_entries=recovered,uncorrected_matching_loss_mismatches=incorrect,source_histogram={str(k):v for k,v in hist.items()},forced_degree_histogram=dict(degreehist),small_control_hypergraphs=control_graphs,small_control_forced_subsets=control_sets,control_by_n_m={str(k):v for k,v in ch.items()},grouped_four_demands_extra=1,forcing_group_union_extra=2,scope='general arbitrary-point forced-cover identity and finite complete singleton/pair audit;grouped constraints use separate optimization;no global recovery/density')
if __name__=='__main__':runpy.run_path(str(ROOT/'scripts/rs0003_arbitrary_forcing_io.py'))['run'](SELF,emit,{},'certificates')
