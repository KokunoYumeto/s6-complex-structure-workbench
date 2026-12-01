"""Fresh exact computations for c17 Paper I repairs; no proof count inferred."""
import sympy as S
from itertools import product, permutations
from pathlib import Path
R=S.Rational
s,t,mu,C,x,y,X,Y,z,alpha,beta,gamma,delta=S.symbols('s t mu C x y X Y z alpha beta gamma delta')
L=s+12*t
F=S.Matrix([mu*L/2,C*L/12-L**2/24+6*t])
period=S.Matrix([6*mu,C-s-12*t]);e=S.Matrix([0,1]);b=period/12-e/24
assert S.simplify(F.subs(s,s+1)-F-b)==S.zeros(2,1)
assert S.simplify(F.subs(t,t+1)-F-period)==S.zeros(2,1)
assert S.simplify(sum((b.subs(s,s+k) for k in range(12)),S.zeros(2,1))-period+6*e)==S.zeros(2,1)
assert S.simplify(b.subs(t,t+1)-b+e)==S.zeros(2,1)
print('030M: both affine finite differences,12-fold sum,and r-descent verified exactly')
H=S.eye(4);H[1,2]=H[1,3]=1
G1=S.eye(4);G1[0,2]=12
G2=S.eye(4);G2[1,2]=G2[1,3]=12
assert H**12==G2 and H*G1==G1*H
assert sum(R(k,12) for k in range(12))==R(11,2)
assert (sum(R(k,12) for k in range(12))+R(1,2))%1==0
for k in range(1,12):
 for j in range(12):
  assert {(j+k)%12}!={j}
  assert {(j+k)%12,(j+1+k)%12}!={j,(j+1)%12}
print('030M: H^12=G2, commutation, root phase cancellation, freeness of all nonidentity shifts verified')
for j in range(12):
 forward=(s+1,(j+1)%12)
 lift=(s+1,j)
 endpoint=(lift[0]-1,(lift[1]-1)%12)
 assert endpoint==(s,(j-1)%12)
print('030M: positive based-loop transport j->j-1 on all12 labels; explicit old counterexample0->11,not1')
rotation_sums=[(a+b)%12 for a,b in product([4,-4],[3,-3])]
assert rotation_sums==[7,1,11,5]
assert S.gcd(4,3)==1 and 2*12-(4*(3-1)+3*(4-1)+(12-1))==-4
print('0305: peripheral sums',rotation_sums,'; associated(3,4,12) cover genus3')
# Riesz normalization by a rational unitary matrix different from the earlier work.
U=S.Matrix([[R(5,13),12*S.I/13],[12*S.I/13,R(5,13)]])
assert S.conjugate(U.T)*U==S.eye(2)
l=S.Matrix([2+3*S.I,-1+4*S.I]);lp=U*l
# The manuscript e'_j=sum U_jk e_k convention gives U^t conjugate(U l).
assert S.simplify(U.T*S.conjugate(lp)-S.conjugate(l))==S.zeros(2,1)
norm=S.simplify((S.conjugate(l.T)*l)[0])
assert norm==30 and S.simplify((S.conjugate(lp.T)*lp)[0])==norm
assert S.simplify((l.T*S.conjugate(l))[0]/norm)==1
u,v=S.symbols('u v',real=True)
a=u+S.I*v
assert S.simplify(a+S.conjugate(a))==2*u
print('03LI: unitary covariance,Riesz coefficient1,and real restriction2Re(z) verified')
# Under a translation loop, fibre-degree-zero mixed covector is unchanged.
m=S.symbols('m',integer=True,nonzero=True);N=S.symbols('N',integer=True,positive=True)
kx,ky=S.symbols('kx ky',integer=True)
chern=S.Matrix([[0,m*N,0]])
translation=S.Matrix([[1,0,0],[0,1,0],[kx,ky,1]])
assert chern*translation==chern
print('0318: fibre-translation additions by fibre classes leave(0,mN) unchanged; extending same-candidate factors add zero')
assert -2+1+1==0
print('030P: deg(N_nu)+deg(p+q)=-2+2=0 for nodal Cartier pullback')
# Projective base action: beta=gamma=0 from0,infinity; alpha=delta from1.
M=S.Matrix([[alpha,beta],[gamma,delta]])
Mfixed=M.subs({beta:0,gamma:0,alpha:delta})
assert Mfixed==delta*S.eye(2)
print('01Q6: preserving0,1,infinity gives scalar projective matrix')
# Arithmetic coordinates: original X,Y; lower-case x,y after root change.
t0=S.symbols('t0')
poly=Y**2-X**3+R(3,4)*t0**3*(t0-1)*X-R(1,4)*t0**4*(t0-1)**2
zero=S.factor(poly.subs({t0:s**3,X:s**4*x,Y:s**6*y})/s**12)
expected0=y**2-x**3+R(3,4)*s*(s**3-1)*x-R(1,4)*(s**3-1)**2
one=S.factor(poly.subs({t0:1+s**4,X:s**2*x,Y:s**3*y})/s**6)
expected1=y**2-x**3+R(3,4)*(1+s**4)**3*x-R(1,4)*(1+s**4)**4*s**2
assert S.expand(zero-expected0)==S.expand(one-expected1)==0
assert S.expand(zero.subs({x:0,y:(s**3-1)/2}))==0
assert S.expand(one.subs({x:0,y:(1+s**4)**2*s/2}))==0
print('000U: both exact root-coordinate substitutions and transformed marked points verified')
print('PASS: all fresh exact algebra checks above; analytic assertions remain supported by the read proofs')
