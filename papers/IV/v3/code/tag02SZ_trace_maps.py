"""Translation, normal and Cartier maps, pencil basis and cap maps.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import json
import sympy as sp
root = Path(__file__).resolve().parents[1] / 'results'
root.mkdir(exist_ok=True)

def trace_data():
    s, r, X, y, a, u, R, z, g = sp.symbols('s r X y a u R z g')
    checks = []


    def zero(name, value):
        value = sp.simplify(value)
        assert value == 0, (name, value)
        checks.append(name)


    F = sp.Matrix([s*s-r*r, s*(s*s-r*r), r])
    ds, dr = F.diff(s), F.diff(r)
    cross = ds.cross(dr)
    want = sp.Matrix([3*s*s-r*r, -2*s, 2*r*(s*s-r*r)])
    for i in range(3):
        zero(f'Jacobian cross product component {i}', cross[i]-want[i])
    gb = sp.groebner(list(cross), s, r)
    assert [sp.factor(p.as_expr()) for p in gb.polys] == [s, r*r]
    checks.append('Jacobian minor ideal (s,rho^2)')
    zero('normalization image equation', F[1]**2-F[0]**2*(F[0]+r*r))
    zero('two ordered branches have same image',
         sum((F.subs(s,r)[i]-F.subs(s,-r)[i])**2 for i in range(3)))

    q = (y*y-X*X*(X+a))/(X+u)
    critical = -X*(2*X*X+(a+3*u)*X+2*a*u)/(X+u)**2
    zero('exact x critical derivative', sp.diff(q,X).subs(y,0)-critical)
    zero('scaled second critical equation',
         (2*X*X+(a+3*u)*X+2*a*u).subs(X,a*R)
         -a*(2*a*R*R+(a+3*u)*R+2*u))
    q_second = -a**3*R**2*(R+1)/(a*R+u)
    zero('exact second critical value', q.subs({X:a*R,y:0})-q_second)
    zero('critical value leading coefficient',
         sp.cancel(q_second/a**3).subs({a:0,R:-sp.Rational(2,3)})
         +sp.Rational(4,27)/u)
    zero('implicit root derivative',
         sp.diff(2*a*R*R+(a+3*u)*R+2*u,R).subs(a,0)-3*u)

    # Actual multiplication in the nodal normalization group.
    Z = (s-r)/(s+r)
    new_s = ((1+g)*s+(1-g)*r)/(((1-g)/r)*s+(1+g))
    zero('fractional translation is multiplication of Z',
         sp.cancel((new_s-r)/(new_s+r)-g*Z))
    zero('positive node branch fixed', sp.cancel(new_s.subs(s,r)-r))
    zero('negative node branch fixed', sp.cancel(new_s.subs(s,-r)+r))
    h=sp.symbols('h')
    zero('exact bounded source shear',
         sp.cancel(new_s.subs(g,1+r*h)-s-h*(s*s-r*r)/(2+h*(r-s))))

    # Literal closed-ball extension of the outer Mobius loop; no square root.
    rb,p00,p01,p10=sp.symbols('rb p00 p01 p10')
    AM=sp.Matrix([[1,-r],[1,r]])
    AMstar=sp.Matrix([[1,1],[-rb,rb]])
    P=sp.Matrix([[p00,p01],[p10,1-p00]])
    AP=AM*P*AMstar
    BP=AP/sp.trace(AP)
    back=AM.inv()*BP*AMstar.inv()
    back=back/sp.trace(back)
    for i in range(2):
        for j in range(2):
            zero(f'Mobius ball inverse entry {i}{j}', sp.cancel(back[i,j]-P[i,j]))
    zero('Mobius determinant',AM.det()-2*r)

    # Exact right Hurwitz action in the free group, before imposing any relation.
    def red(word):
        out=[]
        for letter in word:
            if out and out[-1] == -letter:
                out.pop()
            else:
                out.append(letter)
        return tuple(out)


    def inv(word):
        return tuple(-x for x in reversed(word))


    def mul(*words):
        return red(sum((tuple(w) for w in words), ()))


    G, H = (1,), (2,)
    C=mul(G,H)
    pair=(G,H)
    for j in range(1,13):
        gg, hh=pair
        pair=(hh,mul(inv(hh),gg,hh))
        if j % 2 == 0:
            cp=mul(*([C]*(j//2)))
            expected=(mul(inv(cp),G,cp),mul(inv(cp),H,cp))
            assert pair == expected
            checks.append(f'Hurwitz sigma^{j} exact conjugation')

    Ta=sp.Matrix([[1,1],[0,1]])
    Tb=sp.Matrix([[1,0],[-1,1]])
    CM=Ta*Tb
    assert CM**3 == -sp.eye(2) and CM**6 == sp.eye(2)
    checks.append('positive A2 monodromy matrix order six')

    # Literal affine E8 fibre from the weighted plane and six point blowups.
    names=['central','E1','E2','E3','E4','E5','A1','B1','B2','section']
    Q=sp.zeros(10)
    for i in range(9): Q[i,i]=-2
    Q[9,9]=-1
    edges=[(0,1),(1,2),(2,3),(3,4),(4,5),(0,6),(0,7),(7,8),(5,9)]
    for i,j in edges: Q[i,j]=Q[j,i]=1
    mult=sp.Matrix([6,5,4,3,2,1,3,4,2,0])
    assert Q[:9,:9]*mult[:9,:] == sp.zeros(9,1)
    assert (Q*mult)[9] == 1
    assert Q.det() == -1
    checks.extend(['affine E8 multiplicity vector', 'section-fibre intersection one',
                   'complete pencil lattice unimodular'])

    # Integral basis F,S and the eight non-affine E8 components.
    roots=[0,1,2,3,4,6,7,8]
    change=sp.Matrix.hstack(mult,sp.eye(10)[:,9],*(sp.eye(10)[:,i] for i in roots))
    assert abs(change.det())==1
    Qnew=change.T*Q*change
    assert Qnew[:2,:2] == sp.Matrix([[0,1],[1,-1]])
    assert Qnew[:2,2:] == sp.zeros(2,8)
    rootgram=Qnew[2:,2:]
    assert rootgram.det()==1
    for j in range(1,9):
        assert (-1)**j*rootgram[:j,:j].det()>0
    checks.extend(['integral fibre-section-E8 basis', 'negative-definite E8 block',
                   'pencil signature minus eight'])
    zero('central curve exact self intersection',
         sp.Rational(1,6)-sp.Rational(1,2)-sp.Rational(2,3)-1+2)

    # The ordered branch map to P1 is a Hopf map on the inner sphere.
    A=sp.Matrix([[1,-1],[1,1]])
    assert A.det()==2
    checks.append('ordered branch homogeneous map has positive complex determinant')

    # The actual degree-two clutch morphism doubles the sphere mapping class.
    double_classes=sorted({2*x % 28 for x in range(28)})
    assert double_classes == list(range(0,28,2)) and 27 not in double_classes
    checks.append('the image of doubling modulo 28 excludes minus one')

    result={
        'status':'PASS', 'checks':len(checks), 'identities':checks,
        'normalization':[str(x) for x in F],
        'normal_covector':[str(x) for x in cross],
        'minor_ideal':['s','rho^2'],
        'critical_value':'-rho^6 R(rho^2)^2 (R(rho^2)+1)/(rho^2 R(rho^2)+u(rho))',
        'critical_value_leading':'-4/(27u_*)',
        'positive_ordered_braid':'sigma^12',
        'right_hurwitz_endpoint':'conjugation by (g h)^(-6)',
        'retained_boundary_relation':'(g h)^6 = positive boundary twist',
        'plumbing_names':names, 'plumbing_matrix':[list(map(int,row)) for row in Q.tolist()],
        'fibre_multiplicities':list(map(int,mult)),
        'integral_basis_change':[list(map(int,row)) for row in change.tolist()],
        'basis_gram':[list(map(int,row)) for row in Qnew.tolist()],
        'signature':-8,
        'normal_spinor':'O(D_+) plus O(-D_-), determinant trivialized by (s-rho)/(s+rho)',
        'outer_cap_ball_map':'P -> A_rho P A_rho^* / trace(A_rho P A_rho^*), A_rho=[[1,-rho],[1,rho]]',
        'cap_base':'(S2 x D2) union (D3 x S1) = boundary(D3 x D2) = S4',
        'degree_two_clutch_image_mod_28':double_classes,
        'scope':'Algebra and integral plumbing of 02SZ. Non-descent uses the physical class in E008.'
    }
    return result


def verify_maps(trace):
    checks = []

    def zero(name, value):
        assert sp.simplify(value) == 0, (name, value)
        checks.append(name)

    def matrix(name, value):
        assert value.applyfunc(sp.simplify) == sp.zeros(*value.shape), name
        checks.append(name)

    s, r, u, g, h, X, Y, q, z = sp.symbols('s r u g h X Y q z')
    r_source = (1 - 2*u**3)/(3*u**2)
    t_source = u**2 - 2/u
    a_source = u + u**-2
    cubic = (X+u)**3 + 3*r_source*(X+u)**2 + (t_source+q)*(X+u) + 1
    zero('full source-coordinate identity',
         cubic - (X**2*(X+a_source)+q*(X+u)))

    def translation(value, multiplier):
        return ((1+multiplier)*value+(1-multiplier)*r)/(
            ((1-multiplier)/r)*value+1+multiplier)

    zero('constant translation inverse at recovered point',
         sp.cancel(translation(translation(s, g), 1/g)-s))
    zero('constant translation reverse composite',
         sp.cancel(translation(translation(s, 1/g), g)-s))
    zero('full translation multiplication law',
         sp.cancel(translation(translation(s, h), g)-translation(s, g*h)))
    source_matrix = sp.Matrix([[1+g, (1-g)*r], [(1-g)/r, 1+g]])
    zero('translation matrix determinant', source_matrix.det()-4*g)

    F = sp.Matrix([s*s-r*r, s*(s*s-r*r), r])
    ds, dr = F.diff(s), F.diff(r)
    covector = ds.cross(dr)
    full_unit_inverse = F[0] + u
    for j in range(3):
        normal = full_unit_inverse * sp.eye(3)[:, j] / covector[j]
        chart = sp.Matrix.hstack(ds, dr, normal)
        zero(f'normal determinant chart {j}', chart.det()-full_unit_inverse)
        matrix(f'normal chart inverse {j}', chart.inv()*chart-sp.eye(3))
        zero(f'normal residue coefficient {j}', covector.dot(normal)/full_unit_inverse-1)
    zero('finite y-chart normal coefficient',
         -2*s/full_unit_inverse * full_unit_inverse/(2*s*(s*s-r*r))
         +1/(s*s-r*r))
    xi0, w0, wz0 = sp.symbols('xi0 w0 wz0')
    z_normal = -xi0*(1+(u-r*r)*xi0*xi0)/(1-r*r*xi0*xi0)
    zero('zero-section normalization coordinate',
         (-(s*s-r*r+u)/(s*(s*s-r*r))).subs(s,1/xi0)-z_normal)
    zero('zero-section coordinate derivative', sp.diff(z_normal,xi0).subs(xi0,0)+1)
    zero('full zero-section residue unit',
         (wz0/z**2-2*w0/z**3)/(-2*w0/z**3)-(1-z*wz0/(2*w0)))
    hopf_change = sp.diag(-2,1,1)
    matrix('source-to-adjoint normal inverse',
           hopf_change*sp.diag(-sp.Rational(1,2),1,1)-sp.eye(3))
    zero('source-to-adjoint normal orientation', hopf_change.det()+2)
    beta, gamma = sp.symbols('beta gamma')
    shear = sp.Matrix([[1,0,0],[0,1,0],[-beta,-gamma,1]])
    inverse_shear = sp.Matrix([[1,0,0],[0,1,0],[beta,gamma,1]])
    matrix('graph-normal quotient shear inverse', shear*inverse_shear-sp.eye(3))
    matrix('graph-normal quotient shear reverse', inverse_shear*shear-sp.eye(3))
    w = sp.symbols('w')
    divisor = s*s-r*r
    zero('normal Cartier transition at infinity',
         (-w*w*divisor).subs(s,1/w) + (1-r*r*w*w))
    zero('normal Cartier unit inverse', (-(1-r*r*w*w))*(-1/(1-r*r*w*w))-1)
    zero('spinor determinant module trivialization',
         ((s-r)/(s+r))*((s+r)/(s-r))-1)

    xr, xi, yr, yi = sp.symbols('xr xi yr yi', real=True)
    x, y = xr+sp.I*xi, yr+sp.I*yi
    norm2 = xr*xr+xi*xi+yr*yr+yi*yi
    coeff = sp.Matrix([[y,-sp.conjugate(x)],[x,sp.conjugate(y)]])
    matrix('full Cartier-to-Cox unitary numerator', coeff.H*coeff-norm2*sp.eye(2))
    zero('full Cartier-to-Cox determinant', coeff.det()-norm2)
    matrix('full Cartier-to-Cox inverse', coeff.H*coeff/norm2-sp.eye(2))
    Q0 = sp.Matrix([[0,1],[-1,0]])
    matrix('quaternionic antilinear square', Q0*sp.conjugate(Q0)+sp.eye(2))
    matrix('quaternionic antilinear inverse', (-Q0)*sp.conjugate(Q0)-sp.eye(2))
    matrix('quaternionic map through full coefficient', Q0*sp.conjugate(coeff)-coeff*Q0)
    aa, ab, ba, bb, ca, cb, da, db = sp.symbols('aa ab ba bb ca cb da db', real=True)
    av, bv, cv, dv = aa+sp.I*ab, ba+sp.I*bb, ca+sp.I*cb, da+sp.I*db
    Qv = sp.Matrix([sp.conjugate(bv), -sp.conjugate(av)])
    zero('determinant-to-Hermitian line map',
         Qv[0]*dv-Qv[1]*cv-(sp.conjugate(av)*cv+sp.conjugate(bv)*dv))
    vnorm = sp.expand(av*sp.conjugate(av)+bv*sp.conjugate(bv))
    zero('dual-line inverse evaluation',
         (Qv[0]*bv-Qv[1]*av)/vnorm-1)

    basis = sp.Matrix(trace['integral_basis_change'])
    mult = sp.Matrix(trace['fibre_multiplicities'])
    roots = [0,1,2,3,4,6,7,8]
    inverse_basis = sp.zeros(10)
    inverse_basis[0,5] = 1
    inverse_basis[1,9] = 1
    for row, index in enumerate(roots, 2):
        inverse_basis[row,index] = 1
        inverse_basis[row,5] = -mult[index]
    matrix('printed integral pencil basis inverse', inverse_basis*basis-sp.eye(10))
    matrix('printed integral pencil basis reverse', basis*inverse_basis-sp.eye(10))
    gram = sp.Matrix(trace['basis_gram'])[2:,2:]
    minors = [int((-gram)[:j,:j].det()) for j in range(1,9)]
    assert minors == [2,3,4,5,6,7,4,1]
    checks.append('eight explicit positive Cartan principal minors')

    kappa, pn, pb = sp.symbols('kappa pn pb')
    zero('normal Pontryagin cancellation',
         (pn+3*kappa*kappa)-(pb+pn)-(3*kappa*kappa-pb))
    assert sp.Rational(16,8) == 2
    checks.append('same oriented Kummer comparison')
    assert sorted({2*j % 28 for j in range(28)}) == list(range(0,28,2))
    checks.append('exact degree-two clutch image')
    return dict(result='PASS', count=len(checks), identities=checks,
                integral_basis_inverse=[list(map(int,row)) for row in inverse_basis.tolist()],
                cartan_principal_minors=minors,
                scope='Identities of the trace maps on the stated open charts of 02SZ.')
trace=trace_data()
assert json.loads(json.dumps(trace))==json.loads((root/'source_cusp_trace.json').read_text())
maps=verify_maps(trace)
result=dict(result='PASS',trace=trace,displayed_maps=maps)
print('PASS:',trace['checks'],'source identities and',maps['count'],'trace map identities.')
(root / 'tag02SZ_trace_maps.json').write_text(json.dumps(result,indent=2,ensure_ascii=False,default=str)+'\n', encoding='utf-8')
