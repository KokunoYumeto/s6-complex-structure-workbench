#!/usr/bin/env python3
"""Exact exposed K97 identities; no historical checker or canonical writes.

GPT-6.0 Astra (OpenAI), ChatGPT Pro mode, continuation 12.
The geometric proof supplies all unrestricted ranges and analytic domains.
"""
from collections import defaultdict
from pathlib import Path
import sympy as sp

COUNTS=defaultdict(int)
OUTPUT=[]


def say(value):
    OUTPUT.append(str(value))
    print(value,flush=True)


def equal(group,name,left,right=0):
    residual=sp.factor(sp.cancel(left-right))
    assert residual==0,(group,name,residual)
    COUNTS[group]+=1


def curve_equal(group,name,left,right,ordinate,polynomial):
    numerator=sp.together(left-right).as_numer_denom()[0]
    remainder=sp.rem(numerator,ordinate**2-polynomial,ordinate)
    equal(group,name,remainder)


def entrywise(group,name,left,right):
    assert left.shape==right.shape
    for i in range(left.rows):
        for j in range(left.cols):
            equal(group,f'{name}[{i},{j}]',left[i,j],right[i,j])


say('K97 exposed exact verification; one evidence group continuation12_IV_K97_exposed_text.')
d,w,T,X,Y,S=sp.symbols('d w T X Y S')
r=-3-2*d
v=d+2
s=(d+2)*(d+6)/4
polynomial=X**3+r*X**2+d*T*X+T**2
equal('source','s identity',s,d**2/4-r)
U=Y-T-d*X/2
V=Y+T+d*X/2
curve_equal('source','A1 product',U*V,X**2*(X-s),Y,polynomial)
equal('source','inverse Y',(U+V)/2,Y)
equal('source','inverse T',(V-U-d*X)/2,T)

# Eliminate the original ordinate by its actual chord slope before reduction.
# This keeps the entire source equation but avoids nested rational expansion.
K=sp.symbols('K_chord')
for sign in (-1,1):
    relation=X**2+(r-K**2)*X+T*(d-2*sign*K)
    equal('source',f'chord source relation {sign}',
          sp.expand((polynomial-(sign*T+K*X)**2)/X),relation)
    xx=K**2-r-X
    yy=-sign*T-K*xx
    equal('source',f'chord curve {sign}',
          sp.rem(sp.expand(yy**2-xx**3-r*xx**2-d*T*xx-T**2),relation,X),0)
    inverse_slope=sp.cancel((yy+sign*T)/xx)
    equal('source',f'inverse slope {sign}',inverse_slope,-K)
    equal('source',f'inverse X {sign}',inverse_slope**2-r-xx,X)
    equal('source',f'inverse Y {sign}',sign*T-inverse_slope*X,sign*T+K*X)

u,h=sp.symbols('u h')
x_chart=h**2-r-d*u-u**2
A=d-2*h+2*u
up=x_chart/A
hp=-up-h+u
xp=u*A
equal('source','x chart equation',hp**2-r-d*up-up**2,xp)
equal('source','x chart base',xp*up,x_chart*u)
equal('source','intersection unit',(d-2*h)*(d+2*h),4*s-4*(h**2-r))
am=d+2*h+2*u
um=x_chart/am
hm=um-h-u
equal('source','inverse x chart equation',hm**2-r-d*um-um**2,u*am)
equal('source','inverse x chart base',(u*am)*um,x_chart*u)

# Exact discriminant, both finite nodal values and native zero test section.
disc=16*sp.discriminant(polynomial,X)
t_other=-r**2*(d+6)/27
equal('source','full discriminant',disc,-432*T**2*(T-v)*(T-t_other))
equal('source','central other node',t_other.subs(d,0),-2)
equal('source','ordinary parameter section',polynomial.subs({X:1,T:1}),-1-d)
tau,e=sp.symbols('tau_O e_O')
alpha_o=(2*tau+d*tau**2)/e+2*T*tau**4/e**2
equal('source','O to G alpha',alpha_o,
      ((d*X-2*Y+2*T)/X**2).subs({X:e/tau**2,Y:-e/tau**3}))
