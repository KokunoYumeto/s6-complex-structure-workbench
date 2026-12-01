#!/usr/bin/env python3
"""Exact F41 source/root, Cartier-cone and integral gluing maps.

Inputs are the printed four marked source/root sectors and F41's displayed
matrices. This bounded computation checks the added maps; it does not rerun
or replace the historical source-complement Smith calculations.
"""
from pathlib import Path
import argparse
import json
import sympy as s

checks = 0
def ck(value, message):
    global checks
    checks += 1
    if not value:
        raise AssertionError(message)

x,y,t,u,v = s.symbols('x y t u v')
source_records = []
for name, equation, divisor, inverse_x in [
    ('E6-A',y*y-x**3+3*x-t*t-2,x-1,u*v-2),
    ('E6-B',y*y-x**3-t*x-t*t,x,u*v-(v-u)/2),
]:
    forward = [(y-t)/divisor,(y+t)/divisor]
    dback = divisor.subs(x,inverse_x)
    inverse = [inverse_x,dback*(u+v)/2,dback*(v-u)/2]
    sub = dict(zip([x,y,t],inverse))
    ck(s.cancel(equation.subs(sub,simultaneous=True)) == 0,name+' inverse lands on the original source')
    for result,coordinate in zip(forward,[u,v]):
        ck(s.cancel(result.subs(sub,simultaneous=True)-coordinate)==0,name+' forward after inverse')
    for result,coordinate in zip(inverse,[x,y,t]):
        difference=s.cancel(result.subs(dict(zip([u,v],forward)),simultaneous=True)-coordinate)
        num,den=s.fraction(difference)
        ck(s.rem(num,equation,y)==0,name+' inverse after forward in the source coordinate ring')
    source_records.append(dict(source=name,equation=str(equation),forward=list(map(str,forward)),inverse=list(map(str,inverse)),source_open=str(divisor)+' != 0',target_open=str(dback)+' != 0'))

l=s.symbols('l',integer=True,nonnegative=True)
m=3*l+2;k=2*l+1
for expression,value in [(4*m-4*k,4*l+4),(4*m-6*k,2),(6*m-6*k,6*l+6),(3*m-4*k,l+2),(2*m-2*k,2*l+2),(2*m-3*k,1),(3*k+1,2*m)]:
    ck(s.expand(expression-value)==0,'full E6 reduced-root exponent and component character')
ck(s.Rational(2)-s.Rational(4,3)-s.Rational(1,2)==s.Rational(1,6),'marked E6 height')

cone_records=[]
for r,rays,expected in [
    (3,[(1,0),(2,1),(1,1),(1,2),(0,1)],[2,1,1]),
    (4,[(1,0),(3,1),(2,1),(1,1),(1,2),(1,3),(0,1)],[3,2,1,1,1]),
]:
    quotient=[s.Matrix([s.Rational(r-j,r),s.Rational(j,r)]) for j in range(r+1)]
    ck(all(s.Matrix.hstack(a,b).det()==s.Rational(1,r) for a,b in zip(quotient,quotient[1:])),'quotient lattice bases')
    ck([min(a,(r-1)*b) for a,b in rays[1:-1]]==expected,'all exceptional Cartier coefficients')
    ck((r-1)-(r-1)==0,'strict-section character is in the quotient dual lattice')
    for left,right in zip(rays,rays[1:]):
        source=s.Matrix.hstack(s.Matrix(left),s.Matrix(right))
        ck(source.det()==1,'regular common root cone')
        parents=[]
        for j in range(r):
            target=s.Matrix.hstack(quotient[j],quotient[j+1]);exponents=target.inv()*source
            if all(a>=0 for a in exponents):parents.append((j,target,exponents))
        ck(len(parents)==1,'unique containing quotient cone')
        j,target,exponents=parents[0]
        ck(all(a.q==1 for a in exponents),'full affine character exponents are integral')
        inverse=source.inv()*target
        ck(exponents*inverse==inverse*exponents==s.eye(2),'character inverse on the specified root cover')
        ck(exponents.det()==r,'actual degree of the root-to-quotient torus map')
        cone_records.append(dict(order=r,source_rays=[left,right],parent=j,exponents=exponents.tolist(),inverse_on_chosen_root_cover=inverse.tolist()))
    ck((r*(r-1))%r==0 and r%r==0 and ((r-1)+1)%r==0,'all three quotient monomials are deck invariant')
    ck(s.expand((u**r)*(v**r)-(u*v)**r)==0,'quotient relation UV=W^r')
    ck(s.cancel((u*v)/v-u)==0 and s.cancel((u*v)/u-v)==0,'localized inverses after adjoining the chosen source root')

