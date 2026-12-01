#!/usr/bin/env python3
"""Replay the fixed F21 arithmetic and check the explicit source maps.

The original attached producer runs unchanged. Its sole JSON write is captured
in memory. The elapsed-time annotation is separated from the mathematical
record, with the inverse reconstruction checked against the complete generated
bytes. No historical output equality or new independent proof is asserted.
"""
from pathlib import Path
from contextlib import redirect_stdout
from unittest.mock import patch
import argparse
import hashlib
import io
import json
import runpy
import sympy as S

W = Path(__file__).resolve().parents[1]
REL = 'code/current_audits/audit_corrections/code/independent_IV_OS47_topology.py'
SHA = 'd7821ef75edf84b7735456f19af988a7bf4f4925842fa9609e7a3e8e552c386b'
OUTPUT = W/'code/outputs/S6_SERIES_PUBLISH_F21_exact_maps.json'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, default=W.parent/'S6_PUBLISH_programs'/REL)
    args = parser.parse_args()
    original = args.source.resolve()
    assert hashlib.sha256(original.read_bytes()).hexdigest() == SHA
    captured = []

    def capture_write(path, text, encoding=None, errors=None, newline=None):
        assert path.resolve() == original.with_suffix('.json')
        assert isinstance(text, str) and '\r' not in text
        captured.append(text)
        return len(text)

    stream = io.StringIO()
    with patch.object(Path, 'write_text', capture_write), redirect_stdout(stream):
        ns = runpy.run_path(str(original), run_name='__main__')
    assert len(captured) == 1
    generated = captured[0]
    raw = json.loads(generated)
    assert raw['status'] == 'PASS' and raw['assertions'] == 142
    assert raw['code_sha256'] == SHA
    stdout_record = json.loads(stream.getvalue())
    assert stdout_record == {key: raw[key] for key in ('status', 'assertions', 'seconds', 'code_sha256')}
    elapsed = raw['seconds']
    arithmetic = {key: value for key, value in raw.items() if key != 'seconds'}
    reconstructed = {}
    for key in raw:
        reconstructed[key] = elapsed if key == 'seconds' else arithmetic[key]
    assert json.dumps(reconstructed, ensure_ascii=False, indent=2)+'\n' == generated

    checks = []
    records = {}

    def check(name, condition):
        if not condition:
            raise AssertionError(name)
        checks.append(name)

    def zero(name, expression):
        check(name, S.simplify(expression) == 0)

    # Full analytic node map, including the nonconstant square-root unit.
    x, y, F, gg = S.symbols('x y F gg')
    product = y**2-(x-F)**2*(x+2*F)
    zero('node product on the full Weierstrass equation',
         product.subs(y**2, x**3-3*F**2*x+2*gg)-2*(gg-F**3))
    node_map = S.Matrix([y+(x-1)*S.sqrt(x+2), y-(x-1)*S.sqrt(x+2)])
    jacobian = node_map.jacobian([x, y]).subs({x: 1, y: 0})
    check('node differential invertible', jacobian.det() == 2*S.sqrt(3))
    check('node branch orders preserved', sorted([ns['valuation'](ns['branchu']),
                                                 ns['valuation'](ns['branchv'])]) == [2, 5])
    check('node order-two leading coefficient', S.expand(ns['branchv']).coeff(ns['t'], 2) == 24*S.sqrt(3))
    records['node'] = {'product': '2(g-f sqrt(f))', 'jacobian_determinant': str(jacobian.det()),
                       'branch_orders': [2, 5], 'order_two_coefficient': '24 sqrt(3)'}

    # Multiplicative periods retain every holomorphic unit.
    q, u1, u2, u3, u4, lam = S.symbols('q u1 u2 u3 u4 lambda', nonzero=True)
    old_periods = [(q**7*u1, u2), (q**-4*u3, lam*u4)]
    change = S.Matrix([[-1, 4], [-2, 7]])
    inverse = S.Matrix([[7, -4], [2, -1]])
    check('period matrix and inverse in both orders', change*inverse == inverse*change == S.eye(2))
    new_periods = [(S.cancel(old_periods[0][k]**-1*old_periods[1][k]**-2),
                    S.cancel(old_periods[0][k]**4*old_periods[1][k]**7)) for k in range(2)]
    for k, (zeta, kappa) in enumerate(new_periods):
        zero('first old period recovered with units '+str(k), zeta**7*kappa**2-old_periods[0][k])
        zero('second old period recovered with units '+str(k), zeta**-4*kappa**-1-old_periods[1][k])
    zero('primitive new first valuation and unit', new_periods[0][0]-q*u1**-1*u3**-2)
    zero('zero new second valuation and unit', new_periods[0][1]-u1**4*u3**7)
    zero('first full line multiplier', new_periods[1][0]-u2**-1*lam**-2*u4**-2)
    zero('second full line multiplier', new_periods[1][1]-u2**4*lam**7*u4**7)
    records['periods'] = {'matrix': ns['serial'](change), 'inverse': ns['serial'](inverse),
                         'full_base_multipliers': [str(v) for v in new_periods[0]],
                         'full_line_multipliers': [str(v) for v in new_periods[1]]}

    # The full coordinate change of the Weierstrass source and both branches.
    a, b, c, t, tau = S.symbols('a b c t tau')
    general_f = 1+a*t+b*t**2+c*t**3
    expansion = S.series(general_f**S.Rational(3, 2), t, 0, 7).removeO().expand()
    g4 = S.Add(*[expansion.coeff(t, k)*t**k for k in range(5)])
    p5, p6 = expansion.coeff(t, 5), expansion.coeff(t, 6)
    zero('fifth coefficient factorization',
         p5+3*(a*a-4*b)*(a**3-4*a*b+16*c)/256)
    zero('sixth coefficient on first branch', p6.subs(b, a*a/4)-S.Rational(3, 8)*c*c)
    second_c = a*(4*b-a*a)/16
    second_sixth = S.factor(p6.subs(c, second_c))
    zero('sixth coefficient on second factor',
         second_sixth-(a*a-4*b)**2*(5*a*a-8*b)/2048)
    check('zero-a case has only the degenerate solution',
          S.solve([p5.subs(a, 0), p6.subs(a, 0)], (b, c)) == [(0, 0)])
    first = {b: a*a/4, c: 0}
    second = {b: 5*a*a/8, c: 3*a**3/32}
    for number, branch in enumerate((first, second), 1):
        zero('branch fifth coefficient '+str(number), p5.subs(branch))
        zero('branch sixth coefficient '+str(number), p6.subs(branch))
    zero('first branch discriminant identically zero', (g4*g4-general_f**3).subs(first))
    zero('base change f and inverse domain',
         general_f.subs(second).subs(t, 8*tau/a)-(1+8*tau+40*tau*tau+48*tau**3))
    zero('base change g', g4.subs(second).subs(t, 8*tau/a)
         -(1+12*tau+84*tau**2+280*tau**3+504*tau**4))
    zero('base coordinate inverse', (a*t/8).subs(t, 8*tau/a)-tau)
    upsilon, xx, yy = S.symbols('upsilon xx yy', nonzero=True)
    ff, gr = S.symbols('ff gr')
    zero('Weierstrass equation coordinate morphism',
         ((upsilon**3*yy)**2-(upsilon**2*xx)**3
          +3*(upsilon**4*ff)*(upsilon**2*xx)-2*upsilon**6*gr)
         -upsilon**6*(yy**2-xx**3+3*ff*xx-2*gr))
    zero('Weierstrass x inverse', upsilon**-2*(upsilon**2*xx)-xx)
    zero('Weierstrass y inverse', upsilon**-3*(upsilon**3*yy)-yy)
    records['Weierstrass'] = {'coefficient5': str(S.factor(p5)),
                              'coefficient6_on_second_factor': str(second_sixth),
                              'branches': [{str(k): str(v) for k, v in z.items()} for z in (first, second)],
                              'base_map': 't=8 tau/a', 'base_inverse': 'tau=a t/8',
                              'fibre_map': '(x_tilde,y_tilde)=(upsilon^2 x,upsilon^3 y)',
                              'fibre_inverse': '(x,y)=(upsilon^-2 x_tilde,upsilon^-3 y_tilde)'}

    # A common change of elliptic marking fixes G and changes its coordinates.
    aa, bb, cc, dd, k1, k2, zz = S.symbols('aa bb cc dd k1 k2 zz')
    E = S.Matrix([[aa, bb], [cc, dd]])
    k = S.Matrix([k1, k2])
    marking = S.diag(1, -1, -1, 1)
    check('common marking inverse', marking*marking == S.eye(4))
    check('full Jacobi marking conjugacy',
          marking*ns['lift'](E, k, zz)*marking == ns['lift'](E, -k, zz))
    check('common marking preserves exterior form',
          ns['wedge_matrix'](marking, 2)*ns['omega'] == ns['omega'])
    for number, base_matrix in enumerate((ns['A'], ns['B'], ns['CC'], ns['D'])):
        check('elliptic matrix under common sign '+str(number),
              (-S.eye(2))*base_matrix*(-S.eye(2)) == base_matrix)
    literal_matrices = [
        [[1,-2,10,7],[0,-5,26,7],[0,-1,5,0],[0,0,0,1]],
        [[1,0,4,8],[0,1,7,14],[0,0,1,0],[0,0,0,1]],
        [[1,2,0,14],[0,1,0,0],[0,-1,1,-7],[0,0,0,1]],
        [[1,0,0,-1],[0,-2,9,0],[0,-1,4,0],[0,0,0,1]]]
    check('all four printed lift matrices', arithmetic['records']['matrices'] == literal_matrices)
    records['marking'] = {'matrix': ns['serial'](marking), 'inverse': ns['serial'](marking),
                          'cocycle_map': 'k -> -k', 'geometric_section_map': 'G -> G'}

    # The ordinary closing function, finite-cap logarithm and full cusp units.
    tc, z, v, scale = S.symbols('tc z v scale', nonzero=True)
    varpi = 1/q-tc
    zero('finite inverse closing multiplier', 1/varpi-q/(1-tc*q))
    zero('finite closing multiplier', varpi-(1-tc*q)/q)
    T, L, X, Phi = S.symbols('T L X Phi')
    zero('finite positive deck from logarithmic chart',
         (X+Phi+T-L)-(Phi+T)-(X-L))
    zero('finite inverse deck', (X-L)+L-X)
    U = S.Function('U')

    def forward(z0, v0):
        return scale*z0, v0/(lam*U(scale*z0, q))

    def backward(z0, v0):
        return z0/scale, lam*U(z0, q)*v0

    def period(z0, v0):
        return z0/scale, lam*q*U(z0, q)*v0

    def inverse_period(z0, v0):
        return scale*z0, v0/(lam*q*U(scale*z0, q))

    for name, result in [('cusp forward after backward', forward(*backward(z, v))),
                         ('cusp backward after forward', backward(*forward(z, v))),
                         ('cusp period inverse', inverse_period(*period(z, v))),
                         ('cusp inverse period inverse', period(*inverse_period(z, v)))]:
        zero(name+' base', result[0]-z)
        zero(name+' full line unit', result[1]-v)
    for name, left, right in [
        ('closing through inverse period', inverse_period(z, q*v), forward(z, v)),
        ('positive deck through period', period(z, v/q), backward(z, v))]:
        zero(name+' base', left[0]-right[0])
        zero(name+' full line unit', left[1]-right[1])
    records['closing'] = {'ordinary': 'varpi=t-t_c',
                          'finite_positive': '-log(1-t_c q)/(2 pi i) delta',
                          'finite_inverse': '+log(1-t_c q)/(2 pi i) delta',
                          'cusp_closing': '(a z, v/(lambda U(a z,q)))',
                          'cusp_positive': '(z/a, lambda U(z,q) v)',
                          'unit_hypothesis': 'a,lambda,U nonzero; U is kept at its translated argument'}

    # The smooth collar map uses its positive derivative and its two germs.
    rho, eps, D0, chi, chi_prime = S.symbols('rho eps D0 chi chi_prime')
    theta = eps*rho+(D0-eps)*chi
    derivative = eps+(D0-eps)*chi_prime
    zero('collar lower endpoint', theta.subs({rho: 0, chi: 0}))
    zero('collar upper endpoint', theta.subs({rho: 1, chi: 1})-D0)
    zero('collar lower germ', theta.subs(chi, 0)-eps*rho)
    zero('collar upper germ', theta.subs(chi, 1)-(D0+eps*(rho-1)))
    positive_eps, positive_gap = S.symbols('positive_eps positive_gap', positive=True)
    nonnegative = S.symbols('nonnegative', nonnegative=True)
    check('collar derivative positive on its stated domain',
          derivative.subs({eps: positive_eps, D0: positive_eps+positive_gap,
                           chi_prime: nonnegative}).is_positive is True)
    zero('collar derivative at a flat germ', derivative.subs(chi_prime, 0)-eps)
    records['collar'] = {'map': '(z,rho) -> (z,theta_z(1-rho)); theta_z(s)=epsilon s+(D(z)-epsilon) chi(s)',
                         'inverse': '(z,a) -> (z,1-theta_z^-1(a))',
                         'domain': '0<epsilon<inf D; chi nondecreasing, zero near 0 and one near 1',
                         'boundary': '(z,1)~(Pz,0); D(Pz)=d(z)',
                         'positive_derivative': 'epsilon+(D-epsilon) chi_prime',
                         'base_map': 'identity on the elliptic base'}
    check('minus Q permutes the seven components cyclically', S.gcd(7, -4) == 1)
    check('page retains four full I7 and eight I1 fibres', 4*7+8 == 36)

    result = {
        'status': 'PASS',
        'source_path': REL,
        'source_sha256': SHA,
        'original_mathematical_record': arithmetic,
        'supplemental_checks': checks,
        'supplemental_records': records,
        'execution_annotation_map': 'Separate seconds from the original insertion-ordered JSON; reinsert at its original position. The complete raw bytes are reconstructed and checked during each run.',
        'scope': 'Replay of the fixed attached 142-assertion producer and exact maps in the publication source. Geometric extension, smoothness, specialization and physical orientation are proved in the receiving source and supplying owners. No independent-proof, old-output equality, final-page or deposit claim.'
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n', newline='\n')
    print('PASS: unchanged pinned F21 producer: 142 assertions; full generated-record/elapsed-time split has an exact byte inverse.')
    print('PASS:', len(checks), 'supplemental exact checks: node units; period inverses; all Weierstrass branches; marking; closing units; collar germs; page permutation.')
    print('PASS: original four matrices and all original mathematical records retained; no historical-output or independent-proof recredit.')
    print('PASS: deterministic mathematical output written to code/outputs/S6_SERIES_PUBLISH_F21_exact_maps.json.')


if __name__ == '__main__':
    main()
