#!/usr/bin/env python3
"""Theorem 23.2. Comparison of primitive and physical period coordinates.

The two line calculations use oriented elliptic bases that may differ
by a sign and a shear. Compare the support, the two adjacent triangles,
the degrees and the characters after transporting those bases.
"""
from pathlib import Path
from hashlib import sha256
import json
import sympy as S

LANE = Path('computations/order_three')
paths = {
    'tate': Path('code/III/manifolds_c3_tate_markings.json'),
    'ah': Path('computations/inputs/fourfolds_D2_c3_AH.json'),
    'marked': Path('computations/inputs/order_three.json'),
}
data = {k: json.loads(p.read_text()) for k, p in paths.items()}
marked = {}
for row in data['marked']['patterns']:
    key = (row['OS'], row['profile'], row['a'], row['b'], row['zero'])
    marked.setdefault(key, row)
ah = {tuple(row['key']): row for row in data['ah']['rows']}
x, y, j, t1, t2 = S.symbols('x y j t1 t2', integer=True)
e1, e2, zero = S.Matrix([1, 0]), S.Matrix([0, 1]), S.zeros(2, 1)
vertices = [e1, -e1 + e2, zero, e2]
signs = [1, 1, -1, -1]
records = []

def entries(matrix):
    return [[int(v) for v in row] for row in matrix.tolist()]

def eval_poly(poly, vector):
    return S.expand(poly.subs({x: vector[0], y: vector[1]}, simultaneous=True))

