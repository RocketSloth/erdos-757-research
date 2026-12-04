"""Independent forced-cost, Hall-state, geometry and retention checks; no source imports."""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
import hashlib
import json
from pathlib import Path

CORE=((0,1,2),(2,3,4),(1,4,5),(3,5,6),(0,6,7))
EXT=CORE+((7,8,9),(8,10,11),(9,12,13))
TREES=((),((0,1,2),),((0,1,2),(0,3,4)),
       ((0,1,2),(0,3,4),(0,5,6)),((0,1,2),(0,3,4),(1,5,6)),
       ((0,1,2),(0,3,4),(0,5,6),(1,7,8)),
       ((0,1,2),(0,3,4),(1,5,6),(3,7,8)),
       ((0,1,2),(0,3,4),(1,5,6),(2,7,8)))
ROWS=((0,1,8),(2,3,4))
SPOKES=((2,5,9),(0,3,6),(1,4,7))
SEED=(-193,-629,-711,-83,-1339,9,27,81,243,729)
PINS={'forced_cover.stdout.txt':'e0c55c8e5630366ecb8c27d8adf0481e320a3641a3200f6ecd6d3972dcace5ea',
      'spoke_forcing.stdout.txt':'de4259384791d50769b32ab813dc0d18f963caa85d9cab16d208df5087be11c7',
      'short_loss.stdout.txt':'6e22e1e10698af504a63929214d9354012532558dd3491865739ff71f0fe527f'}

def bm(vs): return sum(1<<v for v in set(vs))
def show(**kw): print(json.dumps(kw,sort_keys=True),flush=True)

def expand(con):
    blocks=tuple(tuple(range(3*i,3*i+3)) for i in range(2*len(con)+1))
    used=Counter()
    edges=[]
    for q in con:
        edges.append(tuple(blocks[b][used[b]] for b in q))
        used.update(q)
    return blocks,tuple(edges)

def cover_table(n,edges):
    """Enumerate covers, then all their submasks: directly minimize forced supersets."""
    best=[n+1]*(1<<n)
    em=list(map(bm,edges))
    for c in range(1<<n):
        if all(c&e for e in em):
            size=c.bit_count()
            sub=c
            while True:
                if size<best[sub]: best[sub]=size
                if not sub: break
                sub=(sub-1)&c
    return best

def matching_table(edges):
    """Enumerate edge-dual matchings as edge subsets, without recursive matching."""
    pairs=[(i,j) for i,j in combinations(range(len(edges)),2) if set(edges[i])&set(edges[j])]
    possibilities={0:0}
    for subset in range(1<<len(pairs)):
        used=0
        for k,(i,j) in enumerate(pairs):
            if subset&(1<<k):
                v=(1<<i)|(1<<j)
                if used&v: break
                used|=v
        else: possibilities[used]=used.bit_count()//2
    return [max(size for used,size in possibilities.items() if used&nodes==used)
            for nodes in range(1<<len(edges))]

def components_audit(records):
    for name,n,es in (('CORE8',8,CORE),('EXT14',14,EXT),('singleton-edge',3,((0,1,2),)),
                      ('two-intersecting-edges',5,((0,1,2),(0,3,4))),('isolated-point',1,())):
        best=cover_table(n,es)
        nu=matching_table(es)
        all_edges=(1<<len(es))-1
        tau=best[0]
        costs=[v-tau for v in best]
        cuts=Counter()
        for a,cost in enumerate(costs):
            unhit=bm(i for i,e in enumerate(es) if not a&bm(e))
            assert cost==a.bit_count()-(len(es)-unhit.bit_count())+nu[all_edges]-nu[unhit]
            if cost and all(costs[a^(1<<v)]==cost-1 for v in range(n) if a&(1<<v)):
                cuts[cost,a.bit_count()]+=1
        want=next(r for r in records if r['case']==name)
        assert want['tau']==tau and want['loads']==1<<n
        assert want['costs']==[list(v) for v in sorted(Counter(costs).items())]
        assert want['blockers']==[list((*key,value)) for key,value in sorted(cuts.items())]
        if name=='two-intersecting-edges': assert costs[2]==costs[8]==costs[10]==1
        show(component=name,forced_subsets=1<<n,tau=tau,all_costs_and_layers_agree=True)

def deficiency(con,hb,hq):
    assignment={}
    def augment(q,seen):
        for b in con[q]:
            if hb&(1<<b) or b in seen: continue
            seen.add(b)
            if b not in assignment or augment(assignment[b],seen):
                assignment[b]=q
                return True
        return False
    unmatched=0
    for q in range(len(con)):
        if not hq&(1<<q): unmatched+=not augment(q,set())
    return unmatched

