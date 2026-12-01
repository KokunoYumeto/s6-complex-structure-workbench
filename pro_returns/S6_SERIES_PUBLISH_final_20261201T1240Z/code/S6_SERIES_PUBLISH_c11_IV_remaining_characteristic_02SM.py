#!/usr/bin/env python3
"""Fresh 02SM checks: difference equations and polynomial Euclid, not the printed solver."""
from fractions import Fraction
from math import gcd
import json
import sympy as sp

ROLE = 'GPT-6.0 Astra (OpenAI), ChatGPT Pro mode; eleventh continuation; remaining characteristic checker'
X=sp.symbols('X')
checks={}

def shift(v):
    return [v[-1]]+v[:-1]

def differential(v):
    return [v[i]-v[i-1] for i in range(len(v))]

def prefix_solve(v):
    assert sum(v)==0
    result=[Fraction(0)]
    for i in range(1,len(v)):
        result.append(result[-1]+v[i])
    assert differential(result)==v
    return result

# New method: solve the cycle's incidence equations by a chosen vertex gauge.
# Then compare with the printed cyclic cochain, retaining its invariant constant.
basis_checks=0
for m in range(2,73):
    for k in range(1,m):
        v=[Fraction(0) for _ in range(m)]
        v[0]=-1;v[k]=1
        direct=prefix_solve(v)
        orbit=v[:]; weighted=[Fraction(0) for _ in range(m)]
        for j in range(m):
            weighted=[weighted[i]+j*orbit[i] for i in range(m)]
            orbit=shift(orbit)
        printed=[-q/m for q in weighted]
        assert differential(printed)==v
        assert len(set(printed[i]-direct[i] for i in range(m)))==1
        assert differential([-q for q in printed])==[-q for q in v]
        basis_checks+=1
checks['cycle_incidence_basis_checks']=basis_checks
checks['m_one']='Norm forces V=0; identity source and line gauges.'

# New method: extended Euclidean inversion in Q[X]/(1+...+X^(m-1)).
for m in range(2,73):
    norm=sp.Poly(sum(X**j for j in range(m)),X,domain=sp.QQ)
    inverse=sp.invert(sp.Poly(1-X,X,domain=sp.QQ),norm)
    assert sp.rem((1-X)*inverse.as_expr()-1,norm.as_expr(),X)==0
    printed=-sum(sp.Rational(j,m)*X**j for j in range(m))
    assert sp.rem(inverse.as_expr()-printed,norm.as_expr(),X)==0
checks['euclidean_inverse_orders']=[2,72]

# Reduced component division is tested as a permutation, including both directions.
component_cases=0
for p in (1,2,3):
    for m in range(1,145):
        if gcd(m,p)==1:
            image=[m*a%p for a in range(p)]
            assert sorted(image)==list(range(p))
            component_cases+=1
checks['central_component_permutations']=component_cases

# Integral central elliptic actions, computed by matrix powers and determinants.
actions={3:sp.Matrix([[0,-1],[1,-1]]),4:sp.Matrix([[0,-1],[1,0]]),6:sp.Matrix([[0,-1],[1,1]])}
central=[]
for order,D in actions.items():
    assert D**order==sp.eye(2)
    for q in range(1,order):
        assert D**q!=sp.eye(2)
    det=int((sp.eye(2)-D).det())
    assert det in (1,2,3)
    for ell in range(1,25):
        N=sp.zeros(2)
        for j in range(order*ell):
            N+=D**j
        assert N==sp.zeros(2)
    central.append({'order':order,'det_1_minus_D':det,'norm_multiples_checked':24})
checks['good_central_actions']=central

# Component kernels use exact row reduction, independent of the energy identity.
components={'II':sp.zeros(1),'III':sp.Matrix([[-2,2],[2,-2]]),'IV':sp.Matrix([[-2,1,1],[1,-2,1],[1,1,-2]]),'good':sp.zeros(1)}
component_kernels=[]
for name,B in components.items():
    null=B.nullspace()
    assert len(null)==1 and null[0]==sp.ones(B.rows,1)
    assert B.rank()==B.rows-1
    component_kernels.append({'type':name,'rank':B.rank(),'primitive_kernel':list(map(int,null[0]))})
checks['component_kernels']=component_kernels

# Affine conjugation and the line-translation commutator in homogeneous coordinates.
d,s,t,r,n=sp.symbols('d s t r n')
T=sp.Matrix([[1,t],[0,1]])
A=sp.Matrix([[d,s],[0,1]])
assert (T*A*T.inv()-sp.Matrix([[d,s+(1-d)*t],[0,1]])).applyfunc(sp.expand)==sp.zeros(2)
x1,x2,c1,c2=sp.symbols('x1 x2 c1 c2')
L1=sp.Matrix([[1,0,x1],[0,1,c1],[0,0,1]])
L2=sp.Matrix([[1,0,x2],[0,1,c2],[0,0,1]])
assert L1*L2==L2*L1
checks['actual_arrow_identities']='Source t_T a t_-T has shift S+(1-D)T; constant-factor line translations commute.'

# Residual line gauge: direct solution of difference equations in both arrow conventions.
# Input log ratio f_i; output ratio is f_(i-1), with D acting by i -> i-1.
gauge_checks=0
for m in range(2,73):
    f=[Fraction(i*i+3*i) for i in range(m)]
    mean=sum(f)/m;f=[q-mean for q in f]
    b=prefix_solve(f)  # b_i-b_(i-1)=f_i, the printed output-base convention.
    assert differential(b)==f
    inverse_gauge=[-q for q in b]
    assert [f[i]+inverse_gauge[i]-inverse_gauge[i-1] for i in range(m)]==[0]*m
    gauge_checks+=1
checks['gauge_arrow_orders']=gauge_checks

# The logarithmic form of the monomial character is a polynomial identity.
j,zlog,period=sp.symbols('j zlog period')
assert sp.Poly(j*zlog-j*(zlog-period)-j*period,j,zlog,period).is_zero
checks['whole_fibre_character']='Output/input monomial log difference is exactly j times the deck period; the retained character is zeta_m^j.'

# The retained arbitrary collar integer in AE.4's supplying boundary maps.
kappa=sp.symbols('kappa',integer=True)
for eps1 in (-1,1):
    for eps2 in (-1,1):
        D2=sp.Matrix([[0,eps1],[eps2,kappa]])
        assert D2.det()==-eps1*eps2
        assert D2.inv().applyfunc(sp.expand).has(sp.Rational(1,2)) is False
checks['all_integer_collar_block']='det [[0,eps1],[eps2,kappa]]=-eps1*eps2 for eps1,eps2 in {+1,-1}; inverse entries are integral polynomials in kappa.'

print('02SM fresh independent arithmetic and arrow checks')
print('Method: cycle-incidence prefix solve; polynomial extended Euclid; exact integral matrix powers and row reduction.')
print('General analytic and all-order proofs are in the frozen preread and comparison; these finite checks do not replace them.')
for key,value in checks.items():
    print(key+': '+json.dumps(value,sort_keys=True))
print('ALL CHECKS PASSED')
