"""Appell--Humbert lines and physical weights in Theorem 22.4.

The 36 patterns come from 30 marked monodromy rows. Pull the
physical support back to the two incident triangles, then compare
the two normal representations for the same subgroup generator.
The geometric extension and localization are proved in the theorem.
"""
from pathlib import Path
from math import gcd
import json
import sympy as S
from sympy.matrices.normalforms import smith_normal_form, hermite_normal_form

ROOT=Path(__file__).resolve().parent
key=lambda r:(r['entry'],r['profile'],r['a'],r['b'],r['zero_index'])
patterns=json.loads((ROOT/'root_remaining_smooth_profiles.json').read_text())['nontrivial_c_patterns']
monodromy={key(r):r for r in json.loads((ROOT/'manifolds_sphere_monodromies.json').read_text())['rows']}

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
records=[]
for prime in (5,7):
    selected=[r for r in patterns if r['c']==prime]
    tates=json.loads((ROOT/f'manifolds_c{prime}_tate_markings.json').read_text())
    assert {tuple(r['key']) for r in tates}=={key(r) for r in selected}
    for tr in tates:
        K=tuple(tr['key']);row=monodromy[K];aa,bb=row['a'],row['b']
        assert bb%prime==0 and gcd(aa,prime)==1
        Omega=S.diag(aa*S.Matrix([[0,1],[-1,0]]),S.Matrix([[0,-bb],[bb,0]]))
        for local in row['local']:
            M=S.Matrix(local['matrix'])
            assert M.T*Omega*M==Omega
        angular=[S.Matrix(loc['toric_vanishing_basis'])[:3,:]
                 for loc in row['local'] if 'toric_vanishing_basis' in loc]
        angular=S.Matrix.hstack(*angular)
        sn=smith_normal_form(angular,domain=S.ZZ)
        inv=[abs(int(sn[i,i])) for i in range(min(sn.shape)) if sn[i,i]]
        assert inv==[1,1,1]
        rec={'prime':prime,'key':list(K),'angular_smith':inv,'local':[]}
        fixed=[]
        for loc in tr['local']:
            n,r,rho=loc['valuations'];P=S.Matrix(loc['period_matrix'])
            assert P==S.Matrix([[n,-bb*r],[aa*r,rho]])
            B=S.Matrix(loc['basis'])
            if next(t for t in B[:2,0] if t)<0:
                B=B*S.diag(-1,-1,1,1)
                r=-r
                P=S.Matrix([[n,-bb*r],[aa*r,rho]])
            T=S.Matrix(row['local'][loc['site']]['matrix'])
            assert B.det()==1
            L=S.eye(4)
            L[0,1],L[0,3],L[2,1],L[2,3]=n,-bb*r,aa*r,rho
            assert T*B==B*L
            item={'site':loc['site'],'type':loc['type'],'zero':loc['zero'],
                  'basis':B.tolist(),'period_matrix':P.tolist(),'valuations':[n,r,rho]}
            if loc['zero']:
                assert P.det()==1
                psi=S.expand(-aa*rho*x*x-2*aa*bb*r*x*y+bb*n*y*y+aa*x)
                assert S.expand(psi.subs({x:x+n,y:y+aa*r},simultaneous=True)-psi)==-2*aa*x
                assert S.expand(psi.subs({x:x-bb*r,y:y+rho},simultaneous=True)-psi)==2*bb*y+bb*rho-aa*bb*r
                vertical=S.Poly(S.expand(psi.subs(y,y+1)-psi),x,y)
                assert all(int(v)%prime==0 for v in vertical.coeffs())
                # The support in physical coordinates is the negative
                # of the quadratic support plus a scalar-invariant linear term.
                def height(i,k):
                    xx,yy=P*S.Matrix([i,k])
                    h=psi.subs({x:xx,y:yy})
                    assert S.denom(h)==1
                    return int(h)
                h00,h10,h01,hm1=[height(*v) for v in ((0,0),(1,0),(0,1),(-1,1))]
                degree=h00+h01-h10-hm1
                assert degree==2*aa*(n+bb*r)
                d=P.inv()*S.Matrix([0,1])
                assert d==S.Matrix([bb*r,n])
                exponents=[int(-(slope*d)[0]) for slope in
                           (S.Matrix([[h10-h00,h01-h00]]),S.Matrix([[h01-hm1,h01-h00]]))]
                assert all(t%prime==0 for t in exponents)
                nu=n
                cusp=(degree//2)%prime
                assert cusp==aa*nu%prime and cusp
                rec.update(signed_wall_half_mod_p=cusp,cusp_alpha=1,
                           cusp_normal_weights=[(-nu)%prime,nu%prime])
                item.update(support=str(psi),scalar_character_mod_p=0,
                            vertex_values=[h00,h10,h01,hm1],circle_exponents=exponents,
                            doubled_curve_degree=degree,alpha_mod_p=cusp)
            else:
                assert P.det()==0
                primitive=hermite_normal_form(P)
                assert primitive.shape==(2,1)
                assert gcd(int(primitive[0,0]),int(primitive[1,0]))==1
                isotropy=abs(int(primitive[0,0]))
                item['scalar_isotropy']=isotropy
                u1,u2=map(int,primitive)
                if u1<0:u1,u2=-u1,-u2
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
                    assert S.expand(support-rankone_support)==0
                    item.update(normal_weight_mod_p=w,normal_weight_squared_mod_p=w*w%prime,
                                support=str(support),scalar_character_mod_p=0,
                                doubled_curve_degree=-2*(bb//prime))
                    fixed.append(item)
            rec['local'].append(item)
        assert len(fixed)==1
        w=fixed[0]['normal_weight_mod_p']
        # The subgroup automorphism divides both normal weights by nu.
        # The marking by the rational curve divides evaluations by a*nu.
        w_rel=w*pow(nu,-1,prime)%prime
        elliptic=-(bb//prime)%prime
        assert (cusp*w*w+elliptic*nu*nu)%prime==0
        alpha_elliptic=elliptic*pow(cusp,-1,prime)%prime
        assert alpha_elliptic==-w_rel*w_rel%prime
        p1=-2*(1+alpha_elliptic)%prime
        refined=p1*pow(4,-1,prime)%prime
        fibre_p1=-2*(cusp+elliptic)%prime
        assert p1*cusp%prime==fibre_p1
        assert (refined==0)==((w*w-nu*nu)%prime==0)
        rec.update(elliptic_alpha=alpha_elliptic,normalized_weight=w_rel,
                   normalized_p1=p1,normalized_refined_p=refined,
                   fibre_p1=fibre_p1,fibre_refined_p=refined*cusp%prime,
                   mu=0,smooth_orbit=int(refined!=0))
        records.append(rec)
        print('ROW',K,'p',prime,'physical and normalized weights',w,w_rel,
              'refined coordinates on C and s',refined,rec['fibre_refined_p'])

assert len(records)==30
lookup={tuple(r['key']):r for r in records}
assert len(lookup)==30
selected=[p for p in patterns if p['c'] in (5,7)]
for pat in selected:
    pat.pop('smooth_status',None)
    r=lookup[key(pat)]
    pat.update(refined_coefficient=r['fibre_refined_p'],smooth_orbit=r['smooth_orbit'])
for p,c in ((5,0),(5,1),(7,1)):
    assert sum((t['c'],t['smooth_orbit'])==(p,c) for t in selected)==12
assert len(selected)==36
result={'scope':__doc__,'rows':records,'patterns':selected}
(ROOT/'manifolds_odd_prime_AH.json').write_text(json.dumps(result,indent=2,default=int)+'\n')
print('30 marked rows and 36 filling patterns. Each oriented type has 12 patterns.')
