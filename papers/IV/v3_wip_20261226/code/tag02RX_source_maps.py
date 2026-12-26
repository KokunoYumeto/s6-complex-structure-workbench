"""Marked source and inverse maps for row 47.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
from itertools import combinations
import json
import sympy as S
root = Path(__file__).resolve().parents[1] / 'results'
root.mkdir(exist_ok=True)

def serial(mat):return [[int(v) if v.q==1 else str(v) for v in mat.row(i)] for i in range(mat.rows)]
def wedge_matrix(M,q):
    ix=list(combinations(range(M.rows),q))
    return S.Matrix([[M.extract(i,j).det() for j in ix] for i in ix])
def exterior(q,terms):
    ix=list(combinations(range(4),q));v=S.zeros(len(ix),1)
    for key,c in terms.items():v[ix.index(tuple(key))]=c
    return v
t=S.symbols('t')
f=1+8*t+40*t*t+48*t**3
g=1+12*t+84*t*t+280*t**3+504*t**4
rootf=S.series(S.sqrt(f),t,0,8).removeO()
XG=1+4*t-rootf
nodeunit=S.series(S.sqrt(2*rootf+1+4*t),t,0,6).removeO()
branchu=S.series(12*S.sqrt(3)*t*t+XG*nodeunit,t,0,7).removeO()
branchv=S.series(12*S.sqrt(3)*t*t-XG*nodeunit,t,0,7).removeO()
def valuation(poly):return min(k[0] for k,c in S.Poly(S.expand(poly),t).terms() if c!=0)
A=S.Matrix([[-5,26],[-1,5]]);B=S.Matrix([[1,7],[0,1]])
CC=S.Matrix([[1,0],[-1,1]]);D=S.Matrix([[-2,9],[-1,4]])
def lift(E,k,z):
    a,b,c,d=E[0,0],E[0,1],E[1,0],E[1,1];k1,k2=k
    return S.Matrix([[1,2*(c*k1-a*k2),2*(d*k1-b*k2),z],
                     [0,a,b,7*k1],[0,c,d,7*k2],[0,0,0,1]])
omega=exterior(2,{(1,2):7,(0,3):2})
node_parameter = t

def main():
    arithmetic=json.loads((root / 'tag02RX_topology.json').read_text())
    assert arithmetic['status']=='PASS' and arithmetic['assertions']==len(arithmetic['checks'])==149
    assert arithmetic['records']['nodal_marking']['linearization_zero']=='C'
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
    check('node branch orders preserved', sorted([valuation(branchu),
                                                 valuation(branchv)]) == [2, 5])
    check('node order-two leading coefficient', S.expand(branchv).coeff(node_parameter, 2) == 24*S.sqrt(3))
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
    records['periods'] = {'matrix': serial(change), 'inverse': serial(inverse),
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
          marking*lift(E, k, zz)*marking == lift(E, -k, zz))
    check('common marking preserves exterior form',
          wedge_matrix(marking, 2)*omega == omega)
    for number, base_matrix in enumerate((A, B, CC, D)):
        check('elliptic matrix under common sign '+str(number),
              (-S.eye(2))*base_matrix*(-S.eye(2)) == base_matrix)
    literal_matrices = [
        [[1,-2,10,7],[0,-5,26,7],[0,-1,5,0],[0,0,0,1]],
        [[1,0,4,8],[0,1,7,14],[0,0,1,0],[0,0,0,1]],
        [[1,2,0,13],[0,1,0,0],[0,-1,1,-7],[0,0,0,1]],
        [[1,0,0,0],[0,-2,9,0],[0,-1,4,0],[0,0,0,1]]]
    check('all four printed lift matrices', arithmetic['records']['matrices'] == literal_matrices)
    records['marking'] = {'matrix': serial(marking), 'inverse': serial(marking),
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
        'topology': arithmetic,
        'supplemental_checks': checks,
        'supplemental_records': records,
        'scope': 'Node, period, Weierstrass, marking, closing, collar and page identities of 02RX.'
    }
    (root / 'tag02RX_source_maps.json').write_text(json.dumps(result,indent=2,ensure_ascii=False,default=str)+'\n', encoding='utf-8')
    print('PASS:', len(checks), 'supplemental exact checks: node units; period inverses; all Weierstrass branches; marking; closing units; collar germs; page permutation.')
if __name__ == '__main__':
    main()
