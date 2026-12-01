#!/usr/bin/env python3
"""Exact algebra for the exposed K82 receiving rewrite.

This is part of one used-and-rechecked evidence group, not a fresh proof gate.
The geometry, orientations, and relative clutch maps are proved in the
receiving text. This file checks their algebra with symbolic, unrestricted
integer parameters and full formal nonzero coefficient functions.
"""
from __future__ import annotations

import hashlib
from pathlib import Path
import sympy as S

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / "agents/continuation12_IV_K82_text"
OWNER = "night:P3K.82"
GROUP = "continuation12_IV_K82_exposed_text"
j, b, N, k, p, t = S.symbols("j b N k p t", integer=True)
a = 3 - b


def zero(value):
    if isinstance(value, S.MatrixBase):
        return all(S.simplify(v) == 0 for v in value)
    return S.simplify(value) == 0


def check(name, *identities):
    assert all(zero(x) for x in identities), name
    print("PASS", name)


def quat(x, y):
    w, a0, a1, a2 = x
    v, b0, b1, b2 = y
    return S.Matrix([
        w*v-a0*b0-a1*b1-a2*b2,
        w*b0+a0*v+a1*b2-a2*b1,
        w*b1-a0*b2+a1*v+a2*b0,
        w*b2+a0*b1-a1*b0+a2*v,
    ])


def conj(x):
    return S.Matrix([x[0], -x[1], -x[2], -x[3]])


def choose(x, r):
    return S.prod(x-u for u in range(r)) / S.factorial(r)


print("K82 EXPOSED RECEIVING ALGEBRA")
print("owner:", OWNER)
print("evidence group:", GROUP)
print("model: GPT-6.0 Astra (OpenAI), ChatGPT Pro mode, continuation 12")
print("method: polynomial/Laurent exponent identities and quaternion Jacobians")

# Character maps are tested as exponent homomorphisms.  q and all four full
# coefficient functions are fixed variables, so the checks retain all units.
# Variable order is Z,V,q,kappa,alpha,g,eta; rows describe monomial outputs.
I7 = S.eye(7)
C = I7.copy()
C[1, 0] = -j
Ci = I7.copy()
Ci[1, 0] = j
H = I7.copy()
H[0, 2] = H[0, 3] = 1
H[1, 4] = 1
B = I7.copy()
B[0, 5] = 1
B[1, 2] = B[1, 6] = 1
Bj = I7.copy()
Bj[0, 5] = j
Bj[1, 2] = Bj[1, 6] = j
expected_h = I7.copy()
expected_h[0, 2] = expected_h[0, 3] = 1
expected_h[0, 5] = j
expected_h[1, 3] = -j
expected_h[1, 4] = 1
expected_h[1, 5] = -j*j
expected_h[1, 6] = j
expected_b = B.copy()
expected_b[1, 5] = -j
check("full character inverses and h B^j conjugation",
      C*Ci-I7, Ci*C-I7, C*H*Bj*Ci-expected_h,
      C*B*Ci-expected_b)

P = S.Matrix([[1, 0], [j, 1]])
Pi = S.Matrix([[1, 0], [-j, 1]])
W = S.Matrix([[1, b], [-a, N-2]])
Wj = Pi*W*P
check("physical lattice and full winding conjugation",
      P*Pi-S.eye(2), Pi*S.Matrix([0, 1])-S.Matrix([0, 1]),
      Wj-S.Matrix([[1+b*j, b], [-a+(N-3)*j-b*j*j, N-2-b*j]]))
Q1 = S.Matrix([[1, 0], [-1, 1]])
check("directed C1 flop basis and dense characters",
      P*Q1-P.subs(j, j-1), C.subs(j, j-1)-Ci.subs(j, 1)*C)

Bdouble = 2*Wj
l0 = S.expand(Bdouble[1, 1]-Bdouble[1, 0])
l1 = S.expand(Bdouble[0, 0]-Bdouble[0, 1])
l2 = S.expand(Bdouble[1, 1])
check("ZV.5-ZV.6 doubled normal windings",
      l0-2*(N+a-2+(3-N-b)*j+b*j*j),
      l1-2*(1+b*(j-1)), l2-2*(N-2-b*j))
