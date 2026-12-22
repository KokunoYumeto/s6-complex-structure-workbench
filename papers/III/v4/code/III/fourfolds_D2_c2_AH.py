"""Appell--Humbert lines for the minimal order-two data of Theorem 22.2.

The 15 patterns use 13 marked monodromy rows. Test all 16 lattice
vectors modulo two at every site. Evaluate the physical support on
the images of the two triangles incident to the fixed rational curve.
"""
from pathlib import Path
from itertools import product
import json
import sympy as S
from sympy.matrices.normalforms import hermite_normal_form

root=Path(__file__).resolve().parent
patterns=[r for r in json.loads((root/'root_remaining_smooth_profiles.json').read_text())
          ['nontrivial_c_patterns'] if r['c']==2]
monos=json.loads((root/'manifolds_sphere_monodromies.json').read_text())['rows']
tate=json.loads((root/'manifolds_c2_tate_markings.json').read_text())
key=lambda r:(r['entry'],r['profile'],r['a'],r['b'],r['zero_index'])
monodromy={key(r):r for r in monos};tates={tuple(r['key']):r for r in tate}

# Multiplicative factors are checked on logarithms, modulo integral shifts
# of the auxiliary logarithmic coordinate.  J is normalized at the origin.
a,d,tau,xi,beta=S.symbols('a d tau xi beta',integer=True)
b=2*d
h=S.Matrix([[1,0,0,tau],[0,1,0,a*xi],[-a,0,1,a/2],[0,0,0,1]])
F=S.Matrix([[1,0,0,-b*xi],[0,1,0,beta],[0,b,1,-a*b*xi/2+b*beta/2],[0,0,0,1]])
J=S.Matrix([[-1,0,0,0],[0,-1,0,0],[-a,0,1,0],[0,0,0,1]])
assert S.simplify(h*F-F*h)==S.zeros(4)
assert J*J==S.eye(4)
diff=S.simplify(J*h*J-h.inv());expected=S.zeros(4);expected[2,3]=a
assert diff==expected and S.simplify(J*F*J-F.inv())==S.zeros(4)
print('Commutation and normalized inversion identities hold.',flush=True)