def tree_states(sf,sl):
    total=marginals=0
    for index,con in enumerate(TREES):
        blocks,connectors=expand(con)
        bmask,qmask=list(map(bm,blocks)),list(map(bm,connectors))
        n=3*len(blocks)
        block_points=[bm(v for i,b in enumerate(blocks) if h&(1<<i) for v in b)
                      for h in range(1<<len(blocks))]
        private=bm(range(n))&~bm(v for e in connectors for v in e)
        allowed=[private|bm(v for i,e in enumerate(connectors) if h&(1<<i) for v in e)
                 for h in range(1<<len(con))]
        def realizable(hb,hq,ban=None):
            available=block_points[hb]&allowed[hq]
            if ban is not None: available&=~(1<<ban)
            return (all(available&m for i,m in enumerate(bmask) if hb&(1<<i))
                    and all(available&m for i,m in enumerate(qmask) if hq&(1<<i)))
        eligible=[]
        for s in range(1<<len(con)):
            selected=[i for i in range(len(con)) if s&(1<<i)]
            nb=bm(b for i in selected for b in con[i])
            short=all(sum(bool(set(con[i])&set(con[j])) for j in selected if i!=j)<=1 for i in selected)
            eligible.append((s,nb,short))
        states={}
        for hb in range(1<<len(blocks)):
            for hq in range(1<<len(con)):
                if not realizable(hb,hq): continue
                full=deficiency(con,hb,hq)
                options=[(s.bit_count()-(nb&~hb).bit_count(),short)
                         for s,nb,short in eligible if not s&hq]
                assert full==max(d for d,_ in options)
                short=max(d for d,ok in options if ok)
                assert 0<=full-short<=(len(con)>=3)
                states[hb,hq]=(full,short)
        gap=Counter(full-short for full,short in states.values())
        wanted=next(r for r in sf if r['case']=='Hall-states' and r['tree']==index)
        assert wanted['states']==len(states) and wanted['full_minus_short']==[list(v) for v in sorted(gap.items())]
        assert wanted['strict_from_zero']==sum(full==1 and short==0 for full,short in states.values())
        marginal=Counter()
        for v in range(n):
            b=v//3
            q=next((i for i,e in enumerate(connectors) if v in e),None)
            for hb,hq in states:
                if not realizable(hb,hq,v): continue
                after=states[hb|(1<<b),hq|(0 if q is None else 1<<q)][1]
                value=int(bool(hb&(1<<b)))+after-states[hb,hq][1]
                assert value in (0,1)
                marginal[value]+=1
        want=next(r for r in sl if r['case']=='short-marginals' and r['tree']==index)
        assert want['marginal_counts']==[list(v) for v in sorted(marginal.items())]
        if len(con)==3:
            leaves=bm(b for b in range(len(blocks)) if sum(b in e for e in con)==1)
            assert all(hq==0 and hb&leaves==leaves for (hb,hq),(full,short) in states.items() if full>short)
        total+=len(states)
        marginals+=sum(marginal.values())
        show(tree=index,rank=len(con),reachable_states=len(states),gaps=sorted(gap.items()),marginals=sorted(marginal.items()))
    return total,marginals

def leaf(x,es,v):
    u=10*(max(map(abs,x))+1)
    i=len(x)
    x.extend((u,2*u-x[v]))
    es.append((v,i,i+1))
    return i,i+1

