"""Theorem 22.6. Mixed orders 10 and 14.

For each of ten marked rows compute the two finite characters on the
chosen fan and compare the normal weights for a common generator.
The twelve filling patterns have the same invariants for every
allowed affine twist at a given site, as proved in Theorem 22.6.
"""
from pathlib import Path
from itertools import product
from math import gcd
import json
import sympy as S
from sympy.matrices.normalforms import hermite_normal_form
ROOT=Path(__file__).resolve().parent
key=lambda x:(x['entry'],x['profile'],x['a'],x['b'],x['zero_index'])
patterns=json.loads((ROOT/'root_remaining_smooth_profiles.json').read_text())['nontrivial_c_patterns']
rows={key(x):x for x in json.loads((ROOT/'manifolds_sphere_monodromies.json').read_text())['rows']}
finite_rows={key(x):x for x in json.loads((ROOT/'manifolds_all_finite_logs.json').read_text())['rows']}
x,y,j=S.symbols('x y j',integer=True)
records=[];semi=0;cap_checks=[]
for c,prime in [(10,5),(14,7)]:
    selected=[p for p in patterns if p['c']==c]
    for pattern in selected:
        frow=finite_rows[key(pattern)]
        for site in pattern['finite_indices']:
            loc=frow['local'][site]
            assert loc['gamma_index']==1
            assert frow['b']%loc['q']==0
            assert frow['b']//loc['q']==loc['normal_fibre_coefficient']
            assert loc['normal_fibre_coefficient']%c==0 and frow['b']%c==0
            cap_checks.append(dict(key=list(key(pattern)),site=site,
                                  normal_fibre_coefficient=loc['normal_fibre_coefficient'],
                                  gamma_index=loc['gamma_index'],q=loc['q']))
        for site,choice in pattern['additive_choices']:
            if choice=='original':assert frow['local'][site]['original_minimal']
    tates=json.loads((ROOT/f'manifolds_c{c}_tate_markings.json').read_text())
    assert set(map(lambda t:tuple(t['key']),tates))==set(map(key,selected))
    for tr in tates:
        K=tuple(tr['key']);row=rows[K];a,b=row['a'],row['b']
        assert a%2 and b%4==2 and b%prime==0 and gcd(a,b)==1
        omega=S.diag(a*S.Matrix([[0,1],[-1,0]]),S.Matrix([[0,-b],[b,0]]))
        q=lambda v:int(a*(v[0]+v[1]+v[0]*v[1]))%2
        for loc in row['local']:
            A=S.Matrix(loc['matrix']);assert A.T*omega*A==omega
            for v in product((0,1),repeat=4):
                assert q(A*S.Matrix(v))==q(v);semi+=1
        angular=S.Matrix.hstack(*(S.Matrix(loc['toric_vanishing_basis']) for loc in row['local'] if 'toric_vanishing_basis' in loc))
        globalimages=S.Matrix.hstack(*(S.Matrix(loc['matrix'])-S.eye(4) for loc in row['local']))
        assert hermite_normal_form(angular)==S.eye(4)[:,:3]
        assert hermite_normal_form(globalimages)==S.eye(4)[:,:3]
        rec={'residual':c,'odd_prime':prime,'key':list(K),'local':[]}
        fixed2=[];fixedodd=[]
        for loc in tr['local']:
            n,r,rho=loc['valuations'];P=S.Matrix(loc['period_matrix'])
            assert P==S.Matrix([[n,-b*r],[a*r,rho]])
            B=S.Matrix(loc['basis'])
            if next(t for t in B[:2,0] if t)<0:
                B=B*S.diag(-1,-1,1,1)
                r=-r
                P=S.Matrix([[n,-b*r],[a*r,rho]])
            T=S.Matrix(row['local'][loc['site']]['matrix'])
            L=S.eye(4)
            L[0,1],L[0,3],L[2,1],L[2,3]=n,-b*r,a*r,rho
            assert B.det()==1 and T*B==B*L
            ent={'site':loc['site'],'type':loc['type'],'zero':loc['zero'],
                 'basis':B.tolist(),'period_matrix':P.tolist(),'valuations':[n,r,rho]}
            if loc['zero']:
                assert P.det()==1 and n%2 and rho%2
                psi=S.expand((-a*rho*x*x-2*a*b*r*x*y+b*n*y*y+a*x)/2)
                assert S.expand(psi.subs({x:x+n,y:y+a*r},simultaneous=True)-psi)==-a*x
                assert S.expand(psi.subs({x:x-b*r,y:y+rho},simultaneous=True)-psi)==b*y+S.Rational(b*rho-a*b*r,2)
                assert a*rho%2
                for xx,yy in product((0,1),repeat=2):assert S.denom(psi.subs({x:xx,y:yy}))==1
                # Pull the physical height back to the marked triangulation.
                def height(i,k):
                    xx,yy=P*S.Matrix([i,k])
                    h=psi.subs({x:xx,y:yy})
                    assert S.denom(h)==1
                    return int(h)
                h00,h10,h01,hm1=[height(*v) for v in ((0,0),(1,0),(0,1),(-1,1))]
                degree=h00+h01-h10-hm1
                assert degree==a*(n+b*r) and degree%2
                d=P.inv()*S.Matrix([0,1])
                assert d==S.Matrix([b*r,n]) and n%prime
                exponents=[int(-(slope*d)[0]) for slope in
                           (S.Matrix([[h10-h00,h01-h00]]),S.Matrix([[h01-hm1,h01-h00]]))]
                assert all(t%c==exponents[0]%c and t%prime==0 for t in exponents)
                cube=exponents[0]%2
                nu=n
                assert cube==(1-r)%2 and degree%prime==a*nu%prime
                ent.update(support=str(psi),involution_character=cube,odd_prime_character=0,
                           vertex_values=[h00,h10,h01,hm1],circle_exponents=exponents,
                           degree=degree,normal_weights=[-nu,nu])
            else:
                assert P.det()==0
                U=hermite_normal_form(P);assert U.shape==(2,1)
                u1,u2=map(int,U);assert gcd(u1,u2)==1
                if u1<0:u1,u2=-u1,-u2
                alpha=n//u1;beta=-b*r//u1
                assert P==S.Matrix([[alpha*u1,beta*u1],[alpha*u2,beta*u2]])
                assert gcd(alpha,beta)==1 and a*u1%alpha==0
                psi=-S.Rational(a*u1,2*alpha)*j*(j-alpha)
                assert S.expand(psi.subs(j,j+alpha)-psi)==-a*u1*j
                assert S.expand(psi.subs(j,j+beta)-psi)==b*u2*j+S.Rational(b*rho-a*b*r,2), (K,loc,alpha,beta,psi,S.expand(psi.subs(j,j+beta)-psi), b*u2*j+S.Rational(b*rho-a*b*r,2))
                assert alpha%2==1 or (a*u1//alpha)%2==0
                for jj in range(4):assert S.denom(psi.subs(j,jj))==1
                ent.update(primitive_period=[u1,u2],period_coefficients=[alpha,beta],support=str(psi))
                if u1%2==0:
                    assert n==2 and alpha==1 and a*r%2
                    assert S.expand(psi+a*j*(j-1))==0
                    assert q(B[:,0]+((1+a*r)//2)*B[:,2])==1
                    assert (1-a)%2==0 and b//2%2
                    fixed2.append(loc['site'])
                    ent.update(involution_character=0,degree=-(b//2))
                if u1%prime==0:
                    assert n==prime and alpha==1 and gcd(a*r,prime)==1
                    w=pow(a*r,-1,prime)
                    assert S.expand(2*psi+a*prime*j*(j-1))==0
                    fixedodd.append(loc['site'])
                    ent.update(odd_prime_character=0,normal_weight=w,degree=-(b//prime))
            rec['local'].append(ent)
        assert len(fixed2)==len(fixedodd)==1
        w_rel=w*pow(nu,-1,prime)%prime
        assert (degree*w*w-(b//prime)*nu*nu)%prime==0
        refined_z=(w_rel*w_rel-1)*pow(2,-1,prime)%prime
        Pp=refined_z*degree%prime
        assert (2*Pp+a*nu-b//prime)%prime==0
        full=(prime*cube+(1-prime)*Pp)%c
        rec.update(mod2_cube=cube,odd_mu=0,fixed_elliptic_mod2=fixed2[0],
                   fixed_elliptic_modp=fixedodd[0],normalized_weight=w_rel,
                   normalized_refined_p=refined_z,odd_refined_p=Pp,
                   odd_smooth_orbit=int(Pp!=0),P_full=full,mu=prime*cube)
        records.append(rec)
        print('ROW',K,'c',c,'mod2 cube',cube,'P_p',Pp,'P',full,'mu',prime*cube)

lookup={tuple(r['key']):r for r in records}
assert len(records)==len(lookup)==10 and semi==736 and len(cap_checks)==3
selected=[p for p in patterns if p['c'] in (10,14)]
assert len(selected)==12
for pat in selected:
    pat.pop('smooth_status',None)
    r=lookup[key(pat)]
    pat.update({k:r[k] for k in ('mod2_cube','odd_refined_p','odd_smooth_orbit','P_full','mu')})
(ROOT/'manifolds_mixed_prime_AH.json').write_text(json.dumps({
    'scope':__doc__,'rows':records,'patterns':selected,
    'semicharacter_checks':semi,'finite_normal_checks':cap_checks},indent=2,default=int)+'\n')
print('12 patterns on 10 rows,',semi,'semicharacter evaluations and 3 finite normal coefficients.')