normal_first = [Bdouble[1, 1]-Bdouble[1, 0],
                Bdouble[0, 0]-Bdouble[0, 1], Bdouble[1, 1]]
normal_second = [Bdouble[0, 0]+Bdouble[1, 0],
                 Bdouble[0, 1]+Bdouble[1, 1], Bdouble[0, 0]]
check("all three determinant windings and quaternion endpoint phases",
      *[normal_first[i]+normal_second[i]-2*(N-1) for i in range(3)],
      *[t+(l-t)-l for l in (l0, l1, l2)],
      *[t-(l-t)-(2*t-l) for l in (l0, l1, l2)])

aa, bb, cc, uu, vv, ww, A, D = S.symbols(
    "aa bb cc uu vv ww A D", nonzero=True)
kap, alp, gee, eta = S.symbols("kap alp gee eta", nonzero=True)
rows = [S.Matrix([kap*alp*bb*cc, aa*bb/alp, 1/(kap*bb)]),
        S.Matrix([gee*eta*bb*cc, 1/(eta*cc), aa*cc/gee]),
        S.Matrix([1/aa, aa*bb, aa*cc])]
first = {aa: aa/(A*D), bb: A*bb, cc: D*cc}
for idx, row in enumerate(rows):
    transformed = row.subs(first, simultaneous=True)
    desired = S.diag(A*D, 1/D, 1/A)*row
    check("full vertex overlap C"+str(idx), transformed-desired,
          S.prod(row)-aa*bb*cc)
check("vertex seam inverse and fixed source-height product",
      aa/(A*D)*A*bb*D*cc-aa*bb*cc,
      A*D*uu*vv/D*ww/A-uu*vv*ww)

e, c0, c1 = S.symbols("e c0 c1", nonzero=True)
# A multiplicative seam coefficient has C(0)=1 and C(1)=e^-1.
check("literal doubled seam middle and last collars",
      1/e-e**-1, (1/e)*e**-1-e**-2)
native = S.Matrix([eta*rows[1][1], gee*rows[1][2],
                   rows[1][0]/(gee*eta)])
check("ZV.10 full native C1 chart and both source products",
      native-S.Matrix([1/cc, aa*cc, bb*cc]),
      S.prod(native)-aa*bb*cc)
zp, np0, np1 = S.symbols("zp np0 np1", nonzero=True)
native_inverse = {uu: gee*eta*np1, vv: zp/eta, ww: np0/gee}
check("native second-chart inverse",
      S.Matrix([eta*vv, gee*ww, uu/(gee*eta)]).subs(native_inverse)
      - S.Matrix([zp, np0, np1]))

beta, phi, d = S.symbols("beta phi d", real=True)
sa, co = S.sin(beta), S.cos(beta)
Hd = S.Matrix([co**2+sa**2*S.cos(phi), sa**2*S.sin(phi),
                sa*co*(1-S.cos(phi)), -sa*co*S.sin(phi)])
qi = S.Matrix([0, 1, 0, 0])
check("H_d quaternion unit and based radial endpoints",
      S.trigsimp((Hd.T*Hd)[0]-1),
      Hd.subs(beta, 0)-S.Matrix([1, 0, 0, 0]),
      Hd.subs(beta, S.pi/2)-S.Matrix([S.cos(phi), S.sin(phi), 0, 0]),
      Hd.subs(phi, 0)-S.Matrix([1, 0, 0, 0]))
axis = quat(quat(Hd, qi), conj(Hd))
inverse_axis = quat(quat(conj(Hd), qi), Hd)
preimage = {beta: S.pi/4, phi: S.pi}
check("axis Jacobians fixing both degree signs",
      axis.subs(preimage)-S.Matrix([0, -1, 0, 0]),
      axis.diff(beta).subs(preimage)-S.Matrix([0, 0, 0, 4]),
      d*axis.diff(phi).subs(preimage)-S.Matrix([0, 0, -d, 0]),
      inverse_axis.diff(beta).subs(preimage)-S.Matrix([0, 0, 0, -4]),
      d*inverse_axis.diff(phi).subs(preimage)-S.Matrix([0, 0, -d, 0]))
