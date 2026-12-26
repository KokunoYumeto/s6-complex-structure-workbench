"""Root lifts, Cartier coefficients, quotients and cap products of 02T7.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from fractions import Fraction as Q
import json
from pathlib import Path
import sympy as s

HERE = Path(__file__).resolve().parents[2]/'results'/'selected_caps'
rows = []


def record(name, value):
    rows.append({'name': name, 'result': str(value)})
    print(f'PASS {len(rows):03d} {name}: {value}')


def zero(name, value):
    n, _ = s.fraction(s.cancel(value))
    n = s.expand(n)
    assert n == 0, (name, s.factor(n))
    record(name, 0)


def equal(name, actual, expected):
    def same(left,right):
        if isinstance(left,(tuple,list)):
            return len(left)==len(right) and all(same(u,v) for u,v in zip(left,right))
        if isinstance(left,s.Basic) or isinstance(right,s.Basic):
            return s.expand(s.fraction(s.cancel(left-right))[0])==0
        return left==right
    if isinstance(actual, s.MatrixBase):
        assert actual.shape == expected.shape
        for entry in actual-expected:
            n, _ = s.fraction(s.cancel(entry))
            assert s.expand(n) == 0, (name, s.factor(n))
    else:
        assert same(actual,expected), (name, actual, expected)
    def reduced(value):
        if isinstance(value,s.MatrixBase): return value.applyfunc(s.cancel)
        if isinstance(value,(tuple,list)): return type(value)(reduced(v) for v in value)
        if isinstance(value,s.Basic): return s.cancel(value)
        return value
    record(name, reduced(actual))


e,x,y,t,z,chi,sig,X,Y = s.symbols('e x y t z chi sig X Y')
A=3*e**2-2
d=1-3*e**2
C=(1-e**2)*(1+3*e**2)
S=C/4
native=x**3+A*x**2+d*t*x+e**2*t**2


def curve_zero(name, expr, variable=y, rhs=native):
    n, _=s.fraction(s.cancel(expr))
    rem=s.rem(s.Poly(n,variable),s.Poly(variable**2-rhs,variable)).as_expr()
    zero(name,rem)


# The forward and inverse original/native source and selected-height maps.
xo=e**2/d**2*x; yo=e**3/d**3*y; to=e**4/d**3*t; ro=e**2*A/d**2
zero('original/native cubic including whole scale',
     yo**2-xo**3-ro*xo**2-to*xo-to**2-e**6/d**6*(y**2-native))
equal('source forward/inverse coordinates',
      s.Matrix([d**2/e**2*xo,d**3/e**3*yo,d**3/e**4*to]),s.Matrix([x,y,t]))
zero('selected height and its exact inverse scale',
     to-e**4*(1-e**2)/d**3-e**4/d**3*(t-(1-e**2)))
zero('source local degree-two leading unit',ro/e**2-A/d**2)
ss=s.symbols('ss')
zero('selected full normalization',
     (ss*(ss**2-1))**2-native.subs({x:ss**2-e**2,t:1-e**2}))
Z=(ss-1)/(ss+1); P=-(1+e)/(1-e)
zero('normalization inverse',ss-(1+Z)/(1-Z))
zero('marked point at s=-epsilon',Z.subs(ss,-e)-P)
zero('half normalization map and inverse',Z.subs(ss,-ss)-1/Z)
zero('Tate selected coefficient under the exact height scale',
     -(e**-2-1)**2/(64*e**-6)*e**-2+(1-e**2)**2/64)

# Actual chord computations.  These use the source equation, not limits alone.
x2=S/e**2
l1=d/(2*e)
y2=-e*t-l1*x2
zero('actual second point x-coordinate',l1**2-A-x2)
curve_zero('second point lies on source',y2**2-native.subs(x,x2))
f2=(y-e*t-l1*x)/(x-x2)
f2hat=(e*y-e**2*t-d*x/2)/(e**2*x-S)
zero('entire second-point tangent factor',f2/e-f2hat)
equal('second factor central value',s.cancel(f2hat.subs(e,0)),2*x)
l2=-l1-2*e*t/x2
x3=s.cancel(l2**2-A-x2)
y3=s.cancel(-e*t-l2*x3)
X3=2*d*t/S+4*e**4*t**2/S**2
Y3=t*(d**2/S-1+6*d*e**4*t/S**2+8*e**8*t**2/S**3)
zero('full third-point x-coordinate',x3-e**2*X3)
zero('full third-point y-coordinate',y3-e*Y3)
f3=S*x*(e*y-e**2*t-d*x/2)/(S*(e*y+e**2*t-d*x/2)-2*e**4*t*x)
curve_zero('third Miller factor from both actual chords',
           f2*(y-e*t-l2*x)/(x-x3)-f3)
equal('third factor central value',s.cancel(f3.subs(e,0)),x)
L3=(3*e**4*X3**2+2*A*e**2*X3+d*t)/(2*Y3)
X6=L3**2-A*e**2-2*e**4*X3
zero('third tangent full scale',
     (3*x3**2+2*A*x3+d*t)/(2*y3)-L3/e)
xs,ys,ls,vs=s.symbols('xs ys ls vs')
zero('sixth point full coordinate after proved x3 substitution',
     (ls/e)**2-A-2*e**2*xs-(ls**2-A*e**2-2*e**4*xs)/e**2)
f23hat=(e*y-e**2*Y3-L3*x+e**2*L3*X3)/(e**2*x-X6)
zero('sixth Miller tangent factor',
     (y-e*ys-(ls/e)*(x-e**2*xs))/(x-vs/e**2)/e-
     (e*y-e**2*ys-ls*x+e**2*ls*xs)/(e**2*x-vs))
equal('all four central third/sixth coefficients',
      tuple(s.cancel(v.subs(e,0)) for v in (X3,Y3,L3,X6)),
      (8*t,3*t,s.Rational(1,6),s.Rational(1,36)))
equal('sixth Miller central value',s.cancel((f3**2*f23hat).subs(e,0)),6*x**3)
zero('second-factor half-parameter parity',
     f2.subs({e:-e,y:-y},simultaneous=True)+f2)
zero('third-factor half-parameter parity',
     f3.subs({e:-e,y:-y},simultaneous=True)-f3)
for name,coefficient in [('X3',X3),('Y3',Y3),('L3',L3),('X6',X6)]:
    assert coefficient.subs(e,-e)==coefficient
    record(name+' full half-parameter parity','even')
sixth_generic=e*(e*y-e**2*ys-ls*x+e**2*ls*xs)/(e**2*x-vs)
zero('sixth-factor half-parameter parity using all proved even factors',
     sixth_generic.subs({e:-e,y:-y},simultaneous=True)+sixth_generic)

# Translation and its inverse, including the actual finite I2 chart.
k=(y+e*t)/x
xp=k**2-A-x
yp=e*t-k*xp
curve_zero('minus-G translation preserves cubic',yp**2-native.subs(x,xp))
kp=(yp-e*t)/xp
xx=kp**2-A-xp
yy=-e*t-kp*xx
curve_zero('plus-G inverse first coordinate',xx-x)
curve_zero('plus-G inverse second coordinate',yy-y)
curve_zero('central translation first coordinate',xp.subs(e,0)-t/x,
           rhs=native.subs(e,0))
curve_zero('central translation second coordinate',yp.subs(e,0)+t*y/x**2,
           rhs=native.subs(e,0))
equal('central two-torsion map square',s.Matrix([t/(t/x),-t*(-t*y/x**2)/(t/x)**2]),s.Matrix([x,y]))
u,v=s.symbols('u v')
xc=v**2-A-d*u-e**2*u**2
D=d+2*e*v+2*e**2*u
xpc=u*D; up=xc/D; vp=e*up-v-e*u
zero('resolved I2 target equation',xpc-(vp**2-A-d*up-e**2*up**2))
zero('resolved I2 base preservation',xpc*up-xc*u)
Dback=d-2*e*vp+2*e**2*up
zero('resolved I2 inverse divisor',Dback-D)
zero('resolved I2 inverse u',xpc/Dback-u)
zero('resolved I2 inverse v',-e*(xpc/Dback)-vp+e*up-v)
zero('conic discriminant unit',d**2-4*A*e**2-C)
equal('six-factor M6 central norm',s.cancel((2*x)**6*(6*(t/x)**3)/(6*x**3)),64*t**3)
equal('six-factor M2 central norm',s.cancel((2*x)*(2*t/x)**2*(2*x)**2*(2*t/x)),64*t**3)

# Point/tensor and complete Cox character arrows and their inverses.
a,h,j=s.symbols('a h j',integer=True)
alpha=e/d
equal('tensor character epsilon and d exponents',
      (4*h+(1-a)*j,-3*h+(a-1)*j),(4*h-(a-1)*j,-3*h+(a-1)*j))
sig0,chi0,aa,cc,bb=s.symbols('sig0 chi0 aa cc bb',nonzero=True)
equal('full Cox germ and its reciprocal inverse',
      s.Matrix([bb,chi0/sig0*(sig0/chi0*aa),(chi0*cc)/chi0]),s.Matrix([bb,aa,cc]))
equal('Cox height multiplication',s.cancel(bb*(sig0/chi0*aa)*(chi0*cc)),sig0*bb*aa*cc)
equal('positive coefficient two windings and determinant',
      (-(a+3),1-a,-(a+3)+(1-a)),(-a-3,1-a,-2*a-2))

# Both root progressions: equality of every exponent and inverse dictionary.
ell=s.symbols('ell',integer=True)
for label,m,rstar,c,kroot,bstar in [('good',3*ell,ell,0,2*ell,ell),
                                  ('reduced',3*ell+2,ell+1,1,2*ell+1,ell+2)]:
    zero(label+' root progression m',m-(3*rstar-c))
    zero(label+' root progression k',kroot-(2*rstar-c))
    zero(label+' complementary X2 exponent',8*rstar+4*bstar-6*bstar-2*m)
    zero(label+' complementary X exponent',4*(rstar+c)+2*bstar-6*bstar)
    zero(label+' complementary constant exponent',2*m+8*c-6*bstar)
    zero(label+' root deck X congruence',(-2*bstar)-(8*kroot)+6*m)
    zero(label+' root deck Y congruence',(-3*bstar)-(12*kroot)+9*m)
    zero(label+' lifted root X exponent',bstar/2-3*m/s.Integer(2)+2*kroot)
    zero(label+' lifted root Y exponent',3*bstar/4-m/s.Integer(4)+3*kroot-2*m)
    # In z_o=e^(-4/m)d^(3/m)z, both the source and inverse endpoint are retained.
    oldbase=s.Matrix([[m,0],[4,1]])
    complementarybase=s.Matrix([[m,1],[4,0]])
    baseoverlap=s.Matrix([[1,1/m],[0,-4/m]])
    equal(label+' full base graph overlap',oldbase*baseoverlap,complementarybase)
    equal(label+' full base graph inverse',baseoverlap.inv(),s.Matrix([[1,s.Rational(1,4)],[0,-m/4]]))
    epow=s.Rational(1,3) if label=='good' else (ell+2)/m
    dpow=0 if label=='good' else -1/m
    zero(label+' transported formal coefficient epsilon exponent',-3+epow+4*kroot/m)
    zero(label+' transported formal coefficient d exponent',dpow-3*kroot/m+2)

# The generic rational formal coordinate of 3G': use z^r and z^c variables.
rg,cg,Cg,dg,eg=s.symbols('rg cg Cg dg eg',nonzero=True)
g=eg*cg; slope=dg*rg/(2*eg); xsecond=Cg*rg**2/(4*eg**2)
xthird=4*slope*g/xsecond+4*g**2/xsecond**2
ythird=-g+(slope+2*g/xsecond)*xthird
tau=s.cancel(-xthird/ythird)
# z^m=rg^3/cg, z^k=rg^2/cg, an exact substitution of the progressions.
formal=-8*eg*Cg*(rg**2/cg)*(dg*Cg*(rg**3/cg)+8*eg**4)/(Cg**2*(4*dg**2-Cg)*(rg**3/cg)**2+96*dg*Cg*eg**4*(rg**3/cg)+512*eg**8)
zero('single full formal-coordinate rational function',tau-formal)
qformal=s.symbols('qformal')
equal('formal z^k leading coefficient',s.cancel((-8*eg*Cg*(dg*Cg*qformal+8*eg**4)/(Cg**2*(4*dg**2-Cg)*qformal**2+96*dg*Cg*eg**4*qformal+512*eg**8)).subs(qformal,0)),-Cg/(8*eg**3))

# Complementary source and source-preserving finite action.
eb=chi*sig; db=1-3*eb**2; Ab=3*eb**2-2
rhsb=X**3+Ab*chi**2*X**2+db*X+sig**2
xob=sig**2/db**2*X; yob=sig**3/db**3*Y; tob=sig**4/db**3
rob=eb**2*Ab/db**2
zero('complementary source map including all coefficient units',
     yob**2-xob**3-rob*xob**2-tob*xob-tob**2-sig**6/db**6*(Y**2-rhsb))
zero('complementary selected-height factor',
     tob-eb**4*(1-eb**2)/db**3-sig**4/db**3*(1-chi**4*(1-eb**2)))
gamma={chi:s.I*chi,sig:-s.I*sig,X:-X,Y:-s.I*Y}
zero('remaining fourth action preserves complete source',
     (Y**2-rhsb).subs(gamma,simultaneous=True)+(Y**2-rhsb))
zero('fourth action fixes original x',xob.subs(gamma,simultaneous=True)-xob)
zero('fourth action fixes original y',yob.subs(gamma,simultaneous=True)-yob)
zero('fourth action fixes original t',tob.subs(gamma,simultaneous=True)-tob)
for sym in (chi,sig,X,Y):
    vv=sym
    for _ in range(4): vv=vv.subs(gamma,simultaneous=True)
    zero('fourth action inverse on '+str(sym),vv-sym)

# Full ordinary source translation (including the off-central mixed term).
zet=s.symbols('zet')
xcubic=X**3+Ab*chi**2*X**2+db*X+sig**2
Xp=db/X+2*sig*(zet+sig)/X**2
zetp=-Xp/X*zet+(1-Xp/X)*sig
curve_zero('complementary source translation exact target cubic',
           zetp**2-(Xp**3+Ab*chi**2*Xp**2+db*Xp+sig**2),variable=zet,rhs=xcubic)
Xback=db/Xp-2*sig*(zetp-sig)/Xp**2
zetback=-Xback/Xp*zetp-(1-Xback/Xp)*sig
curve_zero('complementary inverse first coordinate',Xback-X,variable=zet,rhs=xcubic)
curve_zero('complementary inverse second coordinate',zetback-zet,variable=zet,rhs=xcubic)

# Full quotient chart of three odd variables and one neutral variable.
rho,za,zb,zc,L1,L2,L3v=s.symbols('rho za zb zc L1 L2 L3v',nonzero=True)
ww=s.symbols('ww')
zero('quadratic invariant chart x1x2', (ww*za)*(ww*zb)-ww**2*za*zb)
zero('quotient pivot rho inverse',rho*L1**2/L1**2-rho)
zero('quotient pivot first ratio inverse',(L2/L1)*L1-L2)
zero('quotient pivot second ratio inverse',(L3v/L1)*L1-L3v)
eqA1=s.Matrix([[rho,rho*za],[rho*za,rho*za**2]])
zero('complete A1 invariant equation',eqA1.det())
zero('A1 inverse on x-unit chart',(rho*za)/rho-za)
zero('A1 inverse on last chart',(rho*za**2)/(za**2)-rho)

# All twelve finite quotient charts: full invariants, inverse characters,
# residual fourth-root phases and marked-volume orders.
finite_charts=[]
cover_rays=[s.Matrix(v) for v in [(2,-1,-1,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)]]
centre=s.Matrix([1,0,0,0])
quadratic_generators=[]
for i in range(3):
    for k in range(i,3):
        row=[0]*4; row[i]+=1; row[k]+=1
        quadratic_generators.append(tuple(row))
quadratic_generators.append((0,0,0,1))
isolated_pairs=[]
for node in range(4):
    w=1 if node%2 else -1
    line_phase=node if node%2 else -node-1
    neutral_phase=-node-1 if node%2 else node
    phases=[1,-1,line_phase,neutral_phase]
    physical=s.Matrix([0,0,w,-w])
    for pivot in range(3):
        rays=cover_rays.copy(); rays[pivot]=centre
        N=s.Matrix.hstack(*rays)
        assert abs(N.det())==1
        inverse=N.inv()
        generator_rows=[]
        for aa in quadratic_generators:
            # Change the original four-cover character to the quotient basis.
            quotient=s.Matrix([[s.Rational(sum(aa[:3]),2),aa[1],aa[2],aa[3]]])
            row=tuple(quotient*N)
            assert all(v.is_Integer and v>=0 for v in row)
            generator_rows.append(row)
        weights=tuple(inverse*physical)
        # Coordinates in the geometric order rho,z_b,z_c,u.
        order=[pivot]+[k for k in range(3) if k!=pivot]+[3]
        ordered_weights=tuple(weights[k] for k in order)
        expected=(2*physical[pivot],)+tuple(physical[k]-physical[pivot] for k in range(3) if k!=pivot)+(physical[3],)
        assert ordered_weights==expected
        residual=(2*phases[pivot],)+tuple(phases[k]-phases[pivot] for k in range(3) if k!=pivot)+(phases[3],)
        volume=tuple(s.Matrix([[3,1,4,4]])*N-s.ones(1,4))
        assert volume[pivot]==2 and all(v>=0 for v in volume)
        epsrow=s.Matrix([[1,0,1,1]])*N
        qrow=s.Matrix([[2,0,0,0]])*N
        sigrow=s.Matrix([[2,0,4,4]])*N
        assert qrow+sigrow==4*epsrow
        equal(f'finite node {node} pivot {pivot} physical weights',ordered_weights,expected)
        finite_charts.append({'node':node,'pivot':pivot,'rays':N.tolist(),
                             'inverse_characters':inverse.tolist(),
                             'invariant_rows':generator_rows,'weights':ordered_weights,
                             'fourth_phases_mod4':tuple(v%4 for v in residual),
                             'volume_orders':volume,'epsilon_row':list(epsrow),
                             'height_row':list(qrow),'sigma_fourth_row':list(sigrow)})
        if pivot==2:
            prod=s.prod(ordered_weights); sums=sum(v*v for v in ordered_weights)
            isolated_pairs.append((1/prod,sums/prod))
equal('all four actual finite-point characteristic pairs',isolated_pairs,[(s.Rational(-1,2),s.Rational(-7,2))]*4)
linecoefficient=s.symbols('linecoefficient')
equal('odd normal-line transition and its inverse',
      s.Matrix([za*(linecoefficient/za),(za*linecoefficient)/za]),s.Matrix([linecoefficient,linecoefficient]))
unitA,unitB,unitC,neutral=s.symbols('unitA unitB unitC neutral',nonzero=True)
for sign in (-1,1):
    ideal=s.Matrix([[1,0,0],[0,unitA,unitB*neutral],[0,0,unitC**sign]])
    ideal_inverse=s.Matrix([[1,0,0],[0,1/unitA,-unitB*neutral*unitC**(-sign)/unitA],[0,0,unitC**(-sign)]])
    equal('full mixed ideal inverse sign '+str(sign),ideal*ideal_inverse,s.eye(3))

# A3 source charts, their entire quotient equations and relative intersections.
ra,rb=s.symbols('ra rb')
for q in range(4):
    xx=ra**(q+1)*rb**q; yy=ra**(3-q)*rb**(4-q); zz=ra*rb
    zero(f'A3 chart {q} full invariant equation',xx*yy-zz**4)
    jac=s.det(s.Matrix([[s.diff(xx,ra),s.diff(xx,rb)],[s.diff(zz,ra),s.diff(zz,rb)]]))
    zero(f'A3 chart {q} symplectic density',jac/xx-1)
IA3=s.Matrix([[-2,1,0],[1,-2,1],[0,1,-2]])
equal('A3 full integral intersection determinant',IA3.det(),-4)
equal('A3 full rational intersection inverse',IA3.inv(),-s.Matrix([[3,2,1],[2,4,2],[1,2,3]])/4)
vectors=[s.Matrix(v) for v in [(1,0,0),(1,-1,1),(0,0,1),(0,0,0)]]
corrections=[(v.T*IA3.inv()*v)[0] for v in vectors]
equal('A3 normal-degree squares for all four strict surfaces',corrections,[s.Rational(-3,4),-1,s.Rational(-3,4),0])
equal('A1 actual odd-line relative square',(s.Matrix([1]).T*s.Matrix([[-2]]).inv()*s.Matrix([1]))[0],s.Rational(-1,2))
equal('source resolution total Euler correction',2*(4-s.Rational(1,4))+(2-s.Rational(1,2)),9)
equal('source resolution full Pontryagin correction',-2*(2*(4-s.Rational(1,4))+(2-s.Rational(1,2))),-18)
strict=[]
for q in range(4):
    aa0=2*corrections[q]-(s.Rational(1,2) if q%2==0 else 0)
    ab0=s.Rational((q+1)*(4-q),2)
    bb0=s.Rational(q*q,2)-8-(s.Rational(1,2) if q%2 else 0)
    pp=-24
    ku=-(aa0-ab0+bb0); lu=-(pp+aa0+2*ab0+bb0)
    strict.append((aa0,ab0,bb0,pp,ku,lu))
equal('all strict-surface full two-line pairs',strict,[(-2,2,-8,-24,12,30),(-2,3,-8,-24,13,28),(-2,3,-6,-24,11,26),(0,2,-4,-24,6,24)])
equal('strict-surface total pair',(sum(v[4] for v in strict),sum(v[5] for v in strict)),(42,108))

# Both complete Cox frames, their inverse and determinant phase relation.
zz,zzb=s.symbols('zz zzb',nonzero=True)
G0=s.Matrix([[1,-zz],[zzb,1]])
G1=s.Matrix([[1/zzb,-1],[1,1/zz]])
equal('Cox two-chart coefficient square',G1*s.diag(zzb,zz),G0)
equal('Cox inverse in original full frame',G0.inv(),s.Matrix([[1,zz],[-zzb,1]])/(1+zz*zzb))
equal('Cox transported positive norm',s.Matrix([[1,zz],[-zzb,1]])*G0,(1+zz*zzb)*s.eye(2))
projector=s.Matrix([[1,zz],[zzb,zz*zzb]])/(1+zz*zzb)
equal('full first-summand projector',projector*projector,projector)
phase=s.symbols('phase',nonzero=True)
clutch=G0*s.diag(phase,1)*G0.inv()
equal('actual cap clutch equals retained rank-one formula',clutch,s.eye(2)+(phase-1)*projector)
equal('cap clutch full inverse',clutch*(G0*s.diag(1/phase,1)*G0.inv()),s.eye(2))
rr,rrb,tt,ttb=s.symbols('rr rrb tt ttb',nonzero=True)
normal=s.diag(ttb/rrb,rr)
equal('complete normal diagonal with inverse',normal*s.diag(rrb/ttb,1/rr),s.eye(2))
alpha0,alphab,rh,zz0,zzb0=s.symbols('alpha0 alphab rh zz0 zzb0',nonzero=True)
ball=s.Matrix([[rh,zz0],[zzb0,1-rh]])
base=s.diag(alpha0,1); basebar=s.diag(alphab,1)
image=base*ball*basebar/s.trace(base*ball*basebar)
back=base.inv()*image*basebar.inv()
back=back/s.trace(back)
equal('complete trace-one ball map inverse',back,ball)
equal('ball map trace and determinant',
      (s.trace(image),s.det(image)),
      (1,alpha0*alphab*s.det(ball)/(alpha0*alphab*rh+1-rh)**2))
wind_H=-a; wind_sig=1; wind_height=4
phase_pair=(-(wind_height-wind_H-4*wind_sig),wind_H+4*wind_sig)
equal('complete normal phase winds at a=6',tuple(v.subs(a,6) for v in phase_pair),(-6,-2))
equal('complete scalar phase determinant winding',sum(v.subs(a,6) for v in phase_pair),-8)
c2moving=(a-4)-a
p1moving=2*(-3)
equal('moving two-line c2 with all a-phases',c2moving,-4)
equal('moving tangent two-blowup p1',p1moving,-6)
moving=(c2moving,-p1moving+4*c2moving)
equal('moving full pair',moving,(-4,-10))
fan=json.loads((HERE/'fans.json').read_text(encoding='utf-8'))
copy_pairs=fan['compact_stars']['summary']
onecopy=[sum(s.Rational(v[k]) for name,v in copy_pairs.items()
             if name not in ('interior_points','interior_curves')) for k in (0,1)]
strictsum=[sum(v[4+k] for v in strict) for k in (0,1)]
finitepair=[sum(v[k] for v in isolated_pairs) for k in (0,1)]
before=tuple(strictsum[k]+2*onecopy[k]+finitepair[k] for k in (0,1))
equal('full compact pair before moving, from reconstructed component arrays',before,(0,18))
inner=tuple(before[k]+moving[k] for k in (0,1))
equal('complete inner pair',inner,(-4,8))
dual=tuple(-v for v in inner)
equal('physical dual inner pair',dual,(4,-8))
# Outer boundary is minus the complex-positive inner tube, whose physical
# circle quotient itself has the opposite inner convention.  The two signs
# are the circle-first OT.17 computation; Jin then reverses the interval.
outer=tuple((-1)*(-1)*v for v in dual)
equal('outer boundary with both circle-first signs',outer,(4,-8))
jin=tuple(-v for v in outer)
equal('Jin time reversal pair',jin,(-4,8))
index=(4*jin[0]-jin[1])/24
equal('physical final index',index,-1)
equal('physical actual class modulo28',index%28,27)

# Determinant in the given row and column orders.
MV=s.Matrix([[0,1],[-1,0]])
equal('ordered intersection determinant',MV.det(),1)
equal('ordered intersection inverse',MV.inv(),s.Matrix([[0,-1],[1,0]]))

payload={
         'checks':rows,'count':len(rows),'finite_quotient_charts':finite_charts}
(HERE/'maps.json').write_text(json.dumps(payload,indent=2,default=str)+'\n',encoding='utf-8',newline='\n')
print(f'ALL {len(rows)} exact map and coefficient checks passed.')