def fixture_geometry(rank):
    con=tuple((2*i,2*i+1,2*i+2) for i in range(rank))
    blocks,connectors=expand(con)
    chain=blocks+connectors
    coords={0:0,1:1,2:2}
    todo=list(blocks[1:]+connectors)
    while todo:
        edge=next(e for e in todo if len(set(e)&coords.keys())==1)
        todo.remove(edge)
        v=next(v for v in edge if v in coords)
        a,b=sorted(set(edge)-coords.keys())
        u=10*(max(coords.values())+1)
        coords[a],coords[b]=u,2*u-coords[v]
    x=[coords[v] for v in range(len(coords))]
    roots=tuple(blocks[b][2] for b in range(len(blocks)) if sum(b in q for q in con)==1)
    gx,ge=list(SEED),list(ROWS+SPOKES)
    for c in (5,6,7):
        for _ in range(2):
            a,b=leaf(gx,ge,c)
            leaf(gx,ge,a)
            leaf(gx,ge,b)
    es=list(chain)
    centers=set()
    label_maps=[]
    for root in roots:
        scale=8*max(abs(v-x[root]) for v in x)+1
        labels={9:root}
        for v in range(len(gx)):
            if v!=9:
                labels[v]=len(x)
                x.append(x[root]+scale*(gx[v]-gx[9]))
        es.extend(tuple(labels[v] for v in e) for e in ge)
        centers.update(labels[c] for c in (5,6,7))
        label_maps.append(labels)
    assert len(set(x))==len(x) and len({a+b for a,b in combinations(x,2)})==len(x)*(len(x)-1)//2
    actual={}
    for i,j,k in combinations(range(len(x)),3):
        a,b,c=x[i],x[j],x[k]
        middle=k if a+b==2*c else j if a+c==2*b else i if b+c==2*a else None
        if middle is not None:
            assert middle not in actual
            actual[middle]=(i,j,k)
    edge_set={tuple(sorted(e)) for e in es}
    assert set(actual.values())==edge_set and len(es)==len(edge_set)
    assert all(len(set(e)&set(f))<=1 for e,f in combinations(es,2))
    degrees=Counter(v for e in es for v in e)
    assert set(degrees)==set(range(len(x))) and max(degrees.values())==3
    assert {v for v,d in degrees.items() if d==3}==centers
    assert all(len(set(e)&centers)<=1 for e in es)
    reached={0}
    while True:
        joined=reached|set(v for e in es if reached&set(e) for v in e)
        if joined==reached: break
        reached=joined
    assert len(reached)==len(x)
    for c in centers:
        pairs=[tuple(v for v in e if v!=c) for e in es if c in e]
        support=set(sum(pairs,()))
        assert len(pairs)==3 and len(support)==6
        for transverse in product(*pairs):
            assert not (tuple(sorted(transverse)) in edge_set and tuple(sorted(support-set(transverse))) in edge_set)
    # Exact root patterns at minimum chain cost, then a cost-one full-root witness.
    minimum=[choice for choice in product(*blocks) if all(set(choice)&set(e) for e in connectors)]
    root_patterns={bm(i for i,v in enumerate(roots) if v in c) for c in minimum}
    q=len(roots)
    assert root_patterns==set(range((1<<q)-1))
    choices=[(next(v for v in roots if v in b),) if set(b)&set(roots) else b for b in blocks]
    assert any(all(set(c+(extra,))&set(e) for e in chain)
               for c in product(*choices) for extra in range(len(coords)) if extra not in c)
    profiles={}
    for omitted in (None,*range(8)):
        required=ROWS+tuple(e for i,e in enumerate(SPOKES) if omitted is None or omitted&(1<<i))
        for root_in in (0,1):
            possible=[]
            for cover in range(1<<10):
                if bool(cover&(1<<9))!=bool(root_in): continue
                if omitted is not None and cover&bm((5,6,7)): continue
                if all(cover&bm(e) for e in required): possible.append(cover.bit_count()-root_in+12)
            profiles[omitted,root_in]=min(possible)
    assert (profiles[None,0],profiles[None,1])==(15,14)
    assert (profiles[7,0],profiles[7,1])==(15,14)
    assert all(profiles[u,z]==14 for u in range(7) for z in (0,1))
    baseline=len(blocks)+14*q
    direct=min(len(blocks)+(s==(1<<q)-1)+sum(profiles[None,int(bool(s&(1<<i)))] for i in range(q))
               for s in range(1<<q))
    assert direct==baseline+1
    result={'rank':rank,'n':len(x),'m':len(es),'t':len(centers),'tau_R':baseline,'tau_H':direct,
            'k':len(centers)-1,'W':88*len(x)+53*len(es)-300*direct,'coordinate_triples':len(x)*(len(x)-1)*(len(x)-2)//6,
            'root_patterns':1<<q,'maximal_proper_omission_excess':0,'full_omission_excess':1}
    show(fixture=result)
    return result,(es,centers,chain,roots,label_maps,ge,len(x))

