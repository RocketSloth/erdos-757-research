"""Independent whole-cover prefix cubes and subset-DP order certification."""
from pathlib import Path
import json,sys,math
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rs0003_prefix_orders_io import run
R=Path(__file__).resolve().parents[1]
def emit(x):print(json.dumps(x,sort_keys=True,separators=(',',':')))
def main():
    inp=json.loads((R/'audits/phase28-rs0003-neutral-paths/next-prefix-order-inputs.json').read_bytes());source=[json.loads(s) for s in (R/'audits/phase28-rs0003-paid-support/certificates.jsonl').read_bytes().splitlines()];submitted=[json.loads(s) for s in (R/'audits/phase28-rs0003-prefix-orders/certificates.jsonl').read_bytes().splitlines()]
    states=edges=orders=prefixes=validm=validt=invalid=lostpairs=0;outcomes=[];dp_states=0
    for index,target in enumerate(inp['targets']):
        tid=target['tid'];B=14 if tid==14 else 391;m=next(x for x in source if x.get('kind')=='model' and x['tid']==tid);C=sorted([x for x in source if x.get('kind')=='component_profiles' and x['tid']==tid],key=lambda c:c['index'])
        A=[a for i,a in enumerate(m['T']) if B&(1<<i)];demands=[dict(center=a['center'],pair_index=i,pair=z['pair']) for a in m['attachment_maps'] if a['center'] in A for i,z in enumerate(a['incident'])]
        ps=[sum(1<<v for v in d['pair']) for d in demands];E=[set(e) for e in m['residual_edges']]+[set(z['pair'])|{a['center']} for a in m['attachment_maps'] for z in a['incident']]
        p0=target['source_choices'];pt=target['target_choices'];changed=[j for j,(a,b) in enumerate(zip(p0,pt)) if a!=b];r=len(changed)
        row=next(x for x in submitted if x.get('kind')=='target_cube' and x['target_number']==index);assert row['tid']==tid and row['seed']==target['seed'] and row['target_index']==target['target_index'] and row['changed_components']==changed==target['changed_components']
        assert row['named']==A and row['demands']==demands and row['source_identities']==target['source_identities']
        masks=[[sum(1<<v for v in p['cover']) for p in c['profiles']] for c in C]
        def evaluate(mask):
            choices=list(p0)
            for i,j in enumerate(changed):
                if mask&(1<<i):choices[j]=pt[j]
            union=0;counts=[0]*len(ps);cost=0
            for j,p in enumerate(choices):
                union|=masks[j][p];cost+=C[j]['profiles'][p]['cost']
                for d,pair in enumerate(ps):counts[d]+=bool(masks[j][p]&pair)
            chosen=[t for a,t in enumerate(A) if all(union&ps[3*a+i] for i in range(3))]
            D=[v for v in range(union.bit_length()) if union&(1<<v)];H=set(D)|(set(m['T'])-set(chosen));score=len(chosen)-cost
            assert all(H&e for e in E) and all(set(D)&set(e) for e in m['residual_edges'])
            assert len(D)==m['baseline']+cost and len(H)==m['baseline']+len(m['T'])-score
            return dict(mask=mask,choices=choices,pair_counts=counts,cost=cost,selected=sorted(chosen),score=score,residual_cover=D,full_cover=sorted(H))
        table=[evaluate(mask) for mask in range(1<<r)];assert row['states']==table and table[0]['score']==target['source_score'] and table[-1]['score']==target['target_score']
        assert all(s['score']<=target['source_score'] for s in table[:-1]);states+=len(table);assert states<=10000
        assert row['base_pair_counts']==table[0]['pair_counts'] and row['base_cost']==table[0]['cost']
        physical=[]
        for j in changed:
            old=C[j]['profiles'][p0[j]];new=C[j]['profiles'][pt[j]];oc=[bool(masks[j][p0[j]]&p) for p in ps];nc=[bool(masks[j][pt[j]]&p) for p in ps]
            physical.append(dict(component=j,vertices=C[j]['vertices'],edges=C[j]['edges'],boundary=C[j]['boundary'],old_profile=p0[j],new_profile=pt[j],old_cover=old['cover'],new_cover=new['cover'],old_cost=old['cost'],new_cost=new['cost'],cost_delta=new['cost']-old['cost'],pair_delta=[int(b)-int(a) for a,b in zip(oc,nc)],lost_component_pairs=[i for i,(a,b) in enumerate(zip(oc,nc)) if a and not b],gained_component_pairs=[i for i,(a,b) in enumerate(zip(oc,nc)) if b and not a]))
        assert row['physical_moves']==physical
        expected_edges=[]
        for mask in range(1<<r):
            for i,j in enumerate(changed):
                if mask&(1<<i):continue
                a=table[mask];b=table[mask|(1<<i)];gone=sorted(set(a['selected'])-set(b['selected']));new=sorted(set(b['selected'])-set(a['selected']))
                lp=[i for i,(x,y) in enumerate(zip(a['pair_counts'],b['pair_counts'])) if x and not y];gp=[i for i,(x,y) in enumerate(zip(a['pair_counts'],b['pair_counts'])) if y and not x];dcost=b['cost']-a['cost'];delta=b['score']-a['score']
                assert delta==len(new)-len(gone)-dcost and dcost==physical[i]['cost_delta']
                expected_edges.append(dict(before_mask=mask,after_mask=mask|(1<<i),component=j,cost_delta=dcost,lost_centers=gone,gained_centers=new,lost_global_pairs=lp,gained_global_pairs=gp,score_delta=delta));edges+=1;lostpairs+=bool(lp)
        assert row['cube_edges']==expected_edges
        counts_m=[0]*(1<<r);counts_t=[0]*(1<<r);paths_m=[[] for _ in range(1<<r)];paths_t=[[] for _ in range(1<<r)]
        counts_m[0]=counts_t[0]=1;paths_m[0]=[[]];paths_t[0]=[[]]
        for X in range(1,1<<r):
            for i,j in enumerate(changed):
                if not X&(1<<i):continue
                Y=X&~(1<<i)
                if table[X]['score']>=table[Y]['score']:
                    counts_m[X]+=counts_m[Y];paths_m[X].extend(p+[j] for p in paths_m[Y])
                if table[X]['score']>=target['source_score']:
                    counts_t[X]+=counts_t[Y];paths_t[X].extend(p+[j] for p in paths_t[Y])
            dp_states+=1
        goodm=sorted(paths_m[-1]);goodt=sorted(paths_t[-1]);assert len(goodm)==counts_m[-1] and len(goodt)==counts_t[-1]
        assert row['valid_monotone_orders']==goodm and row['valid_above_source_orders']==goodt and goodm==goodt
        assert row['representative_order']==(goodm[0] if goodm else None)
        census=row['orders'];assert len(census)==math.factorial(r) and len({tuple(x['order']) for x in census})==math.factorial(r)
        foundm=[];foundt=[]
        for x in census:
            order=x['order'];assert len(order)==r and set(order)==set(changed)
            path=[0];mask=0
            for j in order:mask|=1<<changed.index(j);path.append(mask);prefixes+=1;assert prefixes<=100000
            values=[table[k]['score'] for k in path];down=next((i for i in range(1,len(path)) if values[i]<values[i-1]),None);low=next((i for i in range(1,len(path)) if values[i]<target['source_score']),None)
            assert x==dict(order=order,prefix_masks=path,scores=values,score_deltas=[b-a for a,b in zip(values,values[1:])],monotone=down is None,above_source=low is None,first_decline_step=down,first_below_source_step=low)
            if down is None:foundm.append(order)
            else:invalid+=1
            if low is None:foundt.append(order)
            orders+=1;assert orders<=10000
        assert sorted(foundm)==goodm and sorted(foundt)==goodt;validm+=len(goodm);validt+=len(goodt)
        outcomes.append(dict(target_number=index,tid=tid,seed=target['seed'],target_index=target['target_index'],support=r,cube_states=1<<r,orders=len(census),valid_monotone=len(goodm),valid_above_source=len(goodt),invalid_monotone=len(census)-len(goodm),has_neutral_order=bool(goodm)))
        emit(dict(kind='checked_target',**outcomes[-1],dp_monotone=counts_m[-1],dp_above_source=counts_t[-1]))
    summary=next(x for x in submitted if x.get('kind')=='summary')
    assert states==summary['cube_states']==176 and edges==summary['cube_edges']==384 and orders==summary['orders']==408 and prefixes==summary['prefix_checks']==1872 and validm==summary['valid_monotone_orders'] and validt==summary['valid_above_source_orders'] and invalid==summary['invalid_monotone_orders'] and lostpairs==summary['edges_losing_global_pair_hits'] and outcomes==summary['outcomes']
    emit(dict(kind='summary',targets=9,cube_states=states,cube_edges=edges,orders=orders,prefix_checks=prefixes,dp_nonempty_subset_states=dp_states,valid_monotone_orders=validm,valid_above_source_orders=validt,invalid_monotone_orders=invalid,edges_losing_global_pair_hits=lostpairs,outcomes=outcomes,method='Independent whole-cover state/edge checks and exact subset-DP chain enumeration',geometry='Inherited;not rerun',fresh_full_host_minima=False,universal_order_existence=False,assignments_complete=False))
if __name__=='__main__':run('scripts/verify_rs0003_prefix_orders.py',main,{'scripts/construct_rs0003_prefix_orders.py':'a78f28010628aa8cc5b8de156b03f602ba03cf909afc989dfbeeb9161d712900','audits/phase28-rs0003-prefix-orders/certificates.jsonl':'097573a266bae4f121452f8c568474669d72e9fd284b96ded4607a9cafa17053'},'independent')
