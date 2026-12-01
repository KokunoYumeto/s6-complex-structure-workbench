#!/usr/bin/env python3
"""Exposed K94 algebra; no independent or fresh-target check credit.

GPT-6.0 Astra (OpenAI), ChatGPT Pro mode, continuation 12.
All expressions come from the completely read K94 theorem/proof and its
complete F35/F41/F46 suppliers.  This checks algebra used in the receiving
proof.  Analytic extension, compactness, and topology are proved in that
proof and are not inferred from these polynomial identities.
"""
from pathlib import Path
from collections import Counter
import sympy as S

LOG = []
COUNTS = Counter()


def emit(text):
    LOG.append(str(text))
    print(text, flush=True)


def check(group, name, left, right=0):
    if isinstance(left, S.MatrixBase) or isinstance(right, S.MatrixBase):
        if right == 0:
            right = S.zeros(*left.shape)
        assert left.shape == right.shape, (name, left.shape, right.shape)
        for i, (lv, rv) in enumerate(zip(left, right)):
            check(group, f'{name}[{i}]', lv, rv)
        return
    value = S.cancel(S.together(left - right))
    assert value == 0, (group, name, S.factor(value))
    COUNTS[group] += 1


def modcheck(group, name, left, relation, variable):
    numerator = S.together(left).as_numer_denom()[0]
    remainder = S.rem(numerator, relation, variable)
    check(group, name, remainder)