for tate_row in data['tate']:
    key = tuple(tate_row['key'])
    row = marked[key]
    a, b = row['a'], row['b']
    markedlocals = {q['site']: q for q in row['locals']}
    ahlocals = {q['site']: q for q in ah[key]['local']}
    for tate_local in tate_row['local']:
        site = tate_local['site']
        loc = markedlocals[site]
        T = S.Matrix(loc['T'])
        basis = S.eye(4)
        basis[:2, :2] = S.Matrix.hstack(S.Matrix(loc['u']), S.Matrix(loc['v']))
        tate_basis = S.Matrix(tate_local['basis'])
        change = basis.inv() * tate_basis
        inverse = change.inv()
        eps, shear = int(change[0, 0]), int(change[0, 1])
        expected = S.eye(4)
        expected[:2, :2] = S.Matrix([[eps, shear], [0, eps]])
        assert abs(eps) == 1 and change == expected
        assert change * inverse == inverse * change == S.eye(4)
        assert tate_basis.inv() * T * tate_basis == S.Matrix(tate_local['adapted_monodromy'])
        n, h, rho = tate_local['valuations']
        kap = loc['kappa']
        assert n == loc['nu'] and h == -eps * kap
        P = S.Matrix([[n, b * kap], [-a * kap, rho]])
        P_tate = S.Matrix(tate_local['period_matrix'])
        reflection = S.diag(eps, 1)
        assert P_tate == reflection * P * reflection
        rec = {'key': key, 'site': site, 'basis_primitive_from_tate': entries(change),
               'basis_tate_from_primitive': entries(inverse), 'epsilon': eps,
               'shear': shear, 'nu': n, 'kappa': kap,
               'tate_H': h, 'tate_R': rho}
        previous = ahlocals[site]
        if tate_local['zero']:
            K = S.Matrix(loc['K'])
            assert P == S.Matrix(loc['C'])
            fan = P_tate * reflection
            fan_inverse = reflection * P_tate.inv()
            assert fan == reflection * P
            assert fan * fan_inverse == fan_inverse * fan == S.eye(2)
            psi = -a * rho * x*x - 2*a*b*h*x*y + b*n*y*y + a*x
            assert S.expand(psi - S.sympify(previous['support'],
                                          locals={'x': x, 'y': y})) == 0
            coords = fan * S.Matrix([t1, t2])
            pullback = eval_poly(psi, coords)
            target = -(S.Matrix([[t1, t2]]) * K * S.Matrix([t1, t2]))[0]
            target += a * eps * (n*t1 + b*kap*t2)
            assert S.expand(pullback - target) == 0
            physical_difference = sum(sign * eval_poly(psi, v)
                           for sign, v in zip(signs, vertices))
            transported_wall = sum(sign * eval_poly(psi, fan*v)
                                   for sign, v in zip(signs, vertices))
            line_degree = -int(transported_wall)
            assert line_degree == previous['doubled_curve_degree']
            assert line_degree == 2*a*(n-b*kap) == 2*loc['alpha_C']
            assert line_degree//2 % 3 == previous['alpha_mod_p']
            assert all(c % 3 == 0 for c in previous['endpoint_exponents'])
            k = b*kap
            A = a*(n-k)
            denominator = n*(k-n)
            residue = A**3*k**2*pow(denominator, -1, 9) % 9
            assert residue == 0 and k*k % 9 == 0
            rec.update({'jordan_to_physical': entries(fan),
                        'fan_inverse': entries(fan_inverse),
                        'physical_unit_difference': int(physical_difference),
                        'transported_vector_wall': int(transported_wall),
                        'prescribed_line_degree': line_degree,
                        'whole_circle_tangent_weights': [-k, k],
                        'Q3_restriction_coefficient_mod9': int(A**3*k*k % 9),
                        'Q3_localized_contribution_mod9': int(residue)})
            print('CUSP', key, 'site', site, 'epsilon', eps, 'shear', shear,
                  'FAN', entries(fan), 'INV', entries(fan_inverse),
                  'PHYSICAL_UNIT_DIFFERENCE', int(physical_difference), 'DEGREE', line_degree,
                  'TANGENT', [-k, k], 'Q3_MOD9', residue, flush=True)
        else:
            tate_primitive = S.Matrix(previous['primitive_period'])
            d0 = S.gcd(n, a*kap)
            n0 = n // int(d0)
            primitive = S.Matrix([n0, -a*kap//int(d0)])
            transported = reflection * tate_primitive
            tau = int(transported[0] / primitive[0])
            assert abs(tau) == 1 and transported == tau*primitive
            alpha, beta = previous['period_coefficients']
            assert alpha == eps*tau*d0 and beta == tau*b*kap//n0
            N = S.Rational(a*n, int(d0)**2)
            marked_support = -N*j*j + N*d0*j
            tate_psi = S.sympify(previous['integral_support'], locals={'j': j})
            assert S.expand(tate_psi - marked_support.subs(j, tau*j)
                            - a*tau*n0*(eps-1)*j) == 0
            rec.update({'primitive_sign': tau,
                        'primitive_from_tate': entries(transported),
                        'primitive': entries(primitive),
                        'rank_one_coordinate_forward': tau,
                        'rank_one_coordinate_inverse': tau,
                        'integral_gauge_exponent': int(a*n0*(eps-1)),
                        'scalar_isotropy': n0})
            if n0 % 3 == 0:
                assert n0 == 3
                sigma = pow(a*kap, -1, 3)
                w = previous['normal_weight_mod_p']
                assert w == -eps*sigma % 3
                assert sorted([w, -w % 3]) == sorted([sigma, -sigma % 3])
                rec['tate_normal_weight'] = w
                rec['specified_normal_pair_mod3'] = [-sigma % 3, sigma]
        records.append(rec)
        print('BASIS', key, site, entries(change), 'INVERSE', entries(inverse), flush=True)

assert len(records) == data['ah']['adapted_matrix_checks'] == 27
assert len(marked) == len(data['tate']) == len(data['ah']['rows']) == 7
assert len(data['ah']['patterns']) == 8
assert data['ah']['full_four_row_hnf_checks'] == 14
assert len(data['ah']['finite_normal_checks']) == 3
assert len(data['ah']['original_choice_checks']) == 2
output = {'scope': 'Period bases and transported line supports in Theorem 23.2.',
          'input_sha256': {k: sha256(p.read_bytes()).hexdigest()
                           for k, p in paths.items()},
          'records': records,
          'counts': {'initial_rows': 7, 'patterns': 8, 'adapted_maps': 27,
                     'hnf_records': 14, 'finite_rows': 3,
                     'original_choices': 2}}
target = LANE / 'order_three_periods.json'
with target.open('x') as stream:
    json.dump(output, stream, indent=2)
    stream.write('\n')
print('ALL_27_MAPS_AND_7_PRESCRIBED_WALLS_PASS', flush=True)
print('SAVED', target, sha256(target.read_bytes()).hexdigest(), flush=True)
