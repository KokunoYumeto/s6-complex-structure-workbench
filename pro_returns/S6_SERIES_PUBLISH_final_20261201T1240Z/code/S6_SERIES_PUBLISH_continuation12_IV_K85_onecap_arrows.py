"""Exposed exact algebra for the K85 one-cap convention comparison.

This checks the displayed maps. It gives no independent or whole-theorem credit.
Run from the checkpoint root, with no arguments.
"""
from pathlib import Path
import hashlib
import sympy as S

n, eps, m, d, s, v, th, D = S.symbols("n eps m d s v theta D")
checks = []


def equal(name, left, right):
    difference = left - right
    entries = list(difference) if isinstance(difference, S.MatrixBase) else [difference]
    assert all(S.simplify(x) == 0 for x in entries), (name, difference)
    checks.append(name)


K = D + s + 2*m*v
L = K-s
origin = -n*s*D/(2*m)-n*s*s/(4*m)-n*s*v
sigma = n*v*D+n*m*v*(v-1)
F = sigma-origin
P = n*th*K+n*m*th*(th-1)
equal("full ordinary-to-cusp cut difference", F.subs(v, v+th)-F, P)
equal("ordinary-origin endpoint", origin.subs(v, v+1)-origin, -n*s)
equal("cusp-origin endpoint", sigma.subs(v, v+1)-sigma, n*L)
bounded = n*th*s-P
equal("entire bounded forward path", bounded, -n*th*L-n*m*th*(th-1))
equal("bounded path as inverse origin change", bounded, sigma-sigma.subs(v, v+th))
equal("terminal representative q^n B^-n", bounded.subs(th, 1), n*s-n*K)
equal("inverse complete path", bounded+(P-n*th*s), 0)
j = S.symbols("j", integer=True)
equal("branch gauge cancels for the full interval", bounded.subs(s, s+j), bounded)
equal("clockwise sign dictionary", bounded.subs(n, -eps),
      eps*th*L+eps*m*th*(th-1))

F3 = S.Matrix([[1,-1,0],[3,-2,0],[1,-1,1]])
A = S.diag(F3, 1)
ell = S.Matrix([0,0,d,eps])
equal("complete invariant affine vector", A*ell, ell)
equal("good root order three", A**3, S.eye(4))
z = S.Matrix(S.symbols("z0:4"))
minus = A*z+ell/m
plus = A.inv()*z-ell/m
equal("inverse positive/clockwise affine maps", A*plus+ell/m, z)
equal("reciprocal affine composition", A.inv()*minus-ell/m, z)

x, y, g, beta = S.symbols("x y g beta")
point = S.Matrix([[2,-3],[1,-1]])
equal("point-coordinate inverse", point*S.Matrix([[-1,3],[-1,2]]), S.eye(2))
for sign in (-1, 1):
    mixed = S.Matrix([[2,-3*sign],[sign,-1]])
    inverse = S.Matrix([[-1,3*sign],[-sign,2]])
    equal(f"mixed inverse sign {sign}", mixed*inverse, S.eye(2))
    equal(f"positive boundary determinant sign {sign}", mixed.det(), 1)
    equal(f"old K34 matrix at n=-epsilon sign {sign}",
          S.Matrix([[2,3*n],[-n,-1]]).subs(n, -sign), mixed)

a, b, Z, Ac, Bc = S.symbols("a b Z A_c B_c", nonzero=True)
forward = S.Matrix([a*Z, Ac/b, b*Bc/a])
equal("Cox full product preserved", S.prod(forward), Z*Ac*Bc)
equal("Cox reciprocal map", S.Matrix([forward[0]/a,b*forward[1],a*forward[2]/b]),
      S.Matrix([Z,Ac,Bc]))
eta_m, tau = S.symbols("eta_m tau")
zeta_m = -(tau-1)*eta_m
tb = tau/(tau-1)
equal("whole cyclic source-page map", tb*zeta_m/(zeta_m-1),
      tau*eta_m/((tau-1)*eta_m+1))
cap = S.Matrix([[2,1],[1,0]])
equal("cap marking and inverse", cap*S.Matrix([[0,1],[1,-2]]), S.eye(2))
equal("cap H and source u images", cap, S.Matrix.hstack(S.Matrix([2,1]),S.Matrix([1,0])))

print("K85 one-cap arrow comparison: EXPOSED EXACT ALGEBRA")
for number, name in enumerate(checks, 1):
    print(f"PASS {number:02d} {name}")
print(f"PASS TOTAL {len(checks)} exact identities")
print("Scope: displayed source/root/line/cut/orientation maps only.")
print("No independent, global graph, or characteristic-pair credit.")