x,y,z=S.symbols('x y z',integer=True)
records=[];checks=0
for K in sorted(set(key(r) for r in patterns)):
    row=monodromy[K];aa,bb=row['a'],row['b']
    assert aa%2==1 and bb in (2,6)
    Omega=S.diag(aa*S.Matrix([[0,1],[-1,0]]),S.Matrix([[0,-bb],[bb,0]]))
    q=lambda v:int(aa*(v[0]+v[1]+v[0]*v[1]))%2
    for local in row['local']:
        M=S.Matrix(local['matrix']);assert M.T*Omega*M==Omega
        for v in product((0,1),repeat=4):
            assert q(M*S.Matrix(v))==q(v);checks+=1
    angular=S.Matrix.hstack(*(S.Matrix(t['toric_vanishing_basis']) for t in row['local']
                              if 'toric_vanishing_basis' in t))
    angular_hnf=hermite_normal_form(angular)
    assert angular_hnf==S.eye(4)[:,:3]
    global_images=S.Matrix.hstack(*(S.Matrix(t['matrix'])-S.eye(4) for t in row['local']))
    assert hermite_normal_form(global_images)==S.eye(4)[:,:3]
    rec={'key':list(K),'angular_hnf':angular_hnf.tolist(),'local':[]};elliptic_fixed=0
    for local in tates[K]['local']:
        n,j,rho=local['valuations'];P=S.Matrix(local['period_matrix'])
        assert P==S.Matrix([[n,-bb*j],[aa*j,rho]])
        C=S.Matrix(local['basis']);A=S.Matrix(row['local'][local['site']]['matrix'])
        # Use the positive first nonzero coordinate for the primitive u.
        if next(v for v in C[:2,0] if v)<0:
            C=C*S.diag(-1,-1,1,1)
            j=-j
            P=S.Matrix([[n,-bb*j],[aa*j,rho]])
        adapted=S.eye(4);adapted[0,1]=n;adapted[2,1]=aa*j
        adapted[0,3]=-bb*j;adapted[2,3]=rho
        assert C.det()==1 and C.inv()*A*C==adapted
        entry={'site':local['site'],'type':local['type'],'zero':local['zero'],
               'basis':C.tolist(),'valuations':[n,j,rho],'period_matrix':P.tolist()}
        if local['zero']:
            assert P.det()==1 and n%2 and rho%2
            phi=S.expand((-aa*rho*x*x-2*aa*bb*j*x*y+bb*n*y*y+aa*x)/2)
            assert S.expand(phi.subs({x:x+n,y:y+aa*j},simultaneous=True)-phi)==-aa*x
            expected=bb*y+S.Rational(bb*rho-aa*bb*j,2)
            assert S.expand(phi.subs({x:x-bb*j,y:y+rho},simultaneous=True)-phi-expected)==0
            # The physical support phi composes with P to give -psi
            # plus a linear form. The latter cancels from the wall degree.
            def height(i,k):
                xx,yy=P*S.Matrix([i,k])
                h0=phi.subs({x:xx,y:yy})
                assert S.denom(h0)==1
                return int(h0)
            h00,h10,h01,hm1=[height(*v) for v in ((0,0),(1,0),(0,1),(-1,1))]
            degree=h00+h01-h10-hm1
            assert degree==aa*(n+bb*j) and degree%2==1
            # In the physical frame the two fibre exponents use minus
            # the interpolated slope in the direction P^-1 delta.
            direction=P.inv()*S.Matrix([0,1])
            assert direction==S.Matrix([bb*j,n])
            exponents=[int(-(slope*direction)[0]) for slope in
                       (S.Matrix([[h10-h00,h01-h00]]),S.Matrix([[h01-hm1,h01-h00]]))]
            assert all(t%2==(1-j)%2 for t in exponents)
            entry.update(support=str(phi),vertex_values=[h00,h10,h01,hm1],
                         circle_exponents=exponents,vertical_character=exponents[0]%2,
                         fixed_curve_degree=degree)
        else:
            assert P.det()==0
            V=hermite_normal_form(P);assert V.shape==(2,1)
            assert S.gcd(V[0,0],V[1,0])==1
            if V[0,0]<0:V=-V
            u1,u2=map(int,V[:,0]);al=S.Rational(n,u1);be=S.Rational(-bb*j,u1)
            assert al.q==be.q==1 and S.gcd(al,be)==1
            assert al*u2==aa*j and be*u2==rho
            coeff=S.Rational(aa*u1,al);assert coeff.q==1
            rankone=S.expand(-coeff*z*(z-al)/2)
            assert S.expand(rankone.subs(z,z+al)-rankone)==-aa*u1*z
            assert S.expand(rankone.subs(z,z+be)-rankone)==bb*u2*z+S.Rational(bb*rho-aa*bb*j,2)
            assert al%2 or coeff%2==0
            isotropy=abs(int(V[0,0]))
            entry['scalar_isotropy_on_double_curve']=isotropy
            entry['primitive_valuation']=V.tolist()
            entry['period_coefficients']=[int(al),int(be)]
            entry['exact_rankone_support']=str(rankone)
            if isotropy%2==0:
                elliptic_fixed+=1
                assert n==2 and j%2 and rho==-aa*bb*j*j//2
                u=(1-aa*j)//2
                coordinate=S.Matrix([[u,1],[-aa*j,2]])
                assert coordinate.det()==1
                assert coordinate*S.Matrix([2,aa*j])==S.Matrix([1,0])
                # z=x^2 y^-1, v=x^(a*j) y^u.  The h multiplier has
                # x exponent -2a. F*h^(b*j/2) has x exponent 0 and y exponent b/2.
                r=bb*j//2
                assert -2*aa*r+aa*j*bb==0 and aa*r+u*bb==bb//2
                support=-aa*z*(z-1)
                assert S.expand(support.subs(z,z+1)-support)==-2*aa*z
                entry.update(coordinates=coordinate.tolist(),support=str(support),
                             involution_character=(1-aa)%2,F_y_exponent=bb//2,
                             fixed_curve_degree=-bb//2)
        rec['local'].append(entry)
    assert elliptic_fixed==1
    records.append(rec)
    cusp,=[t for t in rec['local'] if t['zero']]
    print('ROW',K,'rational degree and character',cusp['fixed_curve_degree'],
          cusp['vertical_character'],'elliptic degree and character',-bb//2,0,flush=True)
assert len(patterns)==15 and len(records)==13
vertical_index={'II':1,'III':2,'IV':3,'III*':2,'IV*':3}
weights={tuple(r['key']):next(t['vertical_character'] for t in r['local'] if t['zero']) for r in records}
assert checks==928
for p in patterns:
    p.pop('smooth_status',None)
    assert len(p['finite_types'])<=1
    qi=vertical_index[p['finite_types'][0]] if p['finite_types'] else 1
    assert p['b']==2*qi
    p['cube_mod_two']=weights[key(p)]
assert sum(p['cube_mod_two'] for p in patterns)==8
result={'patterns':patterns,'initial_rows':records,'semicharacter_tests':checks,
        'scope':'Theorem 22.2. Line factors, fixed curves, angular and coinvariant lattices, and the even finite normal coefficient b/q.'}
(root/'fourfolds_D2_c2_AH.json').write_text(json.dumps(result,indent=2,default=int)+'\n')
print('15 patterns, 13 marked rows,',checks,'semicharacter tests, 13 pairs of Hermite forms.')
