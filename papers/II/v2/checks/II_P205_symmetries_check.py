"""Volume II, Section 15.9 (tags E051-E056): the check of the symmetries and conductor periods of Example P205 against the
data printed in its proof (S6_DROPBOX SN-0001). Claude Opus 5.5 (Anthropic) at effort max, 11 Dec 2026, written without
reading Codex's programs. Needs sympy. usage: python -I -B II_P205_symmetries_check.py  (every line should begin with ok)"""
import itertools
import random
import sys

import sympy as sp

sys.stdout.reconfigure(encoding="utf-8")
M = sp.Matrix
A = [M([[1, 0, 0, 0], [0, -1, 2, 0], [0, 0, -1, 0], [0, 1, 0, 1]]),
     M([[-1, 0, 0, 0], [0, 1, 0, 0], [2, 0, -1, 0], [0, 0, 1, 1]]),
     M([[-1, 0, 0, 0], [0, -1, -2, 0], [-2, 0, 1, 0], [2, 1, 1, 1]])]
C = [M([[0, -1, 0, 0], [-1, 0, -2, -1], [0, 0, 0, 1], [0, 0, 1, 0]]),
     M([[0, 0, 0, 1], [0, -1, 0, 0], [-1, 0, -2, -1], [0, 0, 1, 0]]),
     M([[0, 0, 0, 1], [1, -1, 2, -2], [0, 1, 0, 1], [0, 0, -1, 0]])]
Aloc = M([[1, 0, 0, 0], [0, 1, 0, 0], [-1, 0, -1, -1], [0, 0, 0, -1]])
I4 = sp.eye(4)
ok = lambda cond, msg: print(("ok   " if cond else "FAIL ") + msg) or cond
m2 = lambda X: X.applyfunc(lambda e: e % 2)

# --- printed data -----------------------------------------------------------------------------------------------------------
ok(A[0] * A[1] * A[2] == I4 and all(a.det() == 1 for a in A), "A1 A2 A3 = I, det 1")
ok(all(A[i] * C[i] == C[i] * Aloc and C[i].det() == 1 for i in range(3)), "A_i C_i = C_i A_loc, det C_i = 1")
alpha = M([[1, 1, 1, 2]])
lam = [I4.col(j) for j in range(4)]
ok(all(alpha * a == alpha and a * lam[3] == lam[3] for a in A), "alpha=(1,1,1,2) and lambda_4 fixed by every A_i")

# --- claim 1: delta_i = A_i - I mod 2 --------------------------------------------------------------------------------------
x = [I4.row(j) for j in range(4)]
delta = [m2(a - I4) for a in A]
ok(delta == [lam[3] * x[1], lam[3] * x[2], m2(lam[3] * (x[1] + x[2]))], "delta_i = l4 x2, l4 x3, l4 (x2+x3)")
red = [m2(a) for a in A]
ok(all(m2(r * r) == I4 for r in red) and m2(red[0] * red[1]) == red[2] and m2(red[0] * red[1]) == m2(red[1] * red[0]),
   "reductions mod 2: three commuting involutions, product of two is the third (Klein four-group)")
H = [v for v in (M(t) for t in itertools.product((0, 1), repeat=4)) if (alpha * v)[0] % 2 == 0]
ok(len(H) == 8, "H = ker(alpha mod 2) has 8 elements")
six = [v for v in H if any(v) and v != lam[3]]
pairs = {}
for v in six:
    pairs.setdefault((v[1], v[2]), []).append(v)
ok(sorted(pairs) == [(0, 1), (1, 0), (1, 1)] and all(len(p) == 2 for p in pairs.values()), "six vectors in three pairs {v, v+l4}")
order = [(0, 1), (1, 0), (1, 1)]  # the pair fixed pointwise by the i-th meridian
for i in range(3):
    for j, key in enumerate(order):
        imgs = [m2(red[i] * v) for v in pairs[key]]
        ok(imgs == (pairs[key] if i == j else pairs[key][::-1]), "meridian %d %s pair %s" % (i + 1, "fixes" if i == j else "swaps", key))
