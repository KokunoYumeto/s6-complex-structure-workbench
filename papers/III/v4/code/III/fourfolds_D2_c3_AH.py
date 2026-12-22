"""Theorem 23.2. The doubled line and the two fixed curves at order three.

The seven marked rows give eight filling patterns. The scalar coordinates in the
Tate data are physical coordinates. Evaluate the support on the images
of the two triangles incident to the vertical edge in the primitive basis.
The order-nine invariant also uses the suspension argument in the proof.
"""
from pathlib import Path
from itertools import product
from math import gcd
import json
import sympy as S
from sympy.matrices.normalforms import smith_normal_form, hermite_normal_form

ROOT=Path(__file__).resolve().parent
key=lambda r:(r['entry'],r['profile'],r['a'],r['b'],r['zero_index'])
patterns=json.loads((ROOT/'root_remaining_smooth_profiles.json').read_text())['nontrivial_c_patterns']
monodromy={key(r):r for r in json.loads((ROOT/'manifolds_sphere_monodromies.json').read_text())['rows']}
finite_rows={key(r):r for r in json.loads((ROOT/'manifolds_all_finite_logs.json').read_text())['rows']}

# Coordinates are logarithms of (z,v,zeta,1).  All entries are exact.
a,b,tau,xi,beta=S.symbols('a b tau xi beta',integer=True)
h=S.Matrix([[1,0,0,tau],[0,1,0,a*xi],[-2*a,0,1,0],[0,0,0,1]])
F=S.Matrix([[1,0,0,-b*xi],[0,1,0,beta],[0,2*b,1,-a*b*xi+b*beta],[0,0,0,1]])
J=S.Matrix([[-1,0,0,0],[0,-1,0,0],[-2*a,0,1,0],[0,0,0,1]])
assert S.simplify(h*F-F*h)==S.zeros(4)
assert J*J==S.eye(4)
assert S.simplify(J*h*J-h.inv())==S.zeros(4)
assert S.simplify(J*F*J-F.inv())==S.zeros(4)
print('Doubled AH commutation and normalized inversion: PASS')

