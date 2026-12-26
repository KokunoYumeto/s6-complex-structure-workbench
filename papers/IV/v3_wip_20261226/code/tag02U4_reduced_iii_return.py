"""Scalar returns for the two sources with a reduced type III cap.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import json
import sympy as S

root = Path(__file__).resolve().parents[1] / 'results'
root.mkdir(exist_ok=True)
s, v, theta, m, g, C, c, c0 = S.symbols('s v theta m g C c c0')
delta = S.Matrix([0, 1])
gamma = S.Matrix([g, -C-s-m*v])  # B^{-1}, physical outward loop
o = S.Matrix([-g*s/m, C*s/m+s*s/(2*m)+s*v])
sigma = S.Matrix([g*v, -C*v-m*(v*v-v)/2])
F = sigma-o
zero = S.zeros(2, 1)
clean = lambda X: X.applyfunc(S.simplify)
assert clean(o.subs(v,v+1)-o-s*delta) == zero
assert clean(sigma.subs(v,v+1)-sigma-s*delta-gamma) == zero
assert clean(o.subs(s,s+2*m)-o+2*gamma-2*m*delta) == zero
assert clean(sigma.subs(s,s+2*m)-sigma) == zero
angular = clean(F.subs(v,v+theta)-F)
assert clean(angular-theta*gamma+m*theta*(theta-1)*delta/2) == zero
assert clean(angular.subs(s,s+2*m)-angular+2*m*theta*delta) == zero
assert (m*theta*(theta-1)/2).subs(theta,0) == 0
assert (m*theta*(theta-1)/2).subs(theta,1) == 0

# Ordinary -> cap cochain, with physical scalar character exp(2pi i zeta_2).
omega, nu, t_c = S.symbols('omega nu t_c')
cochain = (c-c0)*omega/m
assert S.simplify(cochain.subs(omega,omega+1)-cochain-(c-c0)/m) == 0
annular_jump = S.simplify(cochain.subs(c,c+m)-cochain)
assert annular_jump == omega
# The annular multiplier is nu. Compare forward and inverse
# parameter arrows before replacing nu by the reciprocal base.
q = 1/nu-t_c
cap = 1-t_c*nu
inverse_closing = nu/cap
assert S.cancel(nu*q-cap) == 0
assert S.cancel(inverse_closing*q-1) == 0
assert S.cancel(inverse_closing-nu) != 0
assert cap.subs(nu,0) == 1
psi = S.Symbol('psi')
assert clean(angular.subs(theta,theta+psi)-angular-
             angular.subs({v:v+theta,theta:psi}, simultaneous=True)) == zero
assert clean(angular.subs({v:v+theta,theta:-theta}, simultaneous=True)+angular) == zero
assert clean(angular.subs(theta,theta+1)-angular-gamma.subs(v,v+theta)) == zero
# B has Lie translation -gamma; its inverse is exactly +gamma.
B = S.Matrix([-g,C+s+m*v])
assert B+gamma == zero

l = S.symbols('l', integer=True, nonnegative=True)
mm, kk = 4*l+3, 3*l+2
assert S.expand(3*mm-4*kk) == 1
assert S.expand(6*mm-6*kk) == 6*(l+1)
assert S.expand(5*mm-6*kk) == 2*l+3
assert S.expand(2*mm-2*kk) == 2*l+2
assert S.expand(3*mm-3*kk) == 3*l+3
chi = (mm+1)/4
PO = mm-chi
M2 = -2*chi-2*PO
A = (12*M2+24*chi)/24
assert S.simplify(chi-l-1) == 0
assert S.simplify(PO-3*l-2) == 0
assert S.simplify(M2+2*mm) == 0
assert S.simplify(A+3*l+2) == 0

t, x, y = S.symbols('t x y')
second = x**3+t*x-t
disc_second = S.factor(-S.discriminant(second,x))
assert disc_second == t**2*(4*t+27)
assert second.subs(x,1) == 1
# Slopes at both marked points on the two minimal root charts.
z = S.Symbol('z', positive=True)
for X, Y, unit in [(0,z**(3*l+3),1), (z**(2*l+2),z**(3*l+3),1+3*z**mm)]:
    slope = (3*X**2+z)/(2*Y)
    assert S.simplify(2*z**kk*slope-unit) == 0

physical = S.simplify(-A)
assert physical == 3*l+2
record = {
    'status': 'PASS: exact physical-character and algebraic identities',
    'scope': 'Character, closing map, root, origin and index identities with the outward orientation of 01U3.',
    'physical_character': 'a=zeta_1; V=exp(2*pi*i*zeta_2)',
    'B_translation': [str(z) for z in B],
    'positive_outward_gamma_B_inverse': [str(z) for z in gamma],
    'ordinary_to_cap_parameter_cochain': str(cochain),
    'annular_log_increment': str(annular_jump),
    'forward_cap': str(cap),
    'inverse_cap': str(1/cap),
    'inverse_ordinary': str(inverse_closing),
    'positive_deck_at_cusp': 'V -> (t-t_c)*V',
    'origins': {'ordinary': [str(z) for z in o], 'cusp': [str(z) for z in sigma]},
    'angular_difference': [str(z) for z in angular],
    'auxiliary_cusp_deck': 's -> s+2*m',
    'line_gauge_winding': '-2*m',
    'second_source_discriminant': str(disc_second),
    'root_order': str(mm),
    'chi': str(S.simplify(chi)),
    'section_intersection': str(S.simplify(PO)),
    'line_square': str(S.simplify(M2)),
    'meridian_index': str(S.simplify(A)), 'physical_index': str(physical),
}
(root/'reduced_iii_return.json').write_text(json.dumps(record,indent=2)+'\n', encoding='utf-8')
print('PASS: outward period, annular translation and both directions of the closing.')
print('PASS: both origins, angular cocycle with moving seam and double cusp cover.')
print('PASS: both source exponents, chi=l+1, M^2=-2m, A_U=-(3l+2), A_M=3l+2.')