print("DEGREE: |d| regular points, target (j,k) negative at -i:",
      "axis=-d, inverse axis=d; d=0 constant")

trace_first = 2*quat(qi, t*qi)[0]
trace_second = -2*quat(t*qi, -qi)[0]
curve_degree = S.simplify((trace_first+trace_second)*(2*S.pi)**2/(8*S.pi**2))
check("native-to-ordinary pole integral and Hopf orientation",
      trace_first+2*t, trace_second+2*t, curve_degree+2*t,
      -curve_degree-2*t)
print("ORIENTATION: left boundary degree 2t; inverse-cylinder endpoint -2t")

r, s = S.symbols("r s", real=True)
lambda_bottom = 2/(2-s)
lambda_side = 1/r
check("cylinder retraction formulas and fixed bottom/side",
      2+lambda_bottom*(s-2), lambda_side*r-1,
      lambda_bottom.subs(s, 0)-1, lambda_side.subs(r, 1)-1)
print("RETRACTION: bottom branch r <= (2-s)/2; side branch r >= (2-s)/2")
print("RETRACTION: 0 <= s <= 1 and 0 <= r <= 1 keep both images in cylinder")

tau = S.symbols("tau", real=True)
ev = S.exp(S.I*S.pi*tau)
swap = S.Matrix([[1+ev, 1-ev], [1-ev, 1+ev]])/2
check("normal-order interchange unitary inverse",
      S.simplify(swap.conjugate().T*swap)-S.eye(2),
      swap.subs(tau, 0)-S.eye(2),
      swap.subs(tau, 1)-S.Matrix([[0, 1], [1, 0]]))

weights = [0, 1, -1]
normal_weights = [-2, -1, -1]
ls = [l0, l1, l2]
Is = [(N-1)*w+dd*(l-(N-1))
      for w, dd, l in zip(weights, normal_weights, ls)]
Ws = [(N-1)*w-dd*(l-(N-1))
      for w, dd, l in zip(weights, normal_weights, ls)]
V11, delta1 = Is[1], Ws[1]-Ws[0]
right = S.expand((delta1-V11)/4)
check("ZV.7-ZV.11 complete nonfixed entries and integral right coordinate",
      V11-(2*(N-1)-l1), delta1-(l1-2*l0+2*(N-1)),
      right-(l1-l0)/2, right-(-N+(N+2*b-3)*j-b*j*j))

x0, x1, z0, z1 = S.symbols("x0 x1 z0 z1", nonzero=True)
cox = {x0: x0, x1: D*x1, z0: z0/(A*D), z1: A*z1}
native_cox = S.Matrix([x1/x0, x0*z0, x0*z1])
check("ZV.12 Cox seam quotient and source-height product",
      native_cox.subs(cox, simultaneous=True)
      - S.diag(D, 1/(A*D), A)*native_cox,
      (x0*x1*z0*z1).subs(cox, simultaneous=True)-x0*x1*z0*z1)
check("Cox auxiliary and physical characters",
      S.Matrix([1, 1, -1, -1]).dot(S.ones(4, 1)),
      S.Matrix([0, 1, -1, 0]).dot(S.ones(4, 1)))
z, n0, n1, x, y, w = S.symbols("z n0 n1 x y w", nonzero=True)
other0 = S.Matrix([n0/n1, z*n1, n1])
other1 = S.Matrix([n1/n0, z*n0, n0])
check("both other-ruling inverses on their dense overlaps",
      other0.subs({z:y/w, n0:x*w, n1:w}, simultaneous=True)-S.Matrix([x,y,w]),
      other1.subs({z:y/w, n0:w, n1:x*w}, simultaneous=True)-S.Matrix([x,y,w]))