z = sp.symbols("z")
deck = [lambda w: -w, lambda w: -1 / w, lambda w: 1 / w]
ram = {"inf": [sp.oo, sp.Integer(0)], "0": [sp.I, -sp.I], "1": [sp.Integer(1), sp.Integer(-1)]}  # the fibres of t=(z+1/z)^2/4 over oo, 0, 1
t = (z + 1 / z) ** 2 / 4
ok(sp.simplify(t.subs(z, sp.I)) == 0 and t.subs(z, 1) == 1 and sp.limit(t, z, 0) == sp.oo, "ramification fibres over oo,0,1")
for i, g in enumerate(deck):
    for j, key in enumerate(["inf", "0", "1"]):
        p, q = ram[key]
        gp = sp.oo if (p == 0 and i in (1, 2)) else (0 if p == sp.oo and i in (1, 2) else (sp.oo if p == sp.oo else sp.simplify(g(p))))
        fixed = (gp == p)
        ok(fixed == (i == j), "g_%d %s the pair over %s" % (i + 1, "fixes" if i == j else "swaps", key))

# --- claim 2: eta_i = (A_i^2 - I)/2 mod 2 ------------------------------------------------------------------------------------
sq = [a * a - I4 for a in A]
ok(all(e % 2 == 0 for s in sq for e in s), "A_i^2 - I is even")
eta = [m2(s / 2) for s in sq]
ok(eta == [lam[3] * x[2], lam[3] * x[0], lam[3] * x[0]], "eta_1 = l4 x3 = delta_2, eta_2 = eta_3 = l4 x1")
ok(all(m2(lam[3] * x[0] * v) == m2(lam[3] * (x[1] + x[2]) * v) for v in H), "on H, l4 x1 = l4 (x2+x3) = delta_3")
inv = [a.inv() for a in A]
ok(all(m2((b * b - I4) / 2) == e for b, e in zip(inv, eta)) and all(m2(b - I4) == d for b, d in zip(inv, delta)),
   "inverse meridians give the same delta and eta")
random.seed(1)
gens = A + inv
good = True
for _ in range(300):
    w = I4
    for _ in range(random.randint(1, 8)):
        w = w * random.choice(gens)
    for i in range(3):
        c = w * A[i] * w.inv()
        good &= (m2(c - I4) == delta[i]) and (m2((c * c - I4) / 2) == eta[i])
ok(good, "delta_i and eta_i unchanged under conjugation by 300 random monodromy words")
# claim 2c: which permutations of the exceptional values survive conjugation in GL_4(F_2)
GL = []
for rows in itertools.product(range(1, 16), repeat=4):
    g = M([[(r >> (3 - k)) & 1 for k in range(4)] for r in rows])
    if g.det() % 2 == 1:
        GL.append(g)
ok(len(GL) == 20160, "|GL_4(F_2)| = 20160")
GLinv = [m2(g.inv_mod(2)) for g in GL]
surv_d, surv_de = set(), set()
for g, gi in zip(GL, GLinv):
    cd = [m2(g * d * gi) for d in delta]
    perm = tuple(delta.index(c) if c in delta else None for c in cd)
    if None in perm:
        continue
    surv_d.add(perm)
    if all(m2(g * eta[i] * gi) == eta[perm[i]] for i in range(3)):
        surv_de.add(perm)
ok(len(surv_d) == 6, "mod 2: all six permutations of the deltas are realized in GL_4(F_2): %s" % sorted(surv_d))
ok(surv_de == {(0, 1, 2)}, "mod 4 data (delta and eta together): only the identity survives: %s" % sorted(surv_de))

