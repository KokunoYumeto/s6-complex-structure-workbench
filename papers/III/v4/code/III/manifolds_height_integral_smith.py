"""Smith presentations for the height-integral pairs in Theorem 21.4.

The two choices of additive fillings can coincide when every additive
site already requires an original cap. Count the resulting multiset and
also the distinct marked inputs.
"""
from pathlib import Path
import json
import sympy as S
import manifolds_height_integral as C
import manifolds_general_initial as G
ROOT=Path(__file__).resolve().parent

def packed(result):
    return {k:result[k] for k in ['entry','profile','P','Q','weights','e','original_sites',
             'vertical_corrections','euler','relative_free_rank','homology','fundamental_group',
             'local','H1_matrix','H2_matrix']}

if __name__=='__main__':
    overlap=[];new=[];explicit=[];extras=[]
    for key,info in sorted(C.PROFILES.items()):
        den=int(S.Rational(info['height_matrix'][0][0]).q)
        target=next(j for j,k in enumerate(info['kodaira_types']) if k.startswith('I') and k[1:].isdigit())
        weights=[0]*len(info['kodaira_types']);weights[target]=1
        for e in [-1,1]:
            a=C.compute(*key,den,1,weights,e=e)
            b=G.compute(*key,den,1,weights,e=e)
            assert a['homology']==b['homology'] and a['H2_matrix']==b['H2_matrix']
            overlap.append(dict(key=key,e=e,homology=a['homology']))
    print('Matrix comparisons with Theorem 20.5',len(overlap),flush=True)
    for a,b in [(2,4),(4,2)]:
        for zero in range(1,5):
            weights=[0]*5;weights[zero]=1
            for e in [-1,1]:
                r=C.compute(45,'default',a,b,weights,e=e)
                assert r['homology'][1]==dict(free=0,torsion=[])
                assert r['homology'][2]==dict(free=0,torsion=[b])
                assert r['homology'][3]==dict(free=0,torsion=[b])
                assert r['fundamental_group']['vertical_quotient']==dict(free=0,torsion=[])
                explicit.append(packed(r))
    print('OS45 cases of Theorem 20.9',len(explicit),flush=True)
    catalog=json.loads((ROOT/'root_vertical_corrections.json').read_text())
    for profile in catalog['global_profile_residue_cases']:
        key=(profile['os_entry'],profile['profile']);info=C.PROFILES[key]
        den=profile['height_denominator'];kinds=info['kodaira_types']
        sites=[j for j,k in enumerate(kinds) if k.startswith('I') and k[1:].isdigit()]
        alloriginal=[j for j,k in enumerate(kinds) if j not in sites]
        for a,b in profile['new_pairs_beyond_narrowness_OR']:
            height=a*b//den
            for zero in sites:
                weights=[0]*len(kinds);weights[zero]=height
                for orig in sorted({tuple(),tuple(alloriginal)}):
                    r=C.compute(*key,a,b,weights,original=orig,e=1)
                    new.append(packed(r))
            # A separate regular zero and a regular free logarithm.
            weights=[0]*len(kinds)+[height]
            r=C.compute(*key,a+den,b,weights[:-1]+[(a+den)*b//den],
                        original=alloriginal,e=-1,regular=[dict(m=2,v=[0,0,0,1])])
            extras.append(packed(r))
        if profile['new_pairs_beyond_narrowness_OR']:
            print(key,'residue pairs with both classes nonzero at some site',len(profile['new_pairs_beyond_narrowness_OR']),flush=True)
    distinct={(r['entry'],r['profile'],r['P'],r['Q'],tuple(r['weights']),tuple(r['original_sites'])) for r in new}
    assert (len(overlap),len(explicit),len(new),len(distinct),len(extras))==(42,16,212,194,45)
    report=dict(scope=__doc__,matrix_overlaps=overlap,OS45_examples=explicit,
                joint_residue_cases=new,additional_weights_and_regular_logs=extras)
    (ROOT/'manifolds_height_integral_smith.json').write_text(json.dumps(report,indent=2,default=int)+'\n')
    print('Joint residue cases',len(new),'including repetitions, distinct inputs',len(distinct),flush=True)
    print('Additional higher-weight and regular-log Smiths',len(extras),flush=True)
