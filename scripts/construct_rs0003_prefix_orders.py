"""Signed actual-pair prefix cubes and complete component-permutation census."""
from pathlib import Path
from itertools import permutations
import json,sys,math
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_prefix_orders_io import run
R=Path(__file__).resolve().parents[1]
def emit(x):print(json.dumps(x,sort_keys=True,separators=(',',':')))
def main():
    inp=json.loads((R/'audits/phase28-rs0003-neutral-paths/next-prefix-order-inputs.json').read_bytes())
    ps=[json.loads(s) for s in (R/'audits/phase28-rs0003-paid-support/certificates.jsonl').read_bytes().splitlines()]
    nl=[json.loads(s) for s in (R/'audits/phase28-rs0003-neutral-paths/certificates.jsonl').read_bytes().splitlines() if s.startswith(b'{')]
    states=edges=orders=prefixes=monotone=threshold=bad=lost_pair_edges=0;outcomes=[]
    for index,t in enumerate(inp['targets']):
        tid=t['tid'];B=14 if tid==14 else 391
        m=next(x for x in ps if x.get('kind')=='model' and x['tid']==tid);C=[x for x in ps if x.get('kind')=='component_profiles' and x['tid']==tid];A=[a['center'] for i,a in enumerate(m['attachment_maps']) if B>>i&1];P={a['center']:[z['pair'] for z in a['incident']] for a in m['attachment_maps'] if a['center'] in A}
        E=m['residual_edges']+[z['pair']+[a['center']] for a in m['attachment_maps'] for z in a['incident']]
        source=t['source_choices'];target=t['target_choices'];changed=t['changed_components'];r=len(changed);assert changed==[j for j in range(len(C)) if source[j]!=target[j]]
        radius=next(x for x in nl if x.get('kind')=='radius' and x['tid']==tid and x['seed']==t['seed']);assert r==radius['minimum_improving_radius'] and t['target_index'] in radius['nearest_improving_indices']
        demands=[dict(center=a,pair_index=i,pair=q) for a in A for i,q in enumerate(P[a])]
        def contribution(j,p):D=set(C[j]['profiles'][p]['cover']);return [int(bool(D&set(d['pair']))) for d in demands]
        base=[sum(contribution(j,source[j])[i] for j in range(len(C))) for i in range(len(demands))]
        basecost=sum(c['profiles'][source[j]]['cost'] for j,c in enumerate(C));moves=[]
        for j in changed:
            old=C[j]['profiles'][source[j]];new=C[j]['profiles'][target[j]];oc=contribution(j,source[j]);nc=contribution(j,target[j])
            moves.append(dict(component=j,vertices=C[j]['vertices'],edges=C[j]['edges'],boundary=C[j]['boundary'],old_profile=source[j],new_profile=target[j],old_cover=old['cover'],new_cover=new['cover'],old_cost=old['cost'],new_cost=new['cost'],cost_delta=new['cost']-old['cost'],pair_delta=[b-a for a,b in zip(oc,nc)],lost_component_pairs=[i for i,(a,b) in enumerate(zip(oc,nc)) if a>b],gained_component_pairs=[i for i,(a,b) in enumerate(zip(oc,nc)) if b>a]))
        table=[]
        for mask in range(1<<r):
            choices=[target[j] if j in {changed[i] for i in range(r) if mask>>i&1} else source[j] for j in range(len(C))]
            counts=[base[d]+sum(moves[i]['pair_delta'][d] for i in range(r) if mask>>i&1) for d in range(len(demands))];assert min(counts,default=0)>=0
            paid=basecost+sum(moves[i]['cost_delta'] for i in range(r) if mask>>i&1);selected=[a for k,a in enumerate(A) if all(counts[3*k+i]>0 for i in range(3))];score=len(selected)-paid
            D=set().union(*(set(c['profiles'][choices[j]]['cover']) for j,c in enumerate(C)));H=D|(set(m['T'])-set(selected))
            assert all(D&set(e) for e in m['residual_edges']) and all(H&set(e) for e in E) and len(D)==m['baseline']+paid and len(H)==m['baseline']+len(m['T'])-score
            table.append(dict(mask=mask,choices=choices,pair_counts=counts,cost=paid,selected=sorted(selected),score=score,residual_cover=sorted(D),full_cover=sorted(H)))
            states+=1;assert states<=10000
        assert table[0]['score']==t['source_score'] and table[-1]['score']==t['target_score']
        assert all(s['score']<=t['source_score'] for s in table[:-1])
        cube_edges=[]
        for mask in range(1<<r):
            for i,j in enumerate(changed):
                if mask>>i&1:continue
                before=table[mask];after=table[mask|1<<i];lost=sorted(set(before['selected'])-set(after['selected']));gained=sorted(set(after['selected'])-set(before['selected']))
                lp=[d for d,(a,b) in enumerate(zip(before['pair_counts'],after['pair_counts'])) if a>0 and b==0];gp=[d for d,(a,b) in enumerate(zip(before['pair_counts'],after['pair_counts'])) if a==0 and b>0]
                delta=after['score']-before['score'];assert delta==len(gained)-len(lost)-moves[i]['cost_delta']
                cube_edges.append(dict(before_mask=mask,after_mask=mask|1<<i,component=j,cost_delta=moves[i]['cost_delta'],lost_centers=lost,gained_centers=gained,lost_global_pairs=lp,gained_global_pairs=gp,score_delta=delta));edges+=1;lost_pair_edges+=bool(lp)
        census=[];goodm=[];goodt=[]
        for perm in permutations(range(r)):
            mask=0;path=[0]
            for i in perm:mask|=1<<i;path.append(mask);prefixes+=1;assert prefixes<=100000
            values=[table[x]['score'] for x in path];first_down=next((i for i in range(1,len(path)) if values[i]<values[i-1]),None);first_low=next((i for i in range(1,len(path)) if values[i]<t['source_score']),None)
            order=[changed[i] for i in perm];okm=first_down is None;okt=first_low is None
            row=dict(order=order,prefix_masks=path,scores=values,score_deltas=[b-a for a,b in zip(values,values[1:])],monotone=okm,above_source=okt,first_decline_step=first_down,first_below_source_step=first_low)
            census.append(row);orders+=1;assert orders<=10000
            if okm:goodm.append(order)
            if okt:goodt.append(order)
            bad+=not okm
        assert goodm==goodt;monotone+=len(goodm);threshold+=len(goodt)
        emit(dict(kind='target_cube',target_number=index,tid=tid,seed=t['seed'],target_index=t['target_index'],changed_components=changed,source_identities=t['source_identities'],named=A,demands=demands,base_pair_counts=base,base_cost=basecost,physical_moves=moves,states=table,cube_edges=cube_edges,orders=census,valid_monotone_orders=goodm,valid_above_source_orders=goodt,representative_order=goodm[0] if goodm else None))
        outcomes.append(dict(target_number=index,tid=tid,seed=t['seed'],target_index=t['target_index'],support=r,cube_states=len(table),orders=len(census),valid_monotone=len(goodm),valid_above_source=len(goodt),invalid_monotone=len(census)-len(goodm),has_neutral_order=bool(goodm)))
    assert states==inp['expected_cube_states']==176 and orders==inp['expected_permutations']==408 and edges==384 and prefixes==1872
    emit(dict(kind='summary',targets=len(outcomes),cube_states=states,cube_edges=edges,orders=orders,prefix_checks=prefixes,valid_monotone_orders=monotone,valid_above_source_orders=threshold,invalid_monotone_orders=bad,edges_losing_global_pair_hits=lost_pair_edges,outcomes=outcomes,geometry='Inherited;not rerun',fresh_full_host_minima=False,universal_order_existence=False,assignments_complete=False))
if __name__=='__main__':run('scripts/construct_rs0003_prefix_orders.py',main,{},'certificates')