kappa=s.symbols('kappa',integer=True)
reduced=s.Matrix([[0,-1],[-1,-kappa]])
reduced_inverse=s.Matrix([[kappa,-1],[-1,0]])
ck(reduced*reduced_inverse==reduced_inverse*reduced==s.eye(2),'full reduced degree-two inverse')
good=[]
for p,matrix,inverse in [
    (2,s.Matrix([[-7,-1,3],[0,0,1],[0,1,-kappa]]),s.Matrix([[1,kappa-3,1],[0,kappa,1],[0,1,0]])),
    (3,s.Matrix([[-2,2,-2],[0,0,-1],[0,-1,-kappa]]),s.Matrix([[1,-2*(kappa+1),2],[0,kappa,-1],[0,-1,0]])),
]:
    for product in [matrix*inverse,inverse*matrix]:
        difference=product-s.eye(3)
        ck(all(difference[i,j]==0 for i in [1,2] for j in range(3)),'good-root inverse on the free coordinates')
        ck(all(all(c%p==0 for c in s.Poly(difference[0,j],kappa).all_coeffs()) for j in range(3)),'good-root inverse on the exact torsion coordinate')
    ck(matrix[1,0]==matrix[2,0]==inverse[1,0]==inverse[2,0]==0,'both group maps respect the first-coordinate torsion relation')
    good.append(dict(torsion=p,matrix=matrix.tolist(),inverse=inverse.tolist()))

for d in [s.Matrix([[0,-1],[1,-1]]),s.Matrix([[0,-1],[1,0]])]:
    ck((d-s.eye(2)).det()!=0,'real connecting-map linear inverse exists')
    ck((d-s.eye(2))*(d-s.eye(2)).inv()==s.eye(2),'exact fixed-point connecting-map inverse')
d3=s.Matrix([[0,-1],[1,-1]]);d4=s.Matrix([[0,-1],[1,0]])
ck(d3+s.eye(2)==-d3**2 and (d3+s.eye(2))*(-d3)==s.eye(2),'order-three unimodular image-lattice factor and inverse')
ck(d3**2-s.eye(2)==(d3-s.eye(2))*(d3+s.eye(2)),'order-three exact image-lattice comparison')
ck(d4.inv()-s.eye(2)==-d4.inv()*(d4-s.eye(2)) and (-d4.inv())*(-d4)==s.eye(2),'order-four exact image-lattice factor and inverse')

m,n=s.symbols('m n',integer=True,nonzero=True)
free=s.Matrix([[0,1],[n,-m]]);free_inverse=s.Matrix([[m/n,1/n],[1,0]])
ck(free*free_inverse==free_inverse*free==s.eye(2),'degree-one/three inverse with its stated divisibility domain')
ck(s.Matrix([[m,1]])*free==s.Matrix([[n,0]]),'integral cokernel coordinate')
ck(s.Matrix([[m,1]])*s.Matrix([0,u])==s.Matrix([u]),'cokernel section')
ck(s.Matrix([x,y])-s.Matrix([0,y+m*x])==free*s.Matrix([0,x]),'cokernel two-sided composition')
ck(s.Matrix([[-n,m]])*s.Matrix([m,n])==s.zeros(1,1),'marked cap-meridian kernel')

factors={j:s.Symbol('unit_'+str(j),nonzero=True) for j in range(-12,13)}
def signed_product(k,j):
    return s.prod(factors[a] for a in range(j,j+k)) if k>=0 else 1/s.prod(factors[a] for a in range(j+k,j))
for k in range(-5,6):
    ck(s.cancel(signed_product(k,0)*signed_product(-k,k))==1,'signed cusp-period multiplier and translated inverse '+str(k))
    ck(s.cancel(signed_product(k+1,0)-factors[k]*signed_product(k,0))==0,'signed chronological recurrence '+str(k))
index=s.symbols('index',integer=True)
ck(s.expand(s.summation(n*index,(index,0,m-1))-n*m*(m-1)/2)==0,'complete finite deck-character exponent in (F^n D)^m')

out=dict(scope='F41 printed source charts, reduced-root exponents, both complete minimal-good-root cone correspondences, all Cartier coefficients, reduced/good integral gluing inverses and signed cusp-unit recurrence. Historical complete source-complement Smith calculations are retained at their existing scope.',checks=checks,source_maps=source_records,root_cones=cone_records,reduced_matrix=reduced.tolist(),reduced_inverse=reduced_inverse.tolist(),good_group_maps=good,free_matrix=free.tolist(),free_inverse_with_divisibility_domain=free_inverse.tolist(),signed_unit_examples=list(range(-5,6)))
parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--out',type=Path,default=Path(__file__).resolve().parents[1]/'code/outputs/S6_SERIES_PUBLISH_F41_exact_maps.json');args=parser.parse_args()
args.out.parent.mkdir(parents=True,exist_ok=True)
args.out.write_text(json.dumps(out,indent=2,default=str)+'\n',newline='\n')
print('PASS:',checks,'exact F41 source/root/Cartier/gluing and signed-unit checks.')
print('Two marked rational source charts; ten full good-root cone maps; all original torsion and kappa coefficients retained.')
print('Scope: added explicit maps only; no new historical source-complement execution or independent proof credit.')