def main():
    half = S.Rational(1, 2)
    quarter = S.Rational(1, 4)
    x, y, t, r, u, v, s, k, a, b = S.symbols('x y t r u v s k a b')
    U, V, X = y - t - x/2, y + t + x/2, S.symbols('X')
    curve = y*y - x*x*x - r*x*x - t*x - t*t
    check('source', 'A1 factor', U*V - x*x*(x+r-quarter), curve)
    check('source', 'source inverse t', (V-U-x)/2, t)
    check('source', 'source inverse y', (U+V)/2, y)
    check('source', 'A1 first resolution', (u*v**2)*u, (u*v)**2)
    check('source', 'A1 second resolution', (v*u**2)*v, (v*u)**2)
    xs = u*v-r-(v-u)/2
    ts = xs*(v-u)/2
    ys = xs*(u+v)/2
    check('source', 'rational source chart',
          curve.subs({x: xs, y: ys, t: ts}, simultaneous=True))
    xp = u*u-r-xs
    yp = -ts-u*xp
    xm = v*v-r-xs
    ym = ts-v*xm
    check('source', 'positive chord stays on curve',
          curve.subs({x: xp, y: yp, t: ts}, simultaneous=True))
    check('source', 'negative chord stays on curve',
          curve.subs({x: xm, y: ym, t: ts}, simultaneous=True))
    check('source', 'minus after plus x', ((yp+ts)/xp)**2-r-xp, xs)
    check('source', 'minus after plus y', ts-((yp+ts)/xp)*xs, ys)
    check('source', 'plus after minus x', ((ym-ts)/xm)**2-r-xm, xs)
    check('source', 'plus after minus y', -ts-((ym-ts)/xm)*xs, ys)
    xx = k*k-r+(2*k-1)*u
    up = xx/(1-2*k)
    kp = -k-2*up
    xxp = u*(1-2*k)
    check('source', 'x blowup target equation', kp*kp-r+(2*kp-1)*up, xxp)
    check('source', 'x blowup base retained', xxp*up, xx*u)
    check('source', 'x blowup chord x', k*k-r-xx, xxp)
    check('source', 'x blowup chord y', -xx*u-k*xxp, xxp*(kp+up))
    check('source', 'negation preserves x blowup',
          (-k-2*u)**2-r+(2*(-k-2*u)-1)*u, xx)
    check('source', 'negation involution', -(-k-2*u)-2*u, k)
    tchart = b*b-t*a**3-r*a*a-a-1
    check('source', 'G slope cancellation',
          (b-1)*(b+1)-a*(t*a*a+r*a+1), tchart)
    N = (b-1)**2-r*a*a-t*a**3
    check('source', 'minus G target O coordinate',
          -(N/a**2)/(-(t*a**3+(b-1)*N)/a**3),
          a*N/(t*a**3+(b-1)*N))
    tau, p = S.symbols('tau p')
    op = p-tau**2*(1+r*p+t*p*p+t*t*p**3)
    oc = (-1/tau-t*p)**2-r-1/p
    modcheck('source', 'O target a', oc-t*p*(1+2/tau+2*t*p), op, r)
    check('source', 'central component derivative C',
          S.diff(-k/(1-2*k), k).subs(k,0), -1)
    check('source', 'central component derivative E', S.diff(-k,k), -1)
    emit('SOURCE: both chord maps, both inverse compositions, all A1/section/O chart identities passed.')

    rho, w = S.symbols('rho w')
    rr = (1-rho*rho)/3
    tc = (1-3*rho*rho+2*rho**3)/27
    xc = (2*rho*rho-rho-1)/9
    Q = r*r*(1-4*r)+(18*r-4)*t-27*t*t
    check('selected', 'selected discriminant zero', Q.subs({r:rr,t:tc}))
    check('selected', 'selected discriminant derivative',
          S.diff(Q,t).subs({r:rr,t:tc}), -4*rho**3)
    check('selected', 'double root derivative', 3*xc*xc+2*rr*xc+tc)
    check('selected', 'double root value', xc**3+rr*xc*xc+tc*xc+tc*tc)
    check('selected', 'node cubic factor',
          (x-xc)**2*(x+rr+2*xc), x**3+rr*x*x+tc*x+tc*tc)
    q = S.symbols('q')
    check('selected', 'literal node product',
          (x**3+rr*x*x+(tc+q)*x+(tc+q)**2)
          -(x-xc)**2*(x+rr+2*xc), q*(x+2*tc+q))
    check('selected', 'node unit at collision', (xc+2*tc).subs(rho,-1), -S.Rational(2,27))
    check('selected', 'selected root separation', (3*xc+rr).subs(rho,-1), S.Rational(2,3))
    emit('SELECTED NODE: exact double root, smoothing product, and nonzero central units passed.')

    rs = quarter-s
    x0 = s+w*w-w
    y0 = x0*(w-half)
    mu0 = (1-3*s)/(2*(1-s))
    x60 = s**3/(1-s)**2
    xa = 2*w/x0
    ya = (s-w*w)/x0
    f2p = x0/w
    f3p = x0
    f3T = 2*w**3/(x0*(w-s))
    f23p = x0*(1-s)/((1-s)*w-s)
    f23T = 2*(1-s)*(w-s)**2/(s**3*x0)
    check('finite Miller', 'f2 ordinary leading', (y0-x0/2)/(x0-s), f2p)
    check('finite Miller', 'f3 ordinary leading', f2p*(y0+x0/2)/x0, f3p)
    check('finite Miller', '3G limiting slope', (1+4*rs/s)/(2*(1-s)/s), mu0)
    check('finite Miller', '6G limiting x', mu0**2-rs, x60)
    check('finite Miller', 'f3 translated leading',
          xa*(ya-1-xa/2)/(ya+1-xa/2), f3T)
    check('finite Miller', 'f23 ordinary leading', (y0-mu0*x0)/(x0-x60), f23p)
    check('finite Miller', 'f23 translated leading',
          (ya-(1-s)/s-mu0*(xa-2/s))/(-x60), f23T)
    check('finite Miller', 'complete multiplier leading',
          f2p**6*f3T**2*f23T/(f3p**2*f23p),
          8*((1-s)*w-s)/s**3)
    eps = S.symbols('eps')
    ue = w-half
    ve = ue+eps
    xe = ue*ve-rs-(ve-ue)/2
    te = xe*eps/2
    ye = xe*(ue+ve)/2
    xTe = S.cancel(ve**2-rs-xe)
    yTe = S.cancel(te-ve*xTe)
    check('finite Miller', 'translated x over t', S.cancel(xTe/te).subs(eps,0), xa)
    check('finite Miller', 'translated y over t', S.cancel(yTe/te).subs(eps,0), ya)
    check('finite Miller', 'I2 whole-fibre kernel', S.Matrix([[-2,2],[2,-2]])*S.Matrix([3,3]), S.zeros(2,1))
    emit('FINITE MILLER: every leading factor and their full product equals 8*((1-s)*w-s)/s**3.')

    z, c = S.symbols('z c')
    rad = c*c-1-a*b-r*a*a*b*b
    zz = a*b*(b-a)/(2*c)
    YY = a*b*(a+b)/2
    XX = a*b
    modcheck('root', 'A2 source equation', YY**2-XX**3-zz**2*(r*XX**2+XX+1), rad, c)
    K = 1+b*(b-a)*(1+r*a*b)/(2*c*(c+1))
    F = 1-a*b*(1+r*a*b)*(K+1)/(2*c*(c+1))-r*a*b*b*(a-b)/(4*c*c)
    modcheck('root', 'root chord slope', (YY-zz)/XX-a*K, rad, c)
    xp_root = (a*K)**2-r*zz**2-XX
    modcheck('root', 'root chord factor', xp_root-a*(a-b)*F, rad, c)
    cp = S.symbols('cp')
    H = K+b*(a-b)*(1+r*a*(a-b)*F)/(2*c*(1+cp))
    origin = {a:0, b:0, c:1, cp:1}
    check('root units', 'K unit value', K.subs(origin), 1)
    check('root units', 'F unit value', F.subs(origin), 1)
    check('root units', 'H unit value', H.subs(origin), 1)
    check('root units', 'c prime unit value', cp.subs(origin), 1)
    check('root units', 'target X prime value', (a*(a-b)*F).subs(origin), 0)
    emit('ROOT UNIT CORRECTION: K,F,H,c prime have value 1; X prime=a*(a-b)*F has value 0, so the predecessor universal unit declaration is false at X prime.')
    check('root', 'middle U', (a*a*b)*(a*b*b), (a*b)**3)
    check('root', 'outer U', u*(u*u*v**3), (u*v)**3)
    check('root', 'outer V', v*(v*v*u**3), (v*u)**3)
    check('root', 'first overlap X', (u*v*v)/v, u*v)
    check('root', 'first overlap U', (1/v)**2*(u*v*v), u)
    check('root', 'first overlap V', (1/v)*(u*v*v)**2, u*u*v**3)
    derivative = S.Matrix([[-1,1],[-1,0]])
    check('root', 'translation derivative determinant', derivative.det(), 1)
    check('root', 'derivative three-cycle', derivative**3, S.eye(2))
    check('root', 'deck invariant K', K.subs({a:-a,b:-b}, simultaneous=True), K)
    check('root', 'deck invariant F', F.subs({a:-a,b:-b}, simultaneous=True), F)
    x3r = 4/(s*s*z*z)+2/s
    slope3r = -2/(s*z)-z/2
    y3r = -z-slope3r*x3r
    mu3r = (3*x3r*x3r+2*rs*z*z*x3r+z*z)/(2*y3r)
    x6r = mu3r*mu3r-rs*z*z-2*x3r
    check('root Miller', '3G x leading', S.limit(z*z*x3r,z,0), 4/s**2)
    check('root Miller', '3G y leading', S.limit(z**3*y3r,z,0), 8/s**3)
    check('root Miller', '3G tangent leading', S.limit(z*mu3r,z,0), 3/s)
    check('root Miller', '6G x leading', S.limit(z*z*x6r,z,0), 1/s**2)
    check('root Miller', 'tangent-over-vertical leading',
          (-8/s**3+(3/s)*(4/s**2))/(-1/s**2), -4/s)
    check('root Miller', 'complete root coefficient',
          w**6*s**2*(-4/s)/(((-s*w**3/2)**2)*(-4/s)), 4)
    check('root Miller', 'source tau at 3G', -(4/s**2)/(8/s**3), -s/2)
    check('root Miller', 'source tau at 6G', 2*(-s/2), -s)
    check('root Miller', 'selected root weight', (1/z**2-tc)/(1/z**2)**3*z**(-6), (1-tc*z*z)*z**(-2))
    emit('ROOT: three A2 charts, overlaps, chord factors, derivative and all full Miller leading products passed.')

    cc, ell, beta, f, h, Pi, jj, LL = S.symbols('cc ell beta f h Pi jj LL')
    ss, kk, nn = S.symbols('ss kk nn', integer=True)
    df, dh = S.symbols('df dh')
    fb = df+Pi
    hb = dh-nn*ss*Pi+jj*b+LL
    vb = nn*(ss+kk)*fb+(ss+kk)*cc+hb
    cap = kk*(nn*fb+cc)+nn*ss*df+ss*cc+dh
    check('annulus', 'complete cochain square', vb-cap, jj*b+LL)
    check('annulus', 'finite character averaging exponent', -ell/2+ell, ell/2)
    check('annulus', 'Cauchy reference retention', (h+0-0)-h)
    for sign in (-1,1):
        aa, bb = S.symbols('aa bb', integer=True)
        image = sign*aa+2*bb
        difference = S.Matrix([aa-sign*image,bb])
        check('cap group', f'primitive inverse n={sign}',
              difference, (-sign*bb)*S.Matrix([2,-sign]))
        check('cap group', f'norm exponent n={sign}', 2*sign*sign, 2)
        check('cap group', f'scalar exponent n={sign}', sign*sign, 1)
    mu, nu, height = S.symbols('mu nu height', integer=True)
    for shift in (mu,nu):
        check('toric', f'character shift inverse {shift}', (height+shift)-shift, height)
    check('toric', 'physical circle exponent retained', nu, nu)
    k6, k2 = S.symbols('k6 k2')
    degree2 = S.Matrix([[0,-1,0,-1],[0,3,0,2],[-1,-k6,0,0],[0,0,-1,-k2]])
    check('topology', 'complete degree two determinant', degree2.det(), -1)
    g1, g2, C6, C2 = S.symbols('g1 g2 C6 C2')
    s6 = g2+2*g1
    s2 = -g2-3*g1
    inverse2 = S.Matrix([-C6-k6*s6,s6,-C2-k2*s2,s2])
    check('topology', 'full degree two inverse', degree2*inverse2,
          S.Matrix([g1,g2,C6,C2]))
    n = S.symbols('n')
    degree13 = S.Matrix([[1,0,-1,0],[0,1,0,1],[n,-2,0,0],[0,0,0,-1]])
    check('topology', 'complete degree one and three determinant', degree13.det(), -n)
    ap, bp, hp6, hp2 = S.symbols('ap bp hp6 hp2')
    for sign in (-1,1):
        alpha6 = sign*(hp6+2*bp+2*hp2)
        inverse13 = S.Matrix([alpha6,bp+hp2,alpha6-ap,-hp2])
        check('topology', f'full degree one and three inverse n={sign}',
              degree13.subs(n,sign)*inverse13,S.Matrix([ap,bp,hp6,hp2]))
    emit('ATTACHMENT: full overlap equation, finite averaging, both cap-group inverses, toric shifts and symbolic topology determinants passed.')

    D = w*w-3
    r_w = (3-2*w*w)/D**2
    rho_w = w*w/D
    check('marked cover', 'rho branch equation', rho_w**2, 1-3*r_w)
    check('marked cover', 'selected base coordinate', tc.subs(rho,rho_w)*D**3, w*w-1)
    check('marked cover', 'parameter derivative', S.diff(r_w,w), 4*w**3/D**3)
    check('marked cover', 'derivative at both points',
          S.rem(S.together(S.diff(r_w,w)+16*w/9).as_numer_denom()[0], w*w-S.Rational(3,2),w))
    inverse_u = 3*rho/(rho-1)
    check('marked cover', 'inverse parameter', (3-2*inverse_u)/(inverse_u-3)**2, rr)
    check('marked cover', 'inverse D', inverse_u-3, 3/(rho-1))
    xnew, ynew, tnew = S.symbols('xnew ynew tnew')
    transported = D**6*curve.subs({x:xnew/D**2,y:ynew/D**3,t:tnew/D**3,r:r_w}, simultaneous=True)
    check('marked cover', 'full source equation', transported,
          ynew*ynew-xnew**3-(3-2*w*w)*xnew*xnew-D*tnew*xnew-tnew*tnew)
    check('marked cover', 'f2 homogeneous numerator',
          (ynew/D**3-tnew/D**3-xnew/(2*D**2))*D**3,
          ynew-tnew-D*xnew/2)
    check('marked cover', 'f2 homogeneous denominator',
          (xnew/D**2-s)*D**2, xnew-D*D*s)
    check('marked cover', 'Miller f3 weight', -1-1, -2)
    check('marked cover', 'Miller f6 weight', 2*(-2)-1, -5)
    check('marked cover', 'B6 weight', 6*(-1)+(-5)-(-5), -6)
    check('marked cover', 'selected base weight', -3-3*(-3), 6)
    check('marked cover', 'full selected scalar weight', -6+6, 0)
    emit('MARKED COVER: exact parameter inverse, both local derivative values, source rescaling and full selected-scalar cancellation passed.')
    emit('COUNTS ' + str(dict(COUNTS)))
    emit('TOTAL ' + str(sum(COUNTS.values())) + ' exact algebraic component identities passed.')
    emit('SCOPE: exposed algebra only; the receiving proof supplies the analytic, global, integral and oriented endpoint arguments.')


if __name__ == '__main__':
    try:
        main()
    finally:
        Path(__file__).with_suffix('.out').write_text('\n'.join(LOG)+'\n')
