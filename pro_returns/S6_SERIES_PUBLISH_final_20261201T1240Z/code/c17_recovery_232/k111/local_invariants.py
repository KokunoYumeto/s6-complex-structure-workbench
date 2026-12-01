"""Exact local identities from the displayed selected-I3 auxiliary data.

This program evaluates the printed lattices and characteristic expressions.
It constructs no missing original global array. The existing upper, moving,
lower and array-map programs are rerun separately at their stated scopes.
"""
from pathlib import Path
import json
import sympy as s

checks = []


def equal(name, actual, expected):
    difference = actual - expected
    good = (difference.applyfunc(s.simplify) == s.zeros(*difference.shape)
            if isinstance(difference, s.MatrixBase)
            else s.simplify(difference) == 0)
    if not good:
        raise AssertionError((name, actual, expected))
    checks.append({"identity": name, "value": str(actual), "status": "PASS"})


r, z, t = s.symbols("r z t")
M0 = s.Matrix([[10*r+z, 8*r+z], [3*r, 6*r+z]])
S0 = s.Matrix([[3, -3], [0, 2]])
equal("zero lattice determinant", M0.det(), 36*r*r+13*r*z+z*z)
equal("zero inspection map and inverse", S0*s.Matrix([[s.Rational(1,3),s.Rational(1,2)],[0,s.Rational(1,2)]]), s.eye(2))
equal("zero symmetric multiplier", S0*M0, s.Matrix([[21*r+3*z,6*r],[6*r,12*r+2*z]]))
vertices = [(0,0),(-5*r-z,0),(-10*r-z,-3*r),(-13*r-2*z,-6*r-z),(-8*r-z,-6*r-z),(-3*r-z,-3*r-z)]
area = sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(vertices,vertices[1:]+vertices[:1]))/2
equal("zero period-cell area", area, M0.det())
equal("zero slice volume", s.integrate(36*r*r+13*r*(1-r)+(1-r)**2,(r,0,1)), s.Rational(29,2))
Mr6 = s.Matrix([[4,2],[3,6]]); Mz = s.Matrix([[1,1],[0,1]])
equal("exponent-six quotient", Mz.inv()*Mr6, s.Matrix([[1,-4],[3,6]]))
equal("exponent-six characteristic polynomial", (t*s.eye(2)-Mz.inv()*Mr6).det(), t*t-7*t+18)
equal("exponent-six discriminant", s.discriminant(t*t-7*t+18,t), -23)
equal("exponent-twelve characteristic polynomial", (t*s.eye(2)-Mz.inv()*s.Matrix([[10,8],[3,6]])).det(), (t-4)*(t-9))
M1 = s.Matrix([[3*r,0],[r,12*r+12*z]])
equal("one lattice determinant", M1.det(), 36*r*r+36*r*z)
equal("one inspection map", s.Matrix([[1,0],[-1,3]])*M1, s.diag(3*r,36*r+36*z))
Mi = s.Matrix([[23*r,11*r],[3*r,3*r+z]])
equal("infinity lattice determinant", Mi.det(), 36*r*r+23*r*z)
equal("infinity symmetric multiplier", s.diag(3,11)*Mi, s.Matrix([[69*r,33*r],[33*r,33*r+11*z]]))
equal("common period determinant", s.Matrix([[23,11],[3,3]]).det(), 36)
equal("zero/common period inverse", s.Matrix([[-5,-3],[3,2]])*s.Matrix([[-2,-3],[3,5]]), s.eye(2))
TL = s.Matrix([[1,0,10,1],[0,1,3,0],[0,0,1,0],[0,0,0,1]])
TT = s.Matrix([[1,0,8,1],[0,1,6,1],[0,0,1,0],[0,0,0,1]])
equal("zero periods commute", TL*TT, TT*TL)
for name,H,source,target in [
    ("L",TL,[1,-1,7,1],[1,-1,0,0]),
    ("T",TT,[0,1,6,1],[0,1,0,0]),
    ("L/T",TL*TT.inv(),[3,-5,15,3],[3,-5,-6,-2])]:
    equal("full period-face equation "+name,s.Matrix([target])*H,s.Matrix([source]))
    equal("period inverse "+name,H*H.inv(),s.eye(4))

# Surface Euler expansion, with formal normal Chern roots A,B and degree-two p1.
A,B,p1,eps,u,a,b = s.symbols("A B p1 eps u a b", nonzero=True)
den = (a*u+eps*A)*(b*u+eps*B)
k = s.series((-u)**3/den,eps,0,3).removeO().coeff(eps,2)
ell = s.series((-u)*(eps**2*p1+(a*u+eps*A)**2+(b*u+eps*B)**2)/den,eps,0,3).removeO().coeff(eps,2)
q = A*A/a**2+A*B/(a*b)+B*B/b**2
equal("surface cubic Euler coefficient",s.expand(k*u),-q/(a*b))
equal("surface Pontryagin Euler coefficient",s.expand(ell*u),-(p1-A*A-B*B-2*(a/b+b/a)*A*B+(a*a+b*b)*q)/(a*b))
equal("physical weights (-1,+1) cubic",s.expand((k*u).subs({a:-1,b:1})),A*A-A*B+B*B)
equal("physical weights (-1,+1) Pontryagin",s.expand((ell*u).subs({a:-1,b:1})),p1+(A+B)**2)

result={"status":"PASS","scope":"Printed symbolic lattices, exact period-face maps and surface Euler coefficients only; no reconstruction of original global arrays.","checks":len(checks),"identities":checks}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='identities'},indent=2))
