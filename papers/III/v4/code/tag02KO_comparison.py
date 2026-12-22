#!/usr/bin/env python3
r"""Theorem 14.6. Compare the two orders of the normal coordinates and the two
directions of the gluing map.

The cusp specialization is split over the integers. In the surgery quotient
the first coordinate pairs with the Euler class and the last two are taken
modulo \(m\).
"""
from datetime import datetime, timezone
from pathlib import Path
import json
import sympy as s

HERE = Path(__file__).resolve().parent
PREFIX = '02KO'

# Permute (x,y) to (y,x), with circle weights (-1,1) on (x,y).
P = s.Matrix([[0, 1], [1, 0]])
W = s.diag(-1, 1)
assert P * W * P == s.diag(1, -1)
z = s.symbols('z', nonzero=True)
yx_clutch = s.diag(z, 1/z)  # conjugate the second coordinate in (y,x)
xy_clutch = s.diag(1/z, z)  # scalar coordinates (bar x,y)
assert P * yx_clutch * P == xy_clutch
normal_conjugation = s.diag(1, -1, 1, 1)
core_reversal = s.diag(1, -1)
assert normal_conjugation.det() == core_reversal.det() == -1
assert s.diag(core_reversal, normal_conjugation).det() == 1
print('(14.15) exact normal-weight permutation and clutching conjugacy; paired core/normal orientation reversal has determinant +1.')

# The weight lists for the two triangles differ by this permutation.
P3 = s.Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
assert P3 * s.Matrix([-1, 0, 1]) == s.Matrix([1, -1, 0])
assert P3.inv() == P3.T
print('The two triangle weights correspond under the displayed permutation.')

# Specialization at a cusp and an integral section.
specialization = s.Matrix([[1,0,0,0,0,0], [0,0,1,-1,0,0],
                           [0,0,0,0,1,0], [0,0,0,0,0,1]])
section = s.Matrix([[1,0,0,0], [0,0,0,0], [0,1,0,0],
                    [0,0,0,0], [0,0,1,0], [0,0,0,1]])
relations = s.Matrix([[0,0], [1,1], [0,1], [0,1], [0,0], [0,0]])
assert specialization * section == s.eye(4)
assert specialization * relations == s.zeros(4,2)
assert s.Matrix.hstack(section, relations).det() in (-1,1)
m,a,b,c,p = s.symbols('m a b c p', integer=True)
for n in (1,-1):
    relation = s.Matrix([-a,-b,-c,-n,m])
    retract = s.Matrix([[0,0,1,-c/n,0]])
    assert retract * relation == s.zeros(1,1)
    assert retract * s.Matrix([0,0,1,0,0]) == s.ones(1,1)
    C = s.Matrix([[-p*b,p*a,n,-c,0], [m,0,0,0,a],
                  [0,m,0,0,b], [0,0,0,m,n]])
    assert C[:,2] * n == s.Matrix([1,0,0,0])
print('The cusp specialization has an integral right inverse and a primitive kernel basis. The delta column kills the fibre generator for either sign of n.')

# Exact torsion/free decomposition of the surgery quotient in (14.17).
inj = s.Matrix([[0,0], [1,0], [0,1]])
proj = s.Matrix([[0,1,0], [0,0,1]])
sigma = s.Matrix([1,0,0])
euler = s.Matrix([[1,0,0]])
assert proj * inj == s.eye(2)
assert euler * sigma == s.ones(1,1)
assert inj * proj + sigma * euler == s.eye(3)
assert euler * inj == s.zeros(1,2)
assert proj * s.diag(0,m,m) == m * proj
for weights in ((1,-1),(1,1)):
    assert (-1) ** sum(weights) == 1
print('(14.17) torsion inclusion, Euler splitting and inverse decomposition agree integrally for every m; both normal weight conventions have a periodic Spin lift.')

# In (14.13) the boundary of the attached piece maps to the complement.
# Conjugate the inverse loop to the given one in SO(5).
t = s.symbols('t', real=True)
alpha = s.diag(s.Matrix([[s.cos(t),-s.sin(t)], [s.sin(t),s.cos(t)]]), s.eye(3))
A = s.diag(1,-1,-1,1,1)
assert A.det() == 1 and A*A == s.eye(5)
assert s.simplify(A * alpha * A - alpha.T) == s.zeros(5)
assert s.simplify(A * alpha.T - alpha * A) == s.zeros(5)
J3 = s.Matrix([[0,1],[-1,0]])
assert J3.det() == 1 and J3.inv() == -J3 and J3.rank() == 2
print('(14.13), (14.18) the SO(5) conjugacy reverses the loop with an explicit inverse; stabilization adds the rank-two unimodular middle summand.')

maps = {
    'normal_weight_permutation': P.tolist(),
    'triangle_weight_permutation': P3.tolist(),
    'cusp_specialization': specialization.tolist(),
    'cusp_specialization_section': section.tolist(),
    'cusp_primitive_kernel': relations.tolist(),
    'quotient_torsion_inclusion': inj.tolist(),
    'quotient_torsion_inverse': proj.tolist(),
    'quotient_meridian': sigma.tolist(),
    'quotient_euler': euler.tolist(),
    'alpha_conjugacy': A.tolist(),
    'stabilization_middle_pairing': J3.tolist(),
}
(HERE / (PREFIX + '_comparison_maps.json')).write_text(
    json.dumps(maps, default=int, indent=2) + '\n', newline='\n')
print('Maps computed at', datetime.now(timezone.utc).isoformat())