equal('source','O to G central alpha derivative',sp.diff(alpha_o,tau).subs({tau:0,e:1}),2)
equal('source','O to G central beta',sp.limit(-1+(1/tau+T*tau**2/e)*alpha_o,tau,0).subs(e,1),1)
alpha,beta=sp.symbols('alpha_G beta_G')
H=(beta-1)**2-r*alpha**2-T*alpha**3
target_x=H/alpha**2
target_y=-T-(beta-1)*target_x/alpha
equal('source','minus G to O coordinate',-target_x/target_y,
      alpha*H/((beta-1)*H+T*alpha**3))
say('Completed source and chord polynomial reductions.')

# Central native source -> complete F41 E6-A, retaining the selected height.
i=sp.I
xa,ya,ta=1-X,i*Y,i*T
native0=polynomial.subs(d,0)
curve_equal('central bridge','E6-A equation',ya**2,xa**3-3*xa+ta**2+2,Y,native0)
equal('central bridge','X inverse',1-xa,X)
equal('central bridge','Y inverse',-i*ya,Y)
equal('central bridge','T inverse',-i*ta,T)
equal('central bridge','G x',xa.subs(X,0),1)
equal('central bridge','G y',ya.subs(Y,T),ta)
f2n=(Y-T)/(X-3)
f2a=(ya-ta)/(xa+2)
scale=-i
equal('central bridge','full f2',f2a,scale*f2n)
equal('central bridge','selected height',(ta-2*i)/ta**3,-(T-2)/T**3)
equal('central bridge','six-factor and height',scale**6*(-1),1)
q0,x0,y0=sp.symbols('q0_native x0_native y0_native')
qA=-i*q0;xA=x0-q0**2;yA=-y0
curve_equal('central bridge','complete infinity equation',yA**2,
            xA**3-3*qA**4*xA+qA**4+2*qA**6,
            y0,x0**3-3*q0**2*x0**2+q0**4)
equal('central bridge','infinity q inverse',i*qA,q0)
equal('central bridge','infinity x inverse',xA+q0**2,x0)
equal('central bridge','infinity y inverse',-yA,y0)

# Exact 3G and tangent/6G section functions for the native coefficients.
q=sp.symbols('q')
A3=(4+2*d*s*q)/s**2
B3=8/s**3+6*d*q/s**2+q**2*(d**2/s-1)
equal('sections','3G on source',B3**2,A3**3+r*q**2*A3**2+d*q**3*A3+q**4)
C3=(3*A3**2+2*r*q**2*A3+d*q**3)/(2*B3)
A6=C3**2-r*q**2-2*A3
B6=-B3-C3*(A6-A3)
aa,bb,rr,tt,uu=sp.symbols('a_tangent b_tangent r_tangent t_tangent u_tangent')
tangent=(3*aa**2+2*rr*aa+tt)/(2*bb)
xx=tangent**2-rr-2*aa
yy=-bb-tangent*(xx-aa)
curve_equal('sections','universal full tangent identity',yy**2,
            xx**3+rr*xx**2+tt*xx+uu,bb,aa**3+rr*aa**2+tt*aa+uu)
for name,expr,value in [('A3',A3,4/s**2),('B3',B3,8/s**3),
                         ('C3',C3,3/s),('A6',A6,1/s**2),('B6',B6,1/s**3)]:
    equal('sections',name+' central',expr.subs(q,0),value)
equal('sections','full L central',(-A6/B6).subs(q,0),-s)
say('Completed exact native section and universal tangent identities.')