x,y,j=S.symbols('x y j',integer=True)
records=[];normal_checks=[];original_checks=[];matrix_checks=0
for prime in (3,):
    selected=[r for r in patterns if r['c']==prime]
    for pattern in selected:
        frow=finite_rows[key(pattern)]
        assert frow['b']%prime==0
        for site in pattern['finite_indices']:
            loc=frow['local'][site]
            assert loc['gamma_index']==1
            assert frow['b']%loc['q']==0
            coeff=frow['b']//loc['q']
            assert coeff==loc['normal_fibre_coefficient']==3
            # The complete normal row has coefficients
            # (b/q)*n and -alpha*b*r; checking both integer factors
            # proves divisibility for every allowed numerator/twist.
            assert coeff%prime==0 and frow['b']%prime==0
            normal_checks.append(dict(key=list(key(pattern)),site=site,
                gamma_index=loc['gamma_index'],q=loc['q'],
                fibre_n_factor=coeff,vertical_alpha_r_factor=-frow['b'],
                ordinary_clutch_e_factor=frow['b']))
        for site,choice in pattern['additive_choices']:
            if choice=='original':
                assert frow['local'][site]['original_minimal']
                original_checks.append(dict(key=list(key(pattern)),site=site,
                                            normal_fibre_coefficient=0))
    tates=json.loads((ROOT/f'manifolds_c{prime}_tate_markings.json').read_text())
    assert {tuple(r['key']) for r in tates}=={key(r) for r in selected}
    for tr in tates:
        K=tuple(tr['key']);row=monodromy[K];aa,bb=row['a'],row['b']
        assert bb%prime==0 and gcd(aa,prime)==1
        Omega=S.diag(aa*S.Matrix([[0,1],[-1,0]]),S.Matrix([[0,-bb],[bb,0]]))
        for local in row['local']:
            M=S.Matrix(local['matrix'])
            assert M.T*Omega*M==Omega
        angular=[S.Matrix(loc['toric_vanishing_basis'])
                 for loc in row['local'] if 'toric_vanishing_basis' in loc]
        angular=S.Matrix.hstack(*angular)
        angular_hnf=hermite_normal_form(angular)
        assert angular_hnf==S.eye(4)[:,:3]
        global_images=S.Matrix.hstack(*(S.Matrix(loc['matrix'])-S.eye(4)
                                        for loc in row['local']))
        global_hnf=hermite_normal_form(global_images)
        assert global_hnf==S.eye(4)[:,:3]
        sn=smith_normal_form(angular,domain=S.ZZ)
        inv=[abs(int(sn[i,i])) for i in range(min(sn.shape)) if sn[i,i]]
        assert inv==[1,1,1]
        rec={'prime':prime,'key':list(K),'angular_smith':inv,
             'angular_hnf':angular_hnf.tolist(),
             'global_images_hnf':global_hnf.tolist(),'local':[]}
        fixed=[]
        for loc in tr['local']:
            n,r,rho=loc['valuations'];P=S.Matrix(loc['period_matrix'])
            assert P==S.Matrix([[n,-bb*r],[aa*r,rho]])
            C=S.Matrix(loc['basis']);A=S.Matrix(row['local'][loc['site']]['matrix'])
            adapted=S.eye(4);adapted[0,1]=n;adapted[2,1]=aa*r
            adapted[0,3]=-bb*r;adapted[2,3]=rho
            assert C.det()==1 and C.inv()*A*C==adapted
            assert adapted==S.Matrix(loc['adapted_monodromy'])
            matrix_checks+=1
            item={'site':loc['site'],'type':loc['type'],'zero':loc['zero'],
                  'valuations':[n,r,rho]}
            if loc['zero']:
                assert P.det()==1
                psi=S.expand(-aa*rho*x*x-2*aa*bb*r*x*y+bb*n*y*y+aa*x)
                assert S.expand(psi.subs({x:x+n,y:y+aa*r},simultaneous=True)-psi)==-2*aa*x
                assert S.expand(psi.subs({x:x-bb*r,y:y+rho},simultaneous=True)-psi)==2*bb*y+bb*rho-aa*bb*r
                # The first primitive elliptic vector has positive leading entry.
                eps=next(1 if v>0 else -1 for v in C[:2,0] if v)
                basis=P*S.diag(eps,1)
                kappa=-eps*r
                assert basis.det()==eps
                heights=lambda v: int(psi.subs({x:v[0],y:v[1]}))
                e1,e2=basis[:,0],basis[:,1]
                deg=heights(S.zeros(2,1))+heights(e2)-heights(e1)-heights(e2-e1)
                assert deg==2*aa*(n-bb*kappa)
                d=S.Matrix([0,1])
                # The vector coordinate uses the negative of the frame support.
                def exponent(v):
                    B=S.Matrix.hstack(v,e2)
                    slope=S.Matrix([[heights(v),heights(e2)]])*B.inv()
                    return -int((slope*d)[0])
                chars=[exponent(v) for v in (e1,e2-e1)]
                assert all(c%prime==0 for c in chars)
                alpha=(deg//2)%prime
                assert alpha==aa*n%prime and alpha
                rec['signed_wall_half_mod_p']=alpha
                rec['cusp_alpha']=1
                item.update(support=str(psi),scalar_character_mod_p=0,
                            endpoint_exponents=chars,doubled_curve_degree=deg,
                            alpha_mod_p=alpha)
            else:
                assert P.det()==0
                primitive=hermite_normal_form(P)
                assert primitive.shape==(2,1)
                assert gcd(int(primitive[0,0]),int(primitive[1,0]))==1
                isotropy=abs(int(primitive[0,0]))
                item['scalar_isotropy']=isotropy
                u1,u2=map(int,primitive)
                alpha=n//u1;bet=-bb*r//u1
                assert P==S.Matrix([[alpha*u1,bet*u1],[alpha*u2,bet*u2]])
                assert gcd(alpha,bet)==1 and aa*u1%alpha==0
                rankone_support=-(aa*u1//alpha)*j*(j-alpha)
                assert S.expand(rankone_support.subs(j,j+alpha)-rankone_support)==-2*aa*u1*j
                assert S.expand(rankone_support.subs(j,j+bet)-rankone_support)==2*bb*u2*j+bb*rho-aa*bb*r
                item.update(primitive_period=[u1,u2],period_coefficients=[alpha,bet],
                            integral_support=str(rankone_support))
                if isotropy%prime==0:
                    assert n==prime and gcd(aa*r,n)==1
                    w=pow(aa*r,-1,prime)
                    support=-aa*n*j*(j-1)
                    assert S.expand(support.subs(j,j+1)-support)==-2*aa*n*j
                    item.update(normal_weight_mod_p=w,normal_weight_squared_mod_p=w*w%prime,
                                support=str(support),scalar_character_mod_p=0)
                    fixed.append(item)
            rec['local'].append(item)
        assert len(fixed)==1
        w=fixed[0]['normal_weight_mod_p'];alpha=rec['cusp_alpha']
        # Curve normalization. The cusp weight has square one modulo three.
        alpha_elliptic=-w*w*alpha%prime
        assert alpha_elliptic==(-bb//prime)*pow(rec['signed_wall_half_mod_p'],-1,prime)%prime
        p1=-2*(alpha+alpha_elliptic)%prime
        refined=p1*pow(4,-1,prime)%prime
        rec.update(elliptic_alpha=alpha_elliptic,normalized_p1=p1,
                   normalized_refined_p=refined,mu_mod3=0,
                   full_mu=0,
                   full_mu_status="Theorem 23.2, steps 6 and 7. The elliptic restriction comes from a suspension.")
        assert refined==p1==0 and w*w%3==1
        rec.update(local_tests_pass=True)
        records.append(rec)
        print('ROW',K,'p',prime,'fixed weights',w,'curve-normalized refined p',refined,'PASS')

assert len(records)==7
result={'scope':__doc__,'rows':records,'patterns':[
            {k:v for k,v in p.items() if k!='smooth_status'} for p in selected],
        'adapted_matrix_checks':matrix_checks,
        'full_four_row_hnf_checks':2*len(records),
        'finite_normal_checks':normal_checks,'original_choice_checks':original_checks,
        'global_status':'Theorem 23.2 gives the vanishing order-nine invariant and the oriented surgery model.'}
(ROOT/'fourfolds_D2_c3_AH.json').write_text(json.dumps(result,indent=2,default=int)+'\n')
assert len(normal_checks)==3 and len(original_checks)==2
print('ALL7 MARKED ROWS /8 FILLING PATTERNS:',matrix_checks,
      'ADAPTED MATRICES;14 FULL FOUR-ROW HNF CHECKS;3 FINITE NORMAL ROWS;2 ORIGINAL CHOICES: PASS')
print('The order-nine calculation uses Theorem 23.2, steps 6 and 7.')