# --- claim 3: the half-period lambda_1/2 in the local markings -------------------------------------------------------------
loc = [C[i].inv() * lam[0] for i in range(3)]
ok([list(v) for v in loc] == [[0, -1, 0, 0], [-1, 0, 0, 1], [1, -1, 0, 1]], "C_i^{-1} lambda_1 = -b, -a+d, a-b+d (last coordinate 0,1,1)")
ok(all(m2(a * lam[0] - lam[0]) == sp.zeros(4, 1) for a in A), "lambda_1 is fixed by every A_i mod 2 (a flat point of order two)")
ok(all(m2(Aloc * v - v) == sp.zeros(4, 1) for v in loc), "and locally: A_loc fixes each local vector mod 2")
fixed2 = [v for v in (M(t) for t in itertools.product((0, 1), repeat=4)) if all(m2(r * v) == v for r in red)]
ok(sorted(tuple(v) for v in fixed2) == [(0, 0, 0, 0), (0, 0, 0, 1), (1, 0, 0, 0), (1, 0, 0, 1)],
   "the flat points of order two are 0, l1/2, l4/2, (l1+l4)/2")
ok([(C[i].inv() * lam[3])[3] for i in range(3)] == [0, 0, 0], "l4 has last local coordinate 0 at all three values")

# --- claims 4 and 5: the conductor periods --------------------------------------------------------------------------------
eps = sp.symbols("epsilon", positive=True)
Pm = M([[1, 1, 1, 2], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0]]) / 2    # columns (e0+e1)/2, (e0+e2)/2, (e0+e3)/2, e0
D = sp.diag(1, 1, eps ** 2 / 4, eps / 2)
e = [I4.col(j) for j in range(4)]
real = [D * Pm * C[i] for i in range(3)]
pb = [(sp.simplify(2 * r.col(0) - r.col(2)), sp.simplify(r.col(1)), sp.simplify(r.col(2))) for r in real]
ok(pb[0] == (-e[0], -(e[0] + e[1]) / 2, -eps ** 2 * e[2] / 4), "at oo: p=-e0, b=-(e0+e1)/2, c=-eps^2 e2/4")
ok(pb[1] == (-e[0], -e[0] / 2 - eps ** 2 * e[2] / 8, -eps * e[3] / 2), "at 0: p=-e0, b=-e0/2-eps^2 e2/8, c=-eps e3/2")
ok(pb[2] == (e[0], -eps ** 2 * e[2] / 8 + eps * e[3] / 4, eps ** 2 * e[2] / 4), "at 1: p=e0, b=-eps^2 e2/8+eps e3/4, c=eps^2 e2/4")
B = [M([[1, 0, 0], [0, -1, eps], [0, 0, -1]]), M([[-1, 0, 0], [0, 1, 0], [eps, 0, -1]]), M([[-1, 0, 0], [0, -1, -eps], [-eps, 0, 1]])]
ok(sp.simplify(B[0] * B[1] * B[2]) == sp.eye(3), "B1 B2 B3 = I")
E = lambda i, j: sp.Matrix(3, 3, lambda r, c: 1 if (r, c) == (i - 1, j - 1) else 0)
N = [-2 * eps * E(2, 3), -2 * eps * E(3, 1), eps ** 2 * E(2, 1)]
ok(all(sp.simplify(b * b - sp.eye(3) - n) == sp.zeros(3, 3) and n * n == sp.zeros(3, 3) for b, n in zip(B, N)),
   "B_i^2 = exp(N_i) with the printed N_i")
ok(sp.simplify(N[0] * N[1] - N[1] * N[0] - 4 * N[2]) == sp.zeros(3, 3) and all(
    sp.simplify(n * N[2] - N[2] * n) == sp.zeros(3, 3) for n in N[:2]), "[N1,N2] = 4 N3 and N3 central")
fin = [sp.diag(1, b) * sp.diag(1, (sp.eye(3) - n / 2)) for b, n in zip(B, N)]   # exp(-N/2) = I - N/2 (N^2 = 0)
h = [e[1], e[2], e[3] - eps * e[2] / 2]
cdir = [e[2], e[3], e[2]]
ok(all(sp.simplify(f * f) == I4 for f in fin), "the finite parts diag(1,B_i)exp(-N_i/2) are involutions")
ok(all(sp.simplify(f * v - v) == sp.zeros(4, 1) for f, v in zip(fin, h)) and all(
    sp.simplify(f * e[0] - e[0]) == sp.zeros(4, 1) for f in fin), "e0 and h_i are in the +1 eigenspace of the i-th finite part")