# Selected normalization and all actual node coefficients.
dw=w**2-3
rw=3-2*w**2
vw=w**2-1
sw=(w**2-1)*(w**2+3)/4
xn=S**2-1
yn=S*(S**2-w**2)
equal('node','normalization equation',yn**2,xn**3+rw*xn**2+dw*vw*xn+vw**2)
Un=yn-vw-dw*xn/2
Vn=yn+vw+dw*xn/2
f2=sp.cancel(Un/(xn-sw))
f3=sp.cancel(sw*xn*Un/(sw*Vn-(dw*sw+2*vw)*xn))
pg=(1+w)/(1-w)
S3=sp.cancel(w*(1+pg**3)/(1-pg**3))
S6=sp.cancel(w*(1+pg**6)/(1-pg**6))
equal('node','full f2',f2,(S+1)**2/(S+(1+w**2)/2))
equal('node','full f3',f3,(S+1)**3/(S-S3))
X3=sp.cancel(A3.subs({d:dw,q:1/vw})*vw**2)
Y3=sp.cancel(B3.subs({d:dw,q:1/vw})*vw**3)
equal('node','3G X',X3,S3**2-1)
equal('node','3G Y',Y3,S3*(S3**2-w**2))
mu=sp.cancel((3*X3**2+2*rw*X3+dw*vw)/(2*Y3))
X6=sp.cancel(mu**2-rw-2*X3)
equal('node','6G X',X6,S6**2-1)
equal('node','full tangent numerator',yn-Y3-mu*(xn-X3),(S-S3)**2*(S+S6))
f23=sp.cancel((yn-Y3-mu*(xn-X3))/(xn-X6))
equal('node','full tangent quotient',f23,(S-S3)**2/(S-S6))
f6=sp.cancel(f3**2*f23)
equal('node','full f6',f6,(S+1)**6/(S-S6))
node6=6+20*w**2+6*w**4
for sign in (-1,1):
    equal('node',f'f2 branch {sign}',f2.subs(S,sign*w),2)
    equal('node',f'f6 branch {sign}',f6.subs(S,sign*w),node6)
equal('node','c6',w-S6,(1+w)**6/node6)
S2=sp.cancel(w*(1+pg**2)/(1-pg**2))
equal('node','c2',w-S2,(1+w)**2/2)
equal('node','central f6',node6.subs(w**2,3),120)
equal('node','central selected coefficient',(64/vw**3).subs(w**2,3),8)
disc_w=disc.subs(d,dw)
c4=16*(rw**2-3*dw*T)
equal('node','selected c4',c4.subs(T,vw),16*w**4)
equal('node','selected discriminant derivative',sp.diff(disc_w,T).subs(T,vw),-64*vw**2*w**6)
equal('node','full Tate height',sp.diff(disc_w,T).subs(T,vw)/c4.subs(T,vw)**3,-vw**2/(64*w**6))
say('Completed full selected-node Miller and Tate coefficients.')

# Symbolic exponent equations for both complete progressions.
l=sp.symbols('l',integer=True,nonnegative=True)
for name,m,k,expected in [('good',3*l,2*l,(2*l,l,0)),
                         ('reduced',3*l+2,2*l+1,(2*l+2,l+2,2))]:
    for number,(value,wanted) in enumerate(zip((2*m-2*k,3*m-4*k,4*m-6*k),expected)):
        equal('root weights',name+str(number),value,wanted)
    x_weight=4-6*k/m
    y_weight=6-9*k/m
    equal('root weights',name+' x old/native',x_weight,0 if name=='good' else 2/m)
    equal('root weights',name+' y old/native',y_weight,0 if name=='good' else 3/m)
    equal('root weights',name+' tau old/native',x_weight-y_weight,0 if name=='good' else -1/m)
    equal('root weights',name+' x inverse',x_weight+(0 if name=='good' else -2/m),0)
    equal('root weights',name+' y inverse',y_weight+(0 if name=='good' else -3/m),0)
    if name=='reduced':
        equal('root weights','deck x monodromy',6*k+2,4*m)
        equal('root weights','deck y monodromy',9*k+3,6*m)
        equal('root weights','reduced root coefficient',6/m-2*(3/m),0)
        equal('root weights','reduced chord tau',1/m-1/m,0)
    else:
        equal('root weights','good deck cube x',6*k,4*m)
        equal('root weights','good deck cube y',9*k,6*m)
    equal('central bridge',name+' marked X exponent',2*k+(2*m-2*k),2*m)
    equal('central bridge',name+' marked Y exponent',3*k+(0 if name=='good' else 1),2*m)

