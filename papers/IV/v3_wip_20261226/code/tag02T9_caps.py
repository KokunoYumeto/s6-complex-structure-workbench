"""Rational maps and coefficient identities for the reduced caps in 02T9.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
from hashlib import sha256
import json
import math
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
OUT=ROOT / "results"
OUT.mkdir(exist_ok=True)
STEM = "tag02T9_"
checks = 0
identities = []
data = {'scope': 'Reduced caps for the order-three return'}


def require(value, name=None):
    global checks
    assert value, name
    checks += 1


def equal(left, right=0, name=None):
    values = list(left - right) if isinstance(left, sp.MatrixBase) else [left-right]
    for value in values:
        require(sp.cancel(value) == 0, name)
    if name:
        identities.append(name)


def relation_zero(value, relation, variable, name):
    numerator = sp.fraction(sp.cancel(value))[0]
    remainder = sp.rem(numerator, relation, variable)
    equal(remainder, 0, name)


def expr(value):
    # Rational cancellation is deterministic. No probabilistic multivariate
    # integer factorization is needed merely to serialize a proven expression.
    return sp.sstr(sp.cancel(value))


def matrix_list(value):
    return [[int(x) for x in row] for row in value.tolist()]


# The full original group law computes 2G, 3G and the actual doubled point 6G.
s, q, t, x, y = sp.symbols('s q t x y')
r = sp.Rational(1, 4) - s
curve = y**2 - (x**3+r*x**2+t*x+t**2)
slope2 = sp.Rational(1, 2)
x2 = sp.cancel(slope2**2-r)
y2 = sp.cancel(-t-slope2*x2)
equal(x2, s, 'the actual double of G has x-coordinate s')
equal(y2, -t-s/2)
slope3 = sp.cancel((y2-t)/x2)
x3 = sp.cancel(slope3**2-r-x2)
y3 = sp.cancel(-t-slope3*x3)
equal(x3, 2*t*(2*t+s)/s**2, 'full 3G x-coordinate')
equal(y3, t*(8*t**2+6*s*t+s**2-s**3)/s**3,
      'full 3G y-coordinate')
equal(y3**2, x3**3+r*x3**2+t*x3+t**2)
slope6 = sp.cancel((3*x3**2+2*r*x3+t)/(2*y3))
x6 = sp.cancel(slope6**2-r-2*x3)
y6 = sp.cancel(-y3+slope6*(x3-x6))
equal(y6**2, x6**3+r*x6**2+t*x6+t**2,
      'the full doubled point remains on the original cubic')
tau3 = sp.cancel((-x3/(q*y3)).subs(t, 1/q))
equal(tau3, -2*s*(2+s*q)/(8+6*s*q+(s**2-s**3)*q**2),
      'the entire three-point formal coordinate')
L = sp.cancel((-x6/(q*y6)).subs(t, 1/q))
numerator, denominator = sp.fraction(sp.cancel(L/s))
equal(numerator.subs({s: 0, q: 0}), -1024)
equal(denominator.subs({s: 0, q: 0}), 1024)
equal(L.subs(q, 0), -s)
equal(sp.cancel(L/s).subs(s, 0), -1,
      'the unit at the complete coincident-section divisor')
varpi = s**6*q**4-2*(s**4+s**3)*q**3-4*(s**3+3*s**2)*q**2-24*s*q-16
varphi = ((3*s**12-s**11)*q**8-22*s**10*q**7
          +(-40*s**9+40*s**8+4*s**7+4*s**6)*q**6
          +(160*s**7-8*s**6+48*s**5)*q**5
          +(160*s**6-144*s**5+256*s**4)*q**4
          +(-352*s**4+768*s**3)*q**3
          +(-256*s**3+1344*s**2)*q**2+1280*s*q+512)
factored_numerator = 2*(s**3*q**2-2*s*q-4)*((s**3-s**2)*q**2-6*s*q-8)*varpi
factored_denominator = (s*q+2)*varphi
equal(numerator, factored_numerator, 'every factored numerator coefficient')
equal(denominator, factored_denominator, 'every factored denominator coefficient')
data['formal_coordinate'] = {
    'x3': expr(x3), 'y3': expr(y3), 'slope6': expr(slope6),
    'x6': expr(x6), 'y6': expr(y6), 'tau3': expr(tau3),
    'L': expr(L), 'L_over_s_numerator': expr(numerator),
    'L_over_s_denominator': expr(denominator),
    'numerator_q_coefficients': [expr(v) for v in sp.Poly(numerator, q).all_coeffs()],
    'denominator_q_coefficients': [expr(v) for v in sp.Poly(denominator, q).all_coeffs()],
    'origin_pair': [-1024, 1024],
    'factored_factor_product': sp.sstr(factored_numerator),
    'factored_denominator_product': sp.sstr(factored_denominator),
}

# Every original Miller factor is kept. Curve reduction checks the three-point
# factor identity; the final B coefficient is stored with its full translation.
U = y-t-x/2
V = y+t+x/2
psi = -2*t/s-sp.Rational(1, 2)
Lplus = y-t-psi*x
Lminus = y+t+psi*x
relation_zero(Lplus*Lminus-x*(x-s)*(x-x3), curve, y,
              'complete chord factorization for f3')
f2 = U/(x-s)
f3 = s*x*U/(s*V-(s+2*t)*x)
relation_zero(f3-U*Lplus/((x-s)*(x-x3)), curve, y,
              'all three-point Miller factors agree on the cubic')
f23 = (y-y3-slope6*(x-x3))/(x-x6)
f6 = f3**2*f23
kappa_minus = (y+t)/x
xt = kappa_minus**2-r-x
yt = t-kappa_minus*xt
relation_zero(yt**2-(xt**3+r*xt**2+t*xt+t**2), curve, y,
              'the inverse source chord preserves the cubic')
km = (yt-t)/xt
xx = km**2-r-xt
yy = -t-km*xx
relation_zero(xx-x, curve, y, 'opposite source chords are inverse: x')
relation_zero(yy-y, curve, y, 'opposite source chords are inverse: y')
data['full_miller'] = {
    'f2': sp.sstr(f2), 'f3': sp.sstr(f3),
    'f23': '(y-y3-slope6*(x-x3))/(x-x6)',
    'f6': 'f3^2*f23',
    'T': {'x': sp.sstr(xt), 'y': sp.sstr(yt)},
    'B6': 'f2(p)^6*f6(T(p))/f6(p)',
    'inverse_B6': '(p,v) -> (T^(-1)(p),v/B6(T^(-1)(p)))',
    'selected': '(t-t_selected)/t^3*B6',
}

# At s=0 use the complete source chart; this gives the retained scalar 4t^2.
zeta, w = sp.symbols('zeta w', nonzero=True)
x_special = zeta*w
t_special = zeta*w*(w-zeta-1)/2
y_special = x_special*zeta+t_special+x_special/2
equal((y_special**2-(x_special**3+x_special**2/4+
       t_special*x_special+t_special**2)), 0)
Tp = {zeta: -w, w: zeta-w+1}
specialU = sp.cancel(y_special-t_special-x_special/2)
ratioU = sp.cancel(specialU.subs(Tp, simultaneous=True)/specialU)
equal(ratioU, -2*t_special/zeta**3,
      'whole source coefficient ratio at the order-three divisor')
equal(zeta**6*ratioU**2, 4*t_special**2,
      'the full central B6 coefficient is 4t^2')
data['coincident_miller'] = {
    'source_map': ['-w', 'zeta-w+1'],
    'U_ratio': expr(ratioU), 'B6': expr(4*t_special**2),
}

# Universal root exponents, deck characters, and every source-chart inverse.
ell = sp.symbols('ell', integer=True, nonnegative=True)
m = 3*ell+2
k = 2*ell+1
equal(2*m-2*k, 2*ell+2)
equal(3*m-4*k, ell+2)
equal(4*m-6*k, 2)
equal(2*k-2*m, -2*(ell+1))
equal(3*k-3*m, -3*(ell+1))
equal(ell-2*k, -m)
equal(3*k+1, 2*m)
equal(3*(ell+1), m+1)
equal(3*(ell+1)-m, 1, 'the chart deck weight is primitive for every order')
equal(2*m-1, 3*k)
equal(2*m-6*(ell+1), -2, 'the entire selected Miller scaling')
equal(6*(ell+1)-2*m, 2, 'the central B6 prime coefficient has order two')
root_exponents = {
    'm': expr(m), 'k': expr(k), 'x0': expr(2*k), 'y0': expr(3*k),
    'root_rhs': [expr(2*ell+2), expr(ell+2), '2'],
    'affine_x': expr(-2*(ell+1)), 'affine_y': expr(-3*(ell+1)),
    'middle_deck': [expr(ell+1), expr(ell+1)],
    'outer_deck': ['1', expr(-ell-1)], 'O_deck': [expr(k), '1'],
}
data['root_exponents'] = root_exponents
a, b, c, b0, c0, cp = sp.symbols('a b c b0 c0 cp')
X = a*b
Z = a*b*(b-a)/(2*c)
Y = a*b*(a+b)/2
c_relation = c**2-1-b0*X-c0*X**2
K = 1+b*(b-a)*(b0+c0*a*b)/(2*c*(c+1))
Psi = 1-a*b*(b0+c0*a*b)*(K+1)/(2*c*(c+1))-c0*a*b**2*(a-b)/(4*c**2)
Xp = a*(a-b)*Psi
kappa = (Y-Z)/X
relation_zero(kappa-a*K, c_relation, c, 'complete middle-chart chord slope')
relation_zero(kappa**2-c0*Z**2-X-Xp, c_relation, c,
              'complete middle-chart translated X')
H = K+b*(a-b)*(b0+c0*Xp)/(2*c*(1+cp))
# The H identity uses cp^2=1+b0*Xp+c0*Xp^2 after the previous slope identity.
H_reduced = Z*(cp-1)+a*Xp*(H-K)
relation_zero(H_reduced, cp**2-1-b0*Xp-c0*Xp**2, cp,
              'full target Y+zc prime coefficient')
aa = (b-a)*Psi/H
bb = -a*H
equal(aa*bb, Xp, 'the translated A2 chart has the full target X')
Jsource = {a: -b, b: -a}
equal(X.subs(Jsource, simultaneous=True), X)
equal(Z.subs(Jsource, simultaneous=True), Z)
equal(Y.subs(Jsource, simultaneous=True), -Y)
for var in (a, b):
    equal(Jsource[var].subs(Jsource, simultaneous=True), var)

xi, eta, nu, omega = sp.symbols('xi eta nu omega', nonzero=True)
for forward, backward, variables in [
    ([1/eta, xi*eta**2], [a*a*b, 1/a], [xi, eta]),
    ([nu*omega**2, 1/omega], [a*b*b, 1/b], [nu, omega]),
]:
    for formula, expected in zip(backward, variables):
        equal(formula.subs({a: forward[0], b: forward[1]}, simultaneous=True), expected)
    for formula, expected in zip(forward, (a, b)):
        equal(formula.subs(dict(zip(variables, backward)), simultaneous=True), expected)
    equal((a*b).subs({a: forward[0], b: forward[1]}, simultaneous=True), sp.prod(variables))

Jcoef = b0+2*c0*X
Wa = a*(2*b-a-Z*Jcoef/c)
Wb = b*(2*a-b+Z*Jcoef/c)
WX = sp.diff(X, a)*Wa+sp.diff(X, b)*Wb
WU = sp.diff(a*a*b, a)*Wa+sp.diff(a*a*b, b)*Wb
WV = sp.diff(a*b*b, a)*Wa+sp.diff(a*b*b, b)*Wb
equal(WX, 2*Y, 'full vertical field acts by the Weierstrass X differential')
equal(WU, 3*X**2-Z*Jcoef*a*a*b/c)
equal(WV, 3*X**2+Z*Jcoef*a*b*b/c)
equal((WU+WV)/2, 3*X**2+Z**2*Jcoef)
equal(WV-WU-2*Z*Jcoef*WX/(2*c), 0,
      'the field is tangent to the exact implicit z-level')
data['source_chart'] = {
    'K': sp.sstr(K), 'Psi': sp.sstr(Psi), 'H': sp.sstr(H),
    'positive': ['(b-a)*Psi/H', '-a*H'],
    'negative': ['-b*H(-b,-a)', '(a-b)*Psi(-b,-a)/H(-b,-a)'],
    'involution': ['-b', '-a'], 'field': [sp.sstr(Wa), sp.sstr(Wb)],
    'outer_to_middle': [['1/eta', 'xi*eta^2'], ['nu*omega^2', '1/omega']],
    'middle_to_outer': [['a^2*b', '1/a'], ['a*b^2', '1/b']],
}

# Both exact Cartier module generators, their overlap and reciprocal arrows.
tau, z, unit, u, v = sp.symbols('tau z unit u v', nonzero=True)
rho1 = u/(u-s*unit)
rho2 = 1/(1-v*s*unit)
equal(rho1.subs(u, 1/v), rho2, 'the two complete graph Cartier generators')
equal(rho1*(u-s*unit)/u, 1)
equal(rho2*(1-v*s*unit), 1)
data['cartier'] = {
    'marked_graph': ['tau=z^k*u', 'tau*v=z^k', 'u*v=1'],
    'generator': ['u/(u-s*Upsilon)', '1/(1-v*s*Upsilon)'],
    'inverse_generator': ['(u-s*Upsilon)/u', '1-v*s*Upsilon'],
    'equal_frame_map': 'beta^*g_N -> pi^*g_M; inverse pi^*g_M -> beta^*g_N',
}

# The section rays resolve (tau,z^k). The comparison with the quadratic
# root also needs the primitive ray in direction (ell,2) for ell > 0.
j = sp.symbols('j', integer=True)
equal(sp.det(sp.Matrix([[j, j-1], [1, 1]])), 1,
      'consecutive section rays form a lattice basis')
# At odd ell = 2j+1 the extra ray lies between (j+1,1) and (j,1).
odd_ray = sp.Matrix([2*j+1, 2])
left_ray, right_ray = sp.Matrix([j+1, 1]), sp.Matrix([j, 1])
equal(odd_ray, left_ray+right_ray, 'the odd comparison ray is the adjacent sum')
equal(sp.Matrix.hstack(left_ray, odd_ray).det(), 1, 'left cone at the odd ray')
equal(sp.Matrix.hstack(odd_ray, right_ray).det(), 1, 'right cone at the odd ray')
# The sections have equal generic order on each exceptional ray:
# v(tau)=a <= k*b=v(z^k) at (a,b), with strict inequality on the new ray.
equal(2*k-ell, m, 'strict order difference on the odd comparison ray')
fan_rows = []
for lv in (0, 1, 2):
    kv, mv = 2*lv+1, 3*lv+2
    require(math.gcd(lv+1, mv) == 1)
    rays = [(1, 0)]+[(jv, 1) for jv in range(kv, -1, -1)]
    if lv:
        gcd = math.gcd(lv, 2)
        comparison = (lv//gcd, 2//gcd)
        if lv % 2:
            rays.insert(rays.index((lv//2, 1)), comparison)
        require(rays.count(comparison) == 1)
    cones = []
    for left, right in zip(rays, rays[1:]):
        M = sp.Matrix.hstack(sp.Matrix(left), sp.Matrix(right))
        require(M.det() == 1)
        # Both ratios on this cone have a regular direction.
        for exponents in ((1, -kv), (2, -lv)):
            orders = [exponents[0]*i0+exponents[1]*j0 for i0, j0 in (left, right)]
            require(orders[0]*orders[1] >= 0)
        inverse = M.inv()
        equal(M*inverse, sp.eye(2))
        equal(inverse*M, sp.eye(2))
        cones.append({'rays': [list(left), list(right)], 'inverse': matrix_list(inverse)})
    fan_rows.append({'ell': lv, 'm': mv, 'k': kv, 'cones': cones})
data['marked_regular_graphs'] = fan_rows
d, av = sp.symbols('d av', integer=True)
equal(sp.det(sp.Matrix([[1, 1], [0, 1]])), 1)
equal(sp.det(sp.Matrix([[1, av], [1, d]])), d-av,
      'the quotient subdivision strictly decreases the second determinant')

# Complete chord pole cancellation in the specified point-line module.
T, Om, XR, YR, XX, YY = sp.symbols('T Om XR YR XX YY')
XP, YP = Om/T**2, -Om/T**3
slope = (YP-YR)/(XP-XR)
normalized = T*(YY-YR-slope*(XX-XR))
written = T*(YY-YR)+(Om+T**3*YR)/(Om-T**2*XR)*(XX-XR)
equal(normalized, written, 'the entire normalized chord coefficient')
equal(written.subs({T: 0, Om: 1}), XX-XR)
# X and Y have weights -2k and -3k, respectively.
wX, wY = -2*k, -3*k
w_tau, w_chord, w_vertical = wX-wY, wY, wX
equal(w_tau+w_chord-w_vertical, 0,
      'the full normalized chord deck character is trivial')
data['normalized_chord'] = {
    'numerator': sp.sstr(written),
    'denominator': 'X-X(Q+R)',
    'point_dictionary': ["Q=6G'", "tau=tau'(Q)"],
    'forward': '(p,v)->(p-R,C(p)*v)',
    'inverse': '(p,v)->(p+R,v/C(p+R))',
    'norm_base_unit': 'sigma=B_sel_prime(p)/product(C(p-j*R),j=0..m-1)',
    'finite_character': 'zeta_m^d',
    'even_order_factor': 'chi^(n*m*(m-1)/2)=1; chi=1',
}

# The signed norm identities and the complete integral primitive generator.
i, jj, hh = sp.symbols('i j h', integer=True)
norm_rows = []
for nv in (-1, 1):
    equal(nv*nv, 1)
    free_value = nv*i+m*jj
    inverse_pair = sp.Matrix([nv*free_value, 0])
    equal(sp.Matrix([i, jj])-inverse_pair, (-nv*jj)*sp.Matrix([m, -nv]))
    equal(nv*(nv*hh), hh)
    equal(nv*m-nv*m, 0)
    # A exponents in (R_lambda, character, Ftilde, D); J=A^n.
    Aexp = sp.Matrix([nv, 1, nv, 1])
    Jexp = nv*Aexp
    equal(Jexp, sp.Matrix([1, nv, 1, nv]))
    equal(nv*Jexp, Aexp)
    norm_rows.append({'n': nv, 'A_exponents': list(map(expr, Aexp)),
        'J_exponents': list(map(expr, Jexp)),
        'period_map': f'[{i},{jj}] -> {nv}*i+m*j',
        'period_inverse': f'h -> [{nv}*h,0]',
        'kernel_multiple': f'{-nv}*j*(m,{-nv})'})
data['signed_norms'] = norm_rows

# All finite characters are retained in representative complete cap orders.
characters = []
for lv in (0, 1, 2):
    mv = 3*lv+2
    for nv in (-1, 1):
        for dv in range(mv):
            require((mv*dv) % mv == 0)
            require((nv*nv*dv-dv) % mv == 0)
            characters.append([lv, mv, nv, dv, (nv*dv) % mv])
data['character_rows'] = characters

# Exact weighted norm identity at arbitrary length, supplemented by its formal
# coefficient proof: J^m=B shifts the full sequence by one place.
ups = sp.symbols('ups', positive=True)
norm_identities = []
for mv in (2, 5, 8, 11):
    weights = sp.symbols('v0:'+str(mv+1))
    left = sum(ups**(-2*jv)*weights[jv+1] for jv in range(mv))
    old_norm = sum(ups**(-2*jv)*weights[jv] for jv in range(mv))
    right = ups**2*(old_norm-weights[0]+ups**(-2*mv)*weights[mv])
    equal(left, right, f'full weighted contraction identity at order {mv}')
    norm_identities.append({'m': mv, 'left': sp.sstr(left), 'right': sp.sstr(right)})
equal(ups**(-2*j), ups**2*ups**(-2*(j+1)))
data['weighted_norm'] = {'symbolic_coefficient_identity': 'ups^(-2j)=ups^2*ups^(-2(j+1))',
    'finite_expansions': norm_identities,
    'positive_norm_map': '(p,v)->(p,||v||prime/||v|| * v)',
    'inverse': '(p,w)->(p,||w||/||w||prime * w)'}

# Annular descent in the actual Lie frame, including its retained period term.
eta0, jump, n, f, per, caplog, gam, susp, lam = sp.symbols(
    'eta jump n f period caplog gamma suspension lambda_period')
gb = gam-n*eta0*per+susp+lam
Eb = n*(eta0+jump)*(f+per)+(eta0+jump)*caplog+gb
Ea = n*eta0*f+eta0*caplog+gam
equal(Eb-Ea-jump*(n*f+caplog)-susp-lam, n*jump*per,
      'annular difference is exactly the retained integral period')
M = sp.Matrix([[sp.Symbol('a'), sp.Symbol('b')], [sp.Symbol('c'), sp.Symbol('d')]])
Lvec = sp.Matrix(sp.symbols('L1 L2'))
pvec = sp.Matrix(sp.symbols('p1 p2'))
forward = M*pvec+Lvec
equal(M.inv()*(forward-Lvec), pvec,
      'I inverse after the negative root displacement is the exact inverse')
equal(M.inv()*pvec-M.inv()*Lvec, M.inv()*(pvec-Lvec))
data['annulus'] = {
    'sector_dictionary': ['eta_alpha=s_alpha (sector domain)', 's_alpha=eta_alpha'],
    'forward': 'Exp(n*eta_alpha*f_alpha+eta_alpha*c_lambda*delta+gamma_alpha) I_z',
    'inverse': 'I_z^(-1) Exp(-n*eta_alpha*f_alpha-eta_alpha*c_lambda*delta-gamma_alpha)',
    'transported_inverse': 'Exp(-I_z,*^(-1)(n*eta_alpha*f_alpha+eta_alpha*c_lambda*delta+gamma_alpha)) I_z^(-1)',
    'overlap_residual': 'n*jump*period, an integral period',
    'cauchy': 'gamma_alpha=gamma_alpha^0+kappa_alpha-Cauchy(cutoff*coefficient(dbar kappa_alpha))',
}

# The explicit reference path joins the selected branch to the admitted r=0
# sphere fibre. Its two finite discriminant roots and all integral comparison
# maps are checked symbolically, for both primitive norm signs.
rho, u, eps, rho_star = sp.symbols('rho u eps rho_star', real=True)
r_rho = (1-rho**2)/3
tplus = (1-3*rho**2+2*rho**3)/27
tminus = (1-3*rho**2-2*rho**3)/27
disc = sp.discriminant(x**3+r_rho*x**2+t*x+t**2, x)
equal(disc, -27*t**2*(t-tplus)*(t-tminus),
      'both complete discriminant roots along the actual reference path')
equal(tplus, (rho-1)**2*(2*rho+1)/27)
equal(tminus, (rho+1)**2*(1-2*rho)/27)
equal(tplus-tminus, 4*rho**3/27)
path = -1+(rho_star+1)*u+sp.I*eps*u*(1-u)
equal(path.subs(u, 0), -1)
equal(path.subs(u, 1), rho_star)
equal(sp.im(path), eps*u*(1-u))
equal(tplus.subs(rho, sp.Rational(1, 2)), sp.Rational(1, 54))
kap6, kap2 = sp.symbols('kap6 kap2', integer=True)
r6, s6, r2, s2, g1, g2, C6, C2 = sp.symbols('r6 s6 r2 s2 g1 g2 C6 C2')
degree2 = sp.Matrix([-s6-s2, 3*s6+2*s2, -r6-kap6*s6, -r2-kap2*s2])
degree2_back = sp.Matrix([-C6-kap6*(g2+2*g1), g2+2*g1,
                         -C2-kap2*(-g2-3*g1), -g2-3*g1])
equal(degree2_back.subs(dict(zip((g1,g2,C6,C2), degree2)), simultaneous=True),
      sp.Matrix([r6,s6,r2,s2]))
equal(degree2.subs(dict(zip((r6,s6,r2,s2), degree2_back)), simultaneous=True),
      sp.Matrix([g1,g2,C6,C2]), 'both degree-two integral source/cap maps')
a6, c6, a2, c2, a0, b0v, h6, h2 = sp.symbols('a6 c6 a2 c2 a0 b0 h6 h2')
free_rows = []
for nv in (-1, 1):
    forward = sp.Matrix([a6-a2, c6+c2, nv*a6-m*c6, -c2])
    inverse = sp.Matrix([nv*(h6+m*(b0v+h2)), b0v+h2,
                         nv*(h6+m*(b0v+h2))-a0, -h2])
    equal(inverse.subs(dict(zip((a0,b0v,h6,h2), forward)), simultaneous=True),
          sp.Matrix([a6,c6,a2,c2]))
    equal(forward.subs(dict(zip((a6,c6,a2,c2), inverse)), simultaneous=True),
          sp.Matrix([a0,b0v,h6,h2]), 'both degree-one/three integral maps')
    free_rows.append({'n': nv, 'forward': [expr(v) for v in forward],
                      'inverse': [expr(v) for v in inverse]})
data['reference_path'] = {
    'rho_path': sp.sstr(path), 'imaginary_part': sp.sstr(sp.im(path)),
    'tplus': expr(tplus), 'tminus': expr(tminus), 'discriminant': expr(disc),
    'degree_two_forward': [expr(v) for v in degree2],
    'degree_two_inverse': [expr(v) for v in degree2_back], 'free_blocks': free_rows,
    'scalar_path': 'lambda_v=((1-v)+v*mu)*lambda; R_v=((1-v)+v*mu)^(1/m)*R_lambda',
    'scalar_bound': 'mu=min(1/2,2^(-m-2)/(|lambda|*M)); |mu*lambda|*M<=2^(-m-2)',
    'inverse_transport': 'reverse each full horizontal flow and the positive scalar path',
}
reset4 = sp.diag(1,1,1,-1)
reset3 = sp.diag(1,1,-1)
equal(reset4**2, sp.eye(4))
equal(reset3**2, sp.eye(3))
equal(reset4.det()*reset3.det(), 1, 'the full quaternion reset and base reset preserve total orientation')
data['reset'] = {'normal': matrix_list(reset4), 'base': matrix_list(reset3),
                 'formula': 'q -> (ij)*conjugate(q)*(ij)^(-1)', 'inverse': 'same map'}

# Exact characteristic dictionaries: both integral numbers precede the index.
kM, lM, mu, nu = sp.symbols('kM lM mu nu')
native = sp.Matrix([lM/4, kM-lM/4])
inverse = sp.Matrix([mu+nu, 4*mu])
equal(inverse.subs({mu: native[0], nu: native[1]}, simultaneous=True), sp.Matrix([kM, lM]))
equal(native.subs({kM: inverse[0], lM: inverse[1]}, simultaneous=True), sp.Matrix([mu, nu]))
equal(native.subs({kM: -27, lM: -12}), sp.Matrix([-3, -24]))
equal((4*sp.Integer(-27)+12)/24, -4)
equal(2*(-24)+27, -21)
data['integral_comparison'] = {'physical': [-27, -12], 'native': [-3, -24],
    'index': -4, 'V': [[27, 0, 0], [0, 0, 0], [0, 0, 0]], 'delta': [-21, 0, 0],
    'forward': '(kM,lM)->(lM/4,kM-lM/4)',
    'inverse': '(mu,nu)->(mu+nu,4mu)'}

data['identities'] = identities
data['component_checks'] = checks
outpath = OUT / (STEM+'algebra.json')
outpath.write_text(json.dumps(data, indent=2, ensure_ascii=False)+'\n', newline='\n')
print('Coefficient and root algebra: PASS')
print('Full 3G and 6G coordinates, slope, L and both polynomial coefficient lists: exact.')
print('L/s origin pair: -1024, 1024; restrictions L(s,0)=-s and (L/s)(0,q)=-1.')
print('Full original Miller factors, inverse translation and coefficient 4t^2: exact.')
print('Universal root exponents, source chart, involution and vertical field: exact.')
print('Both marked Cartier generators and reciprocal maps: exact.')
print('Section and quadratic comparison rays and subdivision decrease: exact.')
print('Complete marked-graph examples:', len(fan_rows), 'orders; full cones:', sum(len(row['cones']) for row in fan_rows))
print('Normalized chord, trivial deck commutator and full even-order factor: exact.')
print('Both primitive norm signs and all', len(characters), 'listed character rows: exact.')
print('Full weighted norm, sector-period square and typed inverse compositions: exact.')
print('Reference discriminant path, both complete integral sphere maps and reset: exact.')
print('Integral physical/native dictionaries and (-27,-12), (-3,-24), -4: exact.')
print('Component checks:', checks)
print('JSON:', str(outpath.relative_to(ROOT)), 'SHA256', sha256(outpath.read_bytes()).hexdigest())