ok(all(sp.simplify(f * v + v) == sp.zeros(4, 1) for f, v in zip(fin, cdir)), "the c-direction is in the -1 eigenspace")
zeta = sp.symbols("zeta")
Ptw = lambda q: M([[1, sp.I, -q, sp.I * q], [q, -sp.I * q, 1, sp.I]])
frames = [M([[0, 0, -1, sp.I], [1, -sp.I, 0, 0]]), Ptw(sp.I), Ptw(-1)]
ok(all(sp.simplify(fr.col(i + 1) + sp.I * fr.col(0)) == sp.zeros(2, 1) for i, fr in enumerate(frames)),
   "in each marked frame the column of sigma_i is -i times the column of e0*: so R(h_i) = -i * u_i/u_0 exactly")
# general admissible frame: columns scaled by units u0..u3; c' pairs only with the two characters nontrivial on g_i
u = sp.symbols("u0:4")
s = sp.symbols("s0:4")   # unknown values sigma_j(c') for j != i
taus = []
for i, fr in enumerate(frames):
    pairing = lambda v: M([e0 for e0 in (v[0],)] + [0, 0, 0])  # placeholder (not used)
    # values of (e0*, sigma_1, sigma_2, sigma_3) on e0, h_i, c' at the marked point
    vals = {"e0": [1, 0, 0, 0], "h": [0] * 4, "c": [0] + [s[j + 1] if j != i else 0 for j in range(3)]}
    vals["h"][i + 1] = 1
    col = lambda key: M([sum(fr[r, k] * u[k] * vals[key][k] for k in range(4)) for r in range(2)])
    R = lambda key: sp.simplify(M.hstack(col(key), col("c")).det() / M.hstack(col("e0"), col("c")).det())
    taus.append(R("h"))
ok([sp.simplify(tv - (-sp.I * u[i + 1] / u[0])) for i, tv in enumerate(taus)] == [0, 0, 0],
   "R_i(h_i) = -i u_i/u_0 for every admissible frame, whatever sigma_j(c')")
k1, k2, k3 = [-sp.I * u[i + 1] / u[0] for i in range(3)]          # R(e1) at oo, R(e2) at 0, R(e3) at 1 (R(c')=0 there)
tau_inf = sp.simplify((-(1 + k1) / 2) / (-1))
tau_0 = sp.simplify((-sp.Rational(1, 2) - eps ** 2 * k2 / 8) / (-1))
tau_1 = sp.simplify((eps * k3 / 4) / 1)
ok(sp.simplify(tau_inf.subs(u[1], u[0]) - (1 - sp.I) / 2) == 0 and sp.simplify(tau_0.subs(u[2], u[0]) - (sp.Rational(1, 2) - sp.I * eps ** 2 / 8)) == 0
   and sp.simplify(tau_1.subs(u[3], u[0]) - (-sp.I * eps / 4)) == 0, "with u_j = u_0: tau = (1-i)/2, 1/2 - i eps^2/8, -i eps/4 exactly")
print("   general frame: tau_oo =", tau_inf, "; tau_0 =", tau_0, "; tau_1 =", tau_1)
# rectangular isogeny criterion, and the table of claim 5
a, b, c, d = sp.symbols("a b c d", real=True)
U, V = sp.symbols("U V", positive=True)
sol = sp.solve(sp.expand(sp.I * V * (c * sp.I * U + d) - (a * sp.I * U + b)), [a, b], dict=True)
ok(sol == [{a: d * V / U, b: -c * U * V}], "iV = (a iU + b)/(c iU + d)  <=>  a = dV/U, b = -cUV")
per = {"oo": 2, "0": eps ** 2 / 2, "1": eps}
for (p1, p2), need in ((("oo", "0"), eps ** 2), (("oo", "1"), eps), (("0", "1"), eps ** 3)):
    r1, r2 = sp.simplify(per[p2] / per[p1]), sp.simplify(per[p1] * per[p2])
    ok(sp.simplify(r1 / need).is_rational or sp.simplify(need / r1).is_rational or sp.simplify(r2 / need).is_rational,
       "pair %s,%s: ratio %s, product %s (condition %s in Q)" % (p1, p2, r1, r2, need))
print("done")