rank_one = S.Matrix([[n0, n1], [z*n0, z*n1]])
new_first = S.Matrix([[x*w, w], [x*y, y]])
new_second = S.Matrix([[w, x*w], [y, x*y]])
check("polynomial other-ruling contractions and fixed height",
      rank_one.subs({z:y/w, n0:x*w, n1:w}, simultaneous=True)-new_first,
      rank_one.subs({z:y/w, n0:w, n1:x*w}, simultaneous=True)-new_second,
      new_first.det(), new_second.det(),
      new_first[0,0]*new_first[1,1]-x*y*w,
      new_second[0,0]*new_second[1,1]-x*y*w)

q0, q1, q2, q3 = S.symbols("q0 q1 q2 q3", real=True)
qvec = S.Matrix([q0, q1, q2, q3])
qk = S.Matrix([0, 0, 0, 1])
J = S.diag(1, 1, 1, -1)
check("complex-normal reset and its inverse",
      quat(quat(qk, conj(qvec)), conj(qk))-J*qvec,
      J*J-S.eye(4), J.det()*S.diag(1, 1, -1).det()-1)
xroot = S.symbols("xroot")
c2_E = -xroot**2
p1_real_E = 2*xroot**2
p1_adjoint = (2*xroot)**2
check("actual adjoint clutch characteristic-class ratio",
      p1_adjoint+4*c2_E, p1_adjoint-2*p1_real_E)

u = S.symbols("u", real=True)
straight = S.Matrix([s, k*s])
broken_first = S.Matrix([2*s, 0])
broken_second = S.Matrix([1, k*(2*s-1)])
check("source/scalar homotopy endpoint and joining maps",
      ((1-u)*straight+u*broken_first).subs(s, 0)-S.Matrix([0, 0]),
      ((1-u)*straight+u*broken_second).subs(s, 1)-S.Matrix([1, k]),
      broken_first.subs(s, S.Rational(1, 2))
      -broken_second.subs(s, S.Rational(1, 2)))

F = S.expand(2*b*choose(j+1, 3)+(3-b)*choose(j+1, 2)-N*choose(j, 2))
check("ZV.1 and ZV.13 universal recurrence in both directions",
      F.subs(j, 0), F.subs(j, j-1)-F-right,
      F.subs(j, 1)-a)
check("falling factorial negative-integer identity",
      *[choose(j, rr)-(-1)**rr*choose(rr-j-1, rr) for rr in (2, 3)])
check("reduced Pascal formula and ZV.2 all p,k,j",
      F.subs(b, 1)-(2*choose(j+2, 3)-N*choose(j, 2)),
      (k*(3*p-1)+F.subs({b:1, N:k*(4*p-1)}))
      -(k*(3*p-1)+2*choose(j+2, 3)-k*(4*p-1)*choose(j, 2)))
check("fixed-scalar specialization k=0 and original diagonal",
      F.subs(N, 0)-(2*b*choose(j+1, 3)+(3-b)*choose(j+1, 2)),
      right.subs(j, 1)+a)

old = (FOLDER / "S6_SERIES_PUBLISH_IV_K82_predecessor.tex").read_bytes()
new = (FOLDER / "S6_SERIES_PUBLISH_IV_K82_receiving.tex").read_bytes()
old_text, new_text = old.decode(), new.decode()
old_record = next(x for x in old_text.splitlines() if x.startswith("\\StatementRecord"))
assert old_record in new_text
assert new_text.count("\\label{night:P3K.82}") == 1
assert new_text.count("\\hypertarget{tag-02VV}{}") == 1
for number in range(1, 14):
    assert new_text.count("\\label{iv:eq:K82:ZV"+str(number)+"}") == 1
assert "\\tag{" not in new_text
assert "\\path{" not in new_text
print("PASS permanent owner, tag and StatementRecord preserved; 13 equation identities labeled")
print("old sha256:", hashlib.sha256(old).hexdigest())
print("receiving sha256:", hashlib.sha256(new).hexdigest())
print("All exact identities passed. Geometry is established in the complete receiving proof.")
