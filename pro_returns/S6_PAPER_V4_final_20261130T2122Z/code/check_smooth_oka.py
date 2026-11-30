"""Exact algebra supporting the root's scoped V use review; no proof-check gate credit."""
import sympy as s
from itertools import product

Q=s.diag(1,1,1,-1);v=s.ones(4,1);R=s.eye(4)-v*(v.T*Q)
assert (v.T*Q*v)[0]==2
assert R*R==s.eye(4) and R.T*Q*R==Q and abs(R.det())==1
print('Norm-two reflection matrix:',R.tolist())
print('R squared identity, integral isometry, determinant:',R.det())
a,b=s.symbols('a b',integer=True)
e=a-b;p=a+b
assert s.expand((e+p)/2)==a and s.expand((p-e)/2)==b
print('Clutch map (a,b) -> (a-b,a+b); inverse on equal-parity pairs verified symbolically.')
L=s.Matrix([[1,-1],[1,1]])
assert L.det()==2 and L*s.Matrix([1,-1])==s.Matrix([2,0])
print('Euler/stable clutch matrix determinant 2; tangent-sphere generator maps to (2,0).')

def cross(w):
    x,y,z=w
    return s.Matrix([[0,-z,y],[z,0,-x],[-y,x,0]])

basis=[s.eye(3)[:,j] for j in range(3)]
ws=basis+[basis[0]+basis[1],basis[0]+basis[2],basis[1]+basis[2]]
As=[]
t=s.symbols('t',real=True)
for w in ws:
    q=(w.T*w)[0];K=cross(w);A=q*s.eye(3)-w*w.T+K
    As.append(A)
    expected=(1+q*t)**2+q*t*t
    assert s.expand((s.eye(3)+t*A).det()-expected)==0
    assert s.expand(expected-(q*(q+1)*(t+1/(q+1))**2+1/(q+1)))==0
    assert A*A.T==A.T*A
    print('tube direction',list(w),'q',q,'det(I+tA)',s.factor(expected),'lower square',1/(q+1))
As += [cross(w) for w in basis]
directions=s.Matrix.hstack(*(s.Matrix(list(A)) for A in As))
assert directions.det()==-16
for w in basis:assert s.expand((s.eye(3)+t*cross(w)).det()-(1+t*t))==0
print('Nine row-major directions determinant:',directions.det())
assert s.Rational(1,4)**2<s.Rational(1,3)
print('Frobenius perturbation radius 1/4 is below every proved least singular value.')

c2sq,c4,sigma=s.symbols('c2sq c4 sigma')
# Complex dimension four with c1=c3=0. Substitute known Euler 6 and
# eliminate the Todd integer using the signature identity, without sampling.
todd=(3*c2sq-c4)/720
signature=(7*(c2sq+2*c4)-4*c2sq)/45
assert s.simplify(signature.subs({c2sq:2,c4:6}))==2
assert s.simplify(todd.subs({c2sq:2,c4:6}))==0
assert 7*(3-1)==14 and 4*(3-1)==8
print('c2^2=2,c4=6 gives signature2,Todd0,p1^2=8,p2=14; connected-sum numbers agree.')
print('All exact checks passed. Scope: symbolic identities; no new independent geometric proof.')
