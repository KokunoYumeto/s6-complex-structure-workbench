"""Exact scope endpoints and integral smooth-recognition maps read in continuation 17."""
import sympy as S
from math import gcd
A1=S.Matrix([[1,0,0,0],[6,0,1,0],[-6,-1,-1,0],[-2,1,0,1]])
A2=S.Matrix([[1,0,0,0],[0,0,-1,0],[-6,1,0,0],[3,0,1,1]])
H=S.Matrix([[1,0,0,0],[0,1,0,0],[-6,0,-1,0],[0,-1,0,-1]])
I=S.eye(4);B1=A2.inv()*A1.inv()*A2;C=B1**2
assert A1**3==A2**4==H**2==I
assert H*A2*H==A2.inv() and H*A1*H==B1
u,w,d=[I[:,j] for j in (1,2,3)]
assert C*(u+w)==-w+d
J=C*A2**2*C.inv()
assert J*w==-w and J*d==d
E=d*S.Matrix([[1,0,0,0]])
for twice_a in [-1,1]:
 R=-H+twice_a*E;Rm=A2.inv()*R;Rl=(A1*A2).inv()*R
 assert R**2==Rm**2==Rl**2==I
 assert Rl*Rm==B1 and Rm*B1*Rm==B1.inv() and Rl==C*Rm*C.inv()
assert S.Matrix([[1,1],[0,-1]]).det()==-1
print('D27 real fixed manifolds: both reflected lattice representations; C(u+w)=-w+d; return w->-w,d->d; cap meridian determinant=-1')
P=S.Matrix([[0,-2,-1,-2],[2,-1,0,-1],[0,2,1,3],[-1,0,0,0]])
T0=S.Matrix([[0,-1,-1,0],[1,-1,0,0],[0,0,1,0],[0,0,0,1]])
T1=S.Matrix([[-1,1,-1,2],[-1,0,-1,1],[1,1,2,-1],[0,0,0,1]])
assert P.det()==-1 and T0*P==P*A1 and T1*P==P*A2
print('D27 integral marking: determinant -1 and both exact monodromy intertwining maps')
l0,l1,l2,a,b=S.symbols('l0 l1 l2 a b',integer=True)
p=12*l0-4*l1-3*l2;q=a*(4*l0-l2)+4*b
assert S.Matrix([[3,-4],[-l1,4*l0-l2]]).det()==p
assert S.expand(3*q-a*p-4)==4*(a*l1+3*b-1)
print('D27 filled target: determinant p and 3q-ap=4 under oriented Bezout basis al1+3b=1')
i,j=S.symbols('i j',integer=True)
assert S.Matrix([[i,i+1,i],[j,j,j+1],[1,1,1]]).det()==1
assert S.Matrix([[i+1,i,i+1],[j,j+1,j+1],[1,1,1]]).det()==-1
n=S.symbols('n',integer=True,positive=True)
assert S.simplify(n*(n+1)/2+n*(n-1)/2)==n*n
print('D26 local plumbing: two universal triangle determinants +1,-1; triangle count n^2 for n>=1; n=1 retains one chart')
for nn in range(2,101):
 for mm in range(2,202):
  if mm%nn in {1,nn-1}:
   assert gcd(nn,mm)==1 and mm*mm-1>0
print('D26 division-height scope: gcd(n,m)=1 for m=+/-1 modulo n and m^2-1>0 for m>=2; endpoint m=1 is zero denominator')
print('PASS; arithmetic finite range is a cross-check of the read congruence proof, not a proof of the unbounded statement')