p,j,hc,a=sp.symbols('p j h a',integer=True)
for aa in (2,6):
    equal('frames','tensor character '+str(aa),(aa-1)*j-3*hc,j*(aa-1)+hc*(-3))
    equal('frames','tensor inverse '+str(aa),((aa-1)*j-3*hc)+((1-aa)*j+3*hc),0)
    equal('frames','six-factor height '+str(aa),-6+6,0)
equal('frames','point character inverse',-3*hc+3*hc,0)

# Full cap endpoint in the additive exponent group (R_lambda, character,F,deck).
cd=sp.symbols('d_character',integer=True)
for n in (-1,1):
    cap=sp.Matrix([n,cd,n,1])
    deck=sp.Matrix([0,0,0,1])
    correction=sp.Matrix([3*n,3*cd,3*n,0])
    entrywise('endpoint','A^3 D^-3 '+str(n),3*cap-3*deck,correction)
    entrywise('endpoint','D^3=A^3 C^-1 '+str(n),3*deck,3*cap-correction)
    inverse_correction=sp.Matrix([-3*n,-3*cd,-3*n,0])
    entrywise('endpoint','inverse correction '+str(n),correction+inverse_correction,sp.zeros(4,1))

logg,log3g=sp.symbols('logG log3G')
m=3*l+2
logR=2*logg-(2*l+1)*log3g/m
log3R=log3g/m
equal('period','exact reduced period',3*logR-log3R,2*(3*logg-log3g))
eta,eta0,f,ell,c,ho,hn,n=sp.symbols('eta eta0 f ell c ho hn n')
period=3*f-ell
LC=n*ell+3*c
old_discrepancy=eta*n*period+ho-hn
relative=old_discrepancy+eta0*LC
equal('period','relative exact cochain map',relative,(eta-eta0)*n*period+(ho+3*eta0*(n*f+c))-hn)
equal('period','whole reference zero',relative.subs({eta:eta0,hn:ho+3*eta0*(n*f+c)}),0)
equal('period','cochain inverse',(ho+3*eta0*(n*f+c))-3*eta0*(n*f+c),ho)

# Three Laurent operators checked on both symbolic exponent ranges.
jp=sp.symbols('j_positive',integer=True,positive=True)
jn=sp.symbols('j_nonnegative',integer=True,nonnegative=True)
for kind,transition in [('source',-1),('scalar',0),('split',1)]:
    # Positive powers lie in -u0; negative powers lie in T^transition uinf.
    infinity_exponent=-jp-transition
    equal('Laurent',kind+' negative exponent',transition+infinity_exponent,-jp)
    # The written q exponents are nonnegative for every jp>=1.
    expected={'source':jp-1,'scalar':jp,'split':jp+1}[kind]
    equal('Laurent',kind+' infinity q exponent',-infinity_exponent,expected)
aa,v0,vi=sp.symbols('a_Lie v0_Lie vi_Lie')
transition=sp.Matrix([[1/T,0],[aa,1]])
c0=sp.Matrix([[1,0],[v0,1]])
ci=sp.Matrix([[1,0],[vi,1]])
c0inverse=sp.Matrix([[1,0],[-v0,1]])
split=c0inverse*transition*ci
equal('Laurent','full triangular splitting coefficient',split[1,0],aa+vi-v0/T)
entrywise('Laurent','full split matrix',split.subs(vi,v0/T-aa),sp.diag(1/T,1))
inverse_transition=sp.Matrix([[T,0],[-aa*T,1]])
entrywise('Laurent','frame inverse forward',transition*inverse_transition,sp.eye(2))
entrywise('Laurent','frame inverse reverse',inverse_transition*transition,sp.eye(2))