def retention(sl,contexts):
    bound=max(max(1-F(1,2)**s for s in range(4)),
              max(1-2*F(1,2)**4+F(1,2)**(8-i) for i in range(3)))
    assert bound==F(57,64) and 556-600*bound==F(173,8)
    for rank,collide in ((1,False),(3,False),(3,True),(4,True)):
        es,centers,chain,roots,label_maps,ge,n=contexts[rank]
        residual=[e for e in es if not set(e)&centers]
        parent=list(range(n))
        def find(v):
            while parent[v]!=v:
                parent[v]=parent[parent[v]]
                v=parent[v]
            return v
        for e in residual:
            for v in e[1:]: parent[find(v)]=find(e[0])
        ports={}
        choices={5:9,6:0,7:1 if collide else 4}
        for labels in label_maps:
            for c in (5,6,7):
                picks=[choices[c] if e in SPOKES else min(set(e)-{c}) for e in ge if c in e]
                assert len(picks)==len(set(picks))==3
                ports[labels[c]]=set(labels[v] for v in picks)
        assert set(ports)==centers
        component_groups={}
        for c,vs in ports.items():
            for v in vs: component_groups.setdefault(find(v),{}).setdefault(c,set()).add(v)
        con=tuple((2*i,2*i+1,2*i+2) for i in range(rank))
        blocks,connecting=expand(con)
        short_rows=[]
        for bits in range(1<<rank):
            selected=[i for i in range(rank) if bits&(1<<i)]
            if all(sum(bool(set(con[i])&set(con[j])) for j in selected if j!=i)<=1 for i in selected):
                short_rows.append((len(selected),set(b for i in selected for b in con[i])))
        def costs(cid,a):
            if cid!=find(0):
                value=max(0,len(a)-1)
                return value,value
            assert a<=set(roots)
            hb={v//3 for v in a}
            short=max(s-len(nb-hb) for s,nb in short_rows)
            return short,int(a==set(roots))
        local=[]
        for cid,groups in component_groups.items():
            gs=tuple(groups.values())
            values=[costs(cid,g)[0] for g in gs]
            ds=[len(g)-v for g,v in zip(gs,values)]
            ii=sum(values)
            jj=sum(max(0,min(ds[i],ds[j])-len(gs[i]&gs[j])) for i,j in combinations(range(len(gs)),2))
            local.append((cid,gs,ii,jj))
        q=rank+2
        want=next(r for r in sl if r['case']=='fixed-route-host' and r['rank']==rank and r['collide']==collide)
        j=q*(q-1)//2+int(collide)*q
        assert sum(v[2] for v in local)==want['I']==0 and sum(v[3] for v in local)==want['J']==j
        assert want['n']==n and want['t']==len(centers)
        for p in (F(0),F(1,8),F(1,3),F(1,2),F(1)):
            short=(p**q if rank==1 else 0)+int(collide)*q*p*p
            gap=p**q if rank>=3 else F(0)
            literal_short=literal_gap=F(0)
            for cid,groups,_,_ in local:
                for selected in range(1<<len(groups)):
                    a=set().union(*(groups[i] for i in range(len(groups)) if selected&(1<<i)))
                    weight=p**selected.bit_count()*(1-p)**(len(groups)-selected.bit_count())
                    c,e=costs(cid,a)
                    literal_short+=weight*c
                    literal_gap+=weight*(e-c)
            assert (literal_short,literal_gap)==(short,gap)
            assert want['expected_short_gap_envelope'][str(p)]==list(map(str,(short,gap,p*p*j)))
            assert short<=p*p*j
    assert 2*F(1,2)-F(1,2)**2==F(3,4)
    want=next(r for r in sl if r['case']=='nonpositive-exact-control')
    assert want['expected']=='3/4' and want['coarse_bound']=='1'
    show(retention_cap=str(bound),rank_three_reserve=str(556-600*bound),rank_four_reserve=130,
         routed_cases=4,probabilities_per_case=5,nonpositive_control='3/4')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('evidence',type=Path)
    a=p.parse_args().evidence
    records={}
    for name,want in PINS.items():
        data=(a/name).read_bytes().replace(b'\r\n',b'\n')
        assert hashlib.sha256(data).hexdigest()==want,name
        records[name]=[json.loads(line) for line in data.splitlines() if line.startswith(b'{')]
    components_audit(records['forced_cover.stdout.txt'])
    states,marginals=tree_states(records['spoke_forcing.stdout.txt'],records['short_loss.stdout.txt'])
    contexts={}
    for rank in (1,3,4):
        result,contexts[rank]=fixture_geometry(rank)
        if rank>=3:
            want=next(r for r in records['spoke_forcing.stdout.txt'] if r['case']=='spoke-host' and r['rank']==rank)
            assert all(result[k]==want[k] for k in ('n','m','t','tau_R','tau_H','k','W'))
    retention(records['short_loss.stdout.txt'],contexts)
    show(total_reachable_tree_states=states,total_marginal_transitions=marginals,geometry_hosts=3)
    print('INDEPENDENT RS0003 PROOF CHECKS PASS')

if __name__=='__main__':
    if not __debug__: raise SystemExit('Assertions required')
    main()