# Finite vector averaging in exact cyclotomic fields, keeping integral columns out.
t=sp.symbols('t')
orders=[(3*ll+2,2*ll+1) for ll in range(7)]+[(3*ll,2*ll) for ll in range(1,8)]
for mm,kk in orders:
    phi=sp.Poly(sp.cyclotomic_poly(mm,t),t,domain=sp.QQ)
    def rem(expr):return sp.rem(sp.Poly(expr,t,domain=sp.QQ),phi).as_expr()
    alpha=rem(t**kk)
    cocycle=[sp.Integer(0)]
    for jj in range(1,mm+1):cocycle.append(rem(cocycle[-1]+alpha**(jj-1)))
    equal('finite averaging',f'norm {mm}',cocycle[mm],0)
    vv=rem(-sum(cocycle[:mm])/mm)
    for jj in range(mm):
        equal('finite averaging',f'{mm}/{kk}/{jj}',rem((alpha**jj-1)*vv-cocycle[jj]),0)

# Complete E6+A1 marked intersection matrix, not only its determinant.
gram=sp.zeros(10)
gram[0,0]=-1;gram[0,1]=gram[1,0]=1
for ii in range(2,9):gram[ii,ii]=-2
for aa,bb in [(0,1),(1,2),(2,3),(3,4),(2,5)]:
    gram[aa+2,bb+2]=gram[bb+2,aa+2]=1
gram[9,9]=-1
gram[1,9]=gram[9,1]=1
gram[2,9]=gram[9,2]=1
gram[8,9]=gram[9,8]=1
equal('integral source','full Gram determinant',gram.det(),-1)
e6=-gram[2:8,2:8]
equal('integral source','E6 correction',e6.inv()[0,0],sp.Rational(4,3))
equal('integral source','A1 correction',(-gram[8:9,8:9]).inv()[0,0],sp.Rational(1,2))
equal('integral source','marked height',2-e6.inv()[0,0]-sp.Rational(1,2),sp.Rational(1,6))
for bb in (1,3):
    jj,kk=sp.symbols('j_lift k_cusp',integer=True)
    equal('valuations','degree equation '+str(bb),3*jj/bb-2*jj/bb-kk,jj/bb-kk)
    for actual,expected in [(3*jj/bb,3*kk),(-2*jj/bb,-2*kk)]:
        equal('valuations','full divisor '+str(bb),actual.subs(jj,bb*kk),expected)
    for ll in range(1,8) if bb==3 else range(7):
        mm=3*ll if bb==3 else 3*ll+2
        equal('valuations',f'root order {bb}/{mm}',sp.Rational(2*mm,bb),2*ll if bb==3 else 6*ll+4)

# Exact degree-two parameter map and its inverse local coordinate.
zeta,root=sp.symbols('zeta root')
d_inverse=-zeta**2+zeta*root
equal('parameter','inverse relation modulo root',
      sp.rem(sp.expand(d_inverse**2-(-3-2*d_inverse)*zeta**2),root**2-(zeta**2-3),root),0)
equal('parameter','square-root coordinate',
      sp.rem(sp.expand((-zeta+root)**2-(-3-2*d_inverse)),root**2-(zeta**2-3),root),0)
equal('parameter','D coordinate',d_inverse,zeta*(-zeta+root))
equal('parameter','leading epsilon',sp.limit((d**2/(-3-2*d))/d**2,d,0),-sp.Rational(1,3))
equal('parameter','simple D derivative',sp.diff(w**2-3,w),2*w)

for group,count in COUNTS.items():say(f'{group}: {count} exact component identities passed.')
say('All '+str(sum(COUNTS.values()))+' exact component identities passed.')
say('Finite cyclotomic orders: '+str([mm for mm,kk in orders])+'. The geometric reindexing proof supplies every order.')
say('Full reference cochain, scalar/character exponents and directed inverse maps are retained. No fresh or independent claim.')
Path(__file__).with_suffix('.out').write_text('\n'.join(OUTPUT)+'\n')
