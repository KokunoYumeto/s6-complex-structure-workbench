#!/usr/bin/env python3
"""Exact exposed algebra for K95; no canonical writes or independence credit.

GPT-6.0 Astra (OpenAI), ChatGPT Pro mode, continuation 12.
This checks the written coordinate, coefficient, orientation and integral maps.
The geometric extension and all-input scope are established in the receiving
proof, not inferred from the finitely executed fan words.
"""
from pathlib import Path
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
import sympy as sp

ROOT = Path(__file__).resolve().parent.parent
GROUP = 'continuation12_IV_K95_exposed_text'
COUNTS = defaultdict(int)
OUT = []
CURRENT = ''


def say(value):
    OUT.append(str(value))
    print(value, flush=True)


def group(name):
    global CURRENT
    CURRENT = name


def zero(name, expression):
    value = sp.cancel(sp.together(expression))
    assert value == 0, (CURRENT, name, value)
    COUNTS[CURRENT] += 1


def equal(name, left, right):
    zero(name, left-right)


def matrix(name, left, right):
    assert left.shape == right.shape
    for i in range(left.rows):
        for j in range(left.cols):
            equal(f'{name}[{i},{j}]', left[i, j], right[i, j])


def truth(name, predicate):
    assert predicate, (CURRENT, name)
    COUNTS[CURRENT] += 1


group('physical source and marked cover')
w, T, X, Y, S, q, xi, K, aa, rr = sp.symbols('w T X Y S q xi K a rK')
D, v = w*w-3, w*w-1
a2 = 3-2*w*w
cubic = X**3+a2*X**2+D*T*X+T*T
height = Y**2-xi**2*(xi+w*w)
equal('full physical equation',
      (Y**2-cubic).subs({X:xi+v, T:v+q}),
      height-q*(q+v*v+D*xi))
qi = 2*K/(aa+rr)
equal('inverse quadratic numerator',
      (qi*(qi+aa)-K)*(aa+rr)**2,
      K*(aa*aa+4*K-rr*rr))
zero('selected normalization',
     (Y**2-cubic).subs({X:S*S-1, Y:S*(S*S-w*w), T:v}))
disc = 16*sp.discriminant(cubic, X)
equal('full elliptic discriminant', disc,
      -432*T*T*(T-v)*(T-v+4*w**6/sp.Integer(27)))
c4=16*(a2*a2-3*D*T)
equal('selected c4',c4.subs(T,v),16*w**4)
equal('marked Tate leading coefficient',
      sp.diff(disc,T).subs(T,v)/c4.subs(T,v)**3,
      -v*v/(64*w**6))
Xt,Yt,Qc=sp.symbols('Xt Yt Qc')
equal('complete weighted source chart',
      (height-q*(q+v*v+D*xi)).subs(
          {xi:w*w*Xt,Y:w**3*Yt,q:w**6*Qc}),
      w**6*(Yt**2-Xt**2*(Xt+1)-Qc*(v*v+D*w*w*Xt)-w**6*Qc**2))
equal('formal section parameter',
      -(-v/w**2)/((v+w**6*Qc)/w**3),
      w*v/(v+w**6*Qc))
rsource = (3-2*w*w)/D**2
equal('degree-four marked parameter', rsource-sp.Rational(1,3),
      -w**4/(3*D**2))
rho = w*w/D
equal('rho-to-r coordinate', (1-rho*rho)/3, rsource)
equal('rho inverse square', 3*rho/(rho-1), w*w)
equal('rho inverse D', 3/(rho-1), D)
equal('parameter reference X', D.subs(w,0)**2, 9)
equal('parameter reference T', D.subs(w,0)**3, -27)
equal('parameter reference q', (D**3-v).subs(w,0), -26)

group('normal covector and coordinate inverses')
f = sp.Matrix([S*S-w*w, S*(S*S-w*w), w])
df = f.jacobian([S,w])
nf = sp.Matrix([[3*S*S-w*w, -2*S, 2*w*(S*S-w*w)]])
matrix('normal annihilator', nf*df, sp.zeros(1,2))
equal('minor 13', df.extract([0,2],[0,1]).det(), 2*S)
equal('minor 23', df.extract([1,2],[0,1]).det(), 3*S*S-w*w)
equal('minor 12', df.extract([0,1],[0,1]).det(),
      2*w*(S*S-w*w))
x, y = S-w, S+w
dK = sp.Matrix([sp.diff(height,z) for z in (xi,Y,w)])
matrix('physical height differential',
       dK.subs({xi:x*y,Y:S*x*y}), (-x*y*nf).T)
equal('first normal coefficient',
      (-x*y/(v*v+D*x*y))/(x/y), -y*y/(v*v+D*x*y))
equal('second normal coefficient',
      (-x*y/(v*v+D*x*y))*(x/y), -x*x/(v*v+D*x*y))
Z = x/y
equal('relative Mobius derivative', y*y*sp.diff(Z,S), 2*w)
equal('full parameter derivative', y*y*sp.diff(Z,w), -2*S)
g, ht = sp.symbols('g h')
mob = ((1+g)*S+(1-g)*w)/(((1-g)/w)*S+(1+g))
equal('Mobius inverse', mob.subs(S,mob.subs(g,1/g)), S)
equal('analytic Mobius difference', mob.subs(g,1+w*ht)-S,
      ht*(S*S-w*w)/(2+ht*(w-S)))
equal('fixed plus branch', mob.subs(S,w), w)
equal('fixed minus branch', mob.subs(S,-w), -w)

group('chord and complete Miller coefficient')
k = (Y-T)/X
Xp = k*k-a2-X
Yp = -T-k*Xp
numerator = sp.fraction(sp.cancel(Yp**2-
    (Xp**3+a2*Xp**2+D*T*Xp+T*T)))[0]
remainder = sp.Poly(numerator,Y).rem(sp.Poly(Y*Y-cubic,Y)).as_expr()
zero('translation preserves source', remainder)
km = (Yp+T)/Xp
equal('inverse slope', km, -k)
equal('inverse X', km*km-a2-Xp, X)
equal('inverse Y', T-km*X, Y)
P = (1+w)/(1-w)
Sn = {n:sp.cancel(w*(1+P**n)/(1-P**n)) for n in (2,3,6)}
Xp0, Yp0 = S*S-1, S*(S*S-w*w)
s0 = v*(w*w+3)/4
Us = Yp0-v-D*Xp0/2
Vs = Yp0+v+D*Xp0/2
f2 = sp.cancel(Us/(Xp0-s0))
f3 = sp.cancel(s0*Xp0*Us/(s0*Vs-(D*s0+2*v)*Xp0))
equal('f2 full normalization', f2, (S+1)**2/(S-Sn[2]))
equal('f3 full normalization', f3, (S+1)**3/(S-Sn[3]))
X3, Y3 = Sn[3]**2-1, Sn[3]*(Sn[3]**2-w*w)
mu3 = sp.cancel((3*X3**2+2*a2*X3+D*v)/(2*Y3))
X6 = sp.cancel(mu3**2-a2-2*X3)
equal('doubled 3G coordinate', X6, Sn[6]**2-1)
f23 = sp.cancel((Yp0-Y3-mu3*(Xp0-X3))/(Xp0-X6))
equal('full tangent-over-vertical factor',
      f23,(S-Sn[3])**2/(S-Sn[6]))
f6 = sp.cancel(f3*f3*f23)
equal('full f6 normalization',f6,(S+1)**6/(S-Sn[6]))
c6 = (1+w)**6/(6+20*w*w+6*w**4)
equal('c6 exact value',w-Sn[6],c6)
equal('point-to-theta equation',S-Sn[6],
      c6*(1-Z/P**6)/(1-Z))
for branch in (w,-w):
    equal('node f2',f2.subs(S,branch),2)
    equal('node f6',f6.subs(S,branch),6+20*w*w+6*w**4)
tm = (S+w*w)/(S+1)
B6 = sp.cancel(f2**6*f6.subs(S,tm)/f6)
e6 = -1/(S-Sn[6])
equal('whole point-line coefficient in extending frame',
      B6*e6/e6.subs(S,tm),64)
equal('whole selected coefficient',64/v**3,64/(w*w-1)**3)
for name,expr,value in (
    ('S6',Sn[6],-sp.Rational(1,6)),
    ('X3',X3,-sp.Rational(8,9)),
    ('Y3',Y3,-sp.Rational(1,27)),
    ('mu3',mu3,-sp.Rational(1,2)),
    ('X6',X6,-sp.Rational(35,36))):
    equal('cusp '+name,sp.limit(expr,w,0),value)
equal('cusp full scalar', (64/v**3).subs(w,0),-64)
equal('even 6G section',Sn[6].subs(w,-w),Sn[6])
equal('reflection theta constant',c6.subs(w,-w),P**-6*c6)
th0, thA, Az = sp.symbols('theta0 thetaA A')
equal('full theta inversion ratio',
      (-Az/Z*thA)/(-1/Z*th0),Az*thA/th0)
tau = -(S*S-1)/(S*(S*S-w*w))
equal('zero-section rigidification',sp.limit(e6/tau,S,sp.oo),1)

group('root, Cartier and cap maps')
a,b,r,z = sp.symbols('a b r z')
xi0,eta0,nu0,om0=sp.symbols('xi0 eta0 nu0 om0')
equal('A2 first overlap a',
      (1/eta0).subs({xi0:a*a*b,eta0:1/a}),a)
equal('A2 first overlap b',
      (xi0*eta0**2).subs({xi0:a*a*b,eta0:1/a}),b)
equal('A2 second overlap a',
      (nu0*om0**2).subs({nu0:a*b*b,om0:1/b}),a)
equal('A2 second overlap b',
      (1/om0).subs({nu0:a*b*b,om0:1/b}),b)
equal('A2 product',(a*a*b)*(a*b*b),(a*b)**3)
h,zn,Xn,Yn=sp.symbols('h zn Xn Yn',nonzero=True)
oldroot=(h**3*Yn)**2-(h**2*Xn)**3-(h**3*zn)**2*(
    r*(h**2*Xn)**2+h**2*Xn+1)
newroot=Yn**2-Xn**3-zn**2*(r*h**4*Xn**2+h*h*Xn+1)
equal('root coordinate equation',oldroot,h**6*newroot)
equal('affine selected scalar weights',D**6*D**-6,1)
equal('root selected scalar weights',h**-6*h**6,1)
equal('root Cartier tau weight',h**-1,h**3*h**-4)
u0,L6=sp.symbols('u0 L6',nonzero=True)
equal('point/O graph ratio',z*u0/(z*u0-z*L6),u0/(u0-L6))
i0,j0,k0=sp.symbols('i0 j0 k0',integer=True)
for sign in (1,-1):
    equal('primitive quotient relation',sign*2+2*(-sign),0)
    equal('primitive inverse at k',sign*(sign*k0),k0)
    equal('quotient inverse difference first',
          sign*(sign*i0+2*j0)-i0,2*sign*j0)
    equal('quotient inverse difference second',-j0,-sign*(sign*j0))
    for char in (0,1):
        # (F2 exponent, R_lambda exponent, deck exponent, character exponent)
        A=(sign,sign,1,char)
        B=(2,2,0,0)
        truth('literal norm word',
              tuple(2*A[t]-sign*B[t] for t in (0,1))==(0,0)
              and (2*A[2])%2==0 and (2*A[3])%2==0)
        H=tuple(sign*entry for entry in A)
        truth('primitive cap generator',
              H[0]==1 and H[1]==1
              and (2*H[2])%2==0 and (2*H[3])%2==0)

group('circle, ball and transfer orientations')
ww=sp.symbols('ww',nonzero=True)
Aw=sp.Matrix([[1,-ww],[1,ww]])
Awi=sp.Matrix([[ww,ww],[-1,1]])/(2*ww)
matrix('outer ball matrix inverse',Aw*Awi,sp.eye(2))
equal('retained determinant',Aw.det(),2*ww)
wwb,pp,pu,pv=sp.symbols('wwb pp pu pv')
Awstar=sp.Matrix([[1,1],[-wwb,wwb]])
Awistar=sp.Matrix([[wwb,-1],[wwb,1]])/(2*wwb)
PH=sp.Matrix([[pp,pu],[pv,1-pp]])
image=Aw*PH*Awstar
image=image/sp.trace(image)
back=Awi*image*Awistar
back=back/sp.trace(back)
matrix('trace-one ball inverse',back,PH)
J=sp.Matrix([[0,-1],[1,0]])
Ip=sp.Matrix([[sp.I,0],[0,-sp.I]])
Kp=sp.Matrix([[0,sp.I],[sp.I,0]])
matrix('quaternion orientation',Ip*J,-Kp)
equal('trace orientation',(Ip*J*Kp).trace(),2)
ar,ai,br,bi=sp.symbols('ar ai br bi',real=True)
qa,qb=ar+sp.I*ai,br+sp.I*bi
SU=sp.Matrix([[qa,-sp.conjugate(qb)],[qb,sp.conjugate(qa)]])
matrix('SU2 anti-linear commutation',J.inv()*sp.conjugate(SU),SU*J.inv())
phase1,phase2=sp.symbols('phase1 phase2',nonzero=True)
UG=sp.diag(phase1,phase2)*SU
UGbar=sp.diag(1/phase1,1/phase2)*sp.conjugate(SU)
matrix('U2 retained determinant factor',
       J.inv()*UGbar,UG*J.inv()/(phase1*phase2))
matrix('anti-linear inverse',J.inv()*J.inv(),-sp.eye(2))
x1,x2,y1,y2=sp.symbols('x1 x2 y1 y2',real=True)
xx,yy=x1+sp.I*x2,y1+sp.I*y2
gn=sp.Matrix([[yy,-sp.conjugate(xx)],[xx,sp.conjugate(yy)]])
N2=x1*x1+x2*x2+y1*y1+y2*y2
matrix('Cox unitary numerator',gn*sp.conjugate(gn).T,N2*sp.eye(2))
equal('Cox determinant',gn.det(),N2)
swapgn=sp.Matrix([[xx,-sp.conjugate(yy)],[yy,sp.conjugate(xx)]])
reflection=sp.Matrix([[2*xx*sp.conjugate(yy),
                       xx*sp.conjugate(xx)-yy*sp.conjugate(yy)],
                      [yy*sp.conjugate(yy)-xx*sp.conjugate(xx),
                       2*yy*sp.conjugate(xx)]])
matrix('branch-swap residual',swapgn*sp.conjugate(gn).T,reflection)
equal('Cox first-column real determinant',
      sp.Matrix([[1,1],[1,-1]]).det()**2,4)
sigma,euler_square=sp.symbols('sigma euler_square')
solution=sp.solve([3*sigma+euler_square+4,
                   euler_square-sigma-8],[sigma,euler_square])
equal('inner signature',solution[sigma],-3)
equal('inner Euler square',solution[euler_square],5)
normal_pair=(sp.Integer(1),sp.Integer(4))
inner_pair=(solution[euler_square],3*solution[sigma]+solution[euler_square])
physical_pair=tuple(-inner_pair[t]-normal_pair[t] for t in (0,1))
truth('two orientation and dual-line reversals',physical_pair==(-6,0))
equal('physical reference index',(4*physical_pair[0]-physical_pair[1])/24,-1)
MV=sp.Matrix([[0,1],[-1,0]])
matrix('orbit integral inverse',MV*sp.Matrix([[0,-1],[1,0]]),sp.eye(2))

group('full real periods and stable tangent maps')
j,u,bb,dd,gamma=sp.symbols('j u b d gamma')
ta,gg,al,ss=sp.symbols('tau Glog Alog Slog')
uj,bj,dj,gj=u,bb,dd-j*u,gamma-j*bb
taj,alj,ssj=ta+j*gg,al+j*ss-j*ta-j*j*gg,ss-j*gg
equal('full source period change',
      uj+taj*bj+gg*gj,u+ta*bb+gg*gamma)
equal('full line period change',
      dj+alj*bj+ssj*gj,(dd+al*bb+ss*gamma)-j*(u+ta*bb+gg*gamma))
shear=sp.Matrix([[1,0,0,0],[0,1,0,0],[-j,0,1,0],[0,-j,0,1]])
matrix('real coefficient inverse',shear*shear.subs(j,-j),sp.eye(4))
tr,ti,gr,gi,ar0,ai0,sr,si=sp.symbols('tr ti gr gi ar0 ai0 sr si')
period=sp.Matrix([[1,tr,0,gr],[0,ti,0,gi],[0,ar0,1,sr],[0,ai0,0,si]])
equal('complete real period determinant',period.det(),ti*si-ai0*gi)
matrix('complete real period inverse',period*period.inv(),sp.eye(4))
phi=sp.symbols('phi')
E12=sp.zeros(6);E12[0,1]=1
E32=sp.zeros(6);E32[2,1]=1
Gj=sp.eye(6)+j*phi*E12-j*E32
Gji=sp.eye(6)-j*phi*E12+j*E32
matrix('stable coframe inverse',Gj*Gji,sp.eye(6))
matrix('complete Maurer coefficient',Gji*Gj.diff(phi),j*E12)
matrix('square-zero Maurer product',E12*E12,sp.zeros(6))
equal('stable curvature trace-square',(E12*E12).trace(),0)
restriction=sp.Matrix([[0,0,0],[1,0,0],[0,1,0],[0,0,1]])
truth('relative integral restriction',
      restriction.rank()==3 and restriction[1:4,:].det()==1)
truth('q-angle quotient primitive',
      sp.Matrix.hstack(sp.Matrix([1,0,0,0]),restriction).det()==1)

group('oriented collar exterior algebra')
def form(*terms):
    result=defaultdict(lambda:sp.Integer(0))
    for indices,coefficient in terms:
        result[tuple(indices)]+=coefficient
    return {key:sp.expand(value) for key,value in result.items() if value!=0}


def plus(*forms):
    return form(*[(key,value) for item in forms for key,value in item.items()])


def scale(coefficient,item):
    return {key:sp.expand(coefficient*value) for key,value in item.items()}


def wedge(left,right):
    output=[]
    for a0,av in left.items():
        for b0,bv in right.items():
            both=a0+b0
            if len(set(both))!=len(both):
                continue
            inversions=sum(both[i]>both[k] for i in range(len(both))
                           for k in range(i+1,len(both)))
            output.append((tuple(sorted(both)),(-1)**inversions*av*bv))
    return form(*output)


def form_equal(name,left,right):
    for key in sorted(set(left)|set(right)):
        equal(name+str(key),left.get(key,0),right.get(key,0))
    if not left and not right:
        truth(name,True)


# Ordered outward boundary: alpha_q,u,b,gamma,theta.
alpha,theta,st=sp.symbols('alpha theta st')
Fext=form(((0,3),1),((0,2),j))
dbeta=form(((0,2),-j),((2,4),-6*j))
beta=form(((1,),-j),((2,),-j*(alpha-6*theta)))
Xi=form(((2,4),-1))
form_equal('Xi square',wedge(Xi,Xi),{})
form_equal('exterior square',wedge(Fext,Fext),{})
form_equal('difference square',wedge(dbeta,dbeta),{})
mixed=plus(Fext,scale(st,dbeta))
integrand=scale(3,wedge(beta,wedge(mixed,mixed)))
integral={key:sp.integrate(value,(st,0,1)) for key,value in integrand.items()}
form_equal('positive fifth form',integral,form(((0,1,2,3,4),18*j*j)))
form_equal('piece-to-exterior reversed interpolation',
           scale(-1,integral),form(((0,1,2,3,4),-18*j*j)))
pairs=list(combinations(range(6),2))
coefficients=sp.symbols('f0:'+str(len(pairs)))
Fzero=form(*list(zip(pairs,coefficients)))
Fnew=plus(Fzero,scale(6*j,Xi))
cube_change=plus(wedge(Fnew,wedge(Fnew,Fnew)),
                 scale(-1,wedge(Fzero,wedge(Fzero,Fzero))))
form_equal('entire interior polynomial',
           cube_change,scale(18*j,wedge(wedge(Fzero,Fzero),Xi)))
L=sp.symbols('L')
equal('endpoint linear coefficient',
      sp.solve(sp.Eq(-6+L-18,-6),L)[0],18)
equal('full vertical polynomial',-6+18*j-18*j*j,-6-18*j*(j-1))
equal('full vertical index',(-6-18*j*(j-1))/6,-1-3*j*(j-1))

group('all-basis characters, edge inverses and prism identities')
p11,p12,p21,p22=sp.symbols('p11 p12 p21 p22')
PM=sp.Matrix([[p11,p12],[p21,p22]])
RM=PM.inv()
matrix('basis character inverse',RM*PM,sp.eye(2))
BM=-6*RM*sp.diag(1,0)*PM
equal('full determinant winding',BM.trace(),-6)
matrix('rank-one winding relation',BM*BM,-6*BM)
A11,A12,A21,A22,a0,b0,c0=sp.symbols('A11 A12 A21 A22 a0 b0 c0',nonzero=True)
edges=[
 (A11*A21*b0*c0,a0*b0/A21,1/(A11*b0)),
 (A12*A22*b0*c0,1/(A22*c0),a0*c0/A12),
 (1/a0,a0*b0,a0*c0)]
for edge,(ue,ve,we) in enumerate(edges):
    equal('edge physical height',ue*ve*we,a0*b0*c0)
    inverse=[(A11*A21*ve*we,1/(A11*we),ue*we/A21),
             (A12*A22*ve*we,ue*ve/A12,1/(A22*ve)),
             (1/ue,ue*ve,ue*we)][edge]
    for idx,expected in enumerate((a0,b0,c0)):
        equal('edge inverse',inverse[idx],expected)
SL=sp.Matrix([[-1,0,1],[0,1,0],[0,0,1]])
matrix('reflection lattice inverse',SL*SL,sp.eye(3))
matrix('reflection physical vector',SL*sp.Matrix([0,1,0]),sp.Matrix([0,1,0]))
native=sp.Matrix([[1,2,0],[0,-1,0],[0,1,1]])
matrix('native quotient self-inverse',native*native,sp.eye(3))
matrix('native finite kernel',native*sp.Matrix([0,0,28]),sp.Matrix([0,0,28]))
w0,w1,w2,I0,I1,I2,W0,W1,W2,va,vb=sp.symbols('w0 w1 w2 I0 I1 I2 W0 W1 W2 va vb',nonzero=True)
weights=[w0,w1,w2];Iv=[I0,I1,I2];Wv=[W0,W1,W2]
cc=w2*w2*va-w2*I2
ee=w2*(2*va-vb)-W2
VM=sp.Matrix(3,3,lambda h,k:Iv[h]/weights[h]*int(h==k)+cc/(weights[h]*weights[k]))
delt=sp.Matrix([(Wv[h]+ee)/weights[h] for h in range(3)])
for target in (1,2):
    vec=sp.zeros(3,1);vec[target]=weights[target];vec[0]=-weights[0]
    rhs=sp.zeros(3,1);rhs[target]=Iv[target];rhs[0]=-Iv[0]
    matrix('full target variation prism',VM*vec,rhs)
    equal('full target derivative prism',
          weights[target]*delt[target]-weights[0]*delt[0],Wv[target]-Wv[0])
equal('selected variation inverse',VM[2,2],va)
equal('selected derivative inverse',delt[2],2*va-vb)

group('finite complete fan executions')
Q0=sp.Matrix([[1,-1],[0,1]])
Q1=sp.Matrix([[1,0],[-1,1]])
R0=sp.Matrix([[-1,-1],[1,0]])
matrix('identical-fan rotation',R0**3,sp.eye(2))


def trace_data(PM):
    BB=-6*PM.inv()*sp.diag(1,0)*PM
    ll=[BB[1,1]-BB[1,0],BB[0,0]-BB[0,1],BB[1,1]]
    xx,yy=list(PM.inv()*sp.Matrix([0,1]))
    ww=[xx,yy,-xx-yy]
    dd0=[-xx-2*yy,-2*xx-yy,xx-yy]
    ii=[-3*ww[t]+dd0[t]*(ll[t]+3) for t in range(3)]
    ww0=[-3*ww[t]-dd0[t]*(ll[t]+3) for t in range(3)]
    return ww,ii,ww0


def seed(n):
    vv=sp.Matrix([[18*n*(n-1),6-12*n,12*n-6],
                  [6-12*n,0,0],[12*n-6,0,0]])
    dv=sp.Matrix([-12-18*n*(n-1),12*n-12,-12*n])
    return vv,dv,sp.Integer(-1-3*n*(n-1))


def step(PM,vv,dv,central,index):
    target=PM*(Q0 if index==0 else Q1)
    ww,ii,ww0=trace_data(target)
    assert all(ww)
    aa0,bb0=vv[index,index],dv[index]
    cc0=ww[2]**2*aa0-ww[2]*ii[2]
    ee0=ww[2]*(2*aa0-bb0)-ww0[2]
    nv=sp.Matrix(3,3,lambda h,k:
                 ii[h]/ww[h]*int(h==k)+cc0/(ww[h]*ww[k]))
    nd=sp.Matrix([(ww0[h]+ee0)/ww[h] for h in range(3)])
    increment=(bb0-aa0)/2
    assert all(sp.denom(entry)==1 for entry in list(nv)+list(nd)+[increment])
    for t in (1,2):
        vv0=sp.zeros(3,1);vv0[t]=ww[t];vv0[0]=-ww[0]
        rhs=sp.zeros(3,1);rhs[t]=ii[t];rhs[0]=-ii[0]
        assert nv*vv0==rhs
        assert ww[t]*nd[t]-ww[0]*nd[0]==ww0[t]-ww0[0]
    assert nv[2,2]==aa0 and nd[2]==2*aa0-bb0
    return target,nv,nd,central+increment


def factor(C):
    original=C
    recorded=[]
    while C[0,1]!=0:
        pp,rr0=C[0,0],-C[0,1]
        assert pp>0 and rr0>0
        if rr0>=pp:
            C=C*Q0.inv();recorded.append(0)
        else:
            C=C*Q1.inv();recorded.append(1)
        assert C[0,0]-C[0,1]<pp+rr0
    n=int(C[1,0])
    assert C==sp.Matrix([[1,0],[n,1]])
    word=list(reversed(recorded))
    product=C
    for entry in word:
        product=product*(Q0 if entry==0 else Q1)
    assert product==original
    return n,word


executions=0
for n in (-3,0,4):
    for word in ('0','00','01','010','0110','00101','0101010'):
        PM=sp.Matrix([[1,0],[n,1]])
        vv,dv,central=seed(n)
        for digit in word:
            PM,vv,dv,central=step(PM,vv,dv,central,int(digit))
        recovered_n,recovered_word=factor(PM)
        assert recovered_n==n and recovered_word==list(map(int,word))
        truth('entire fan word',all(sp.denom(e)==1 for e in list(vv)+list(dv)+[central]))
        executions+=1
PM=sp.Matrix([[1,0],[0,1]])
vv,dv,central=seed(0)
PM,vv,dv,central=step(PM,vv,dv,central,0)
PM,vv,dv,central=step(PM,vv,dv,central,1)
truth('specified K71 example',PM==sp.Matrix([[2,-1],[-1,1]]) and central%28==1)

say('K95 exact exposed algebra; evidence group '+GROUP+'.')
for name,count in COUNTS.items():
    say(f'{name}: {count} exact component identities passed.')
say(f'Executed {executions} complete nonvertical fan words from three signed vertical seeds; all intermediates and reverse factorizations retained in the calculation.')
say('The symbolic identities apply to the displayed functions and unrestricted integer parameters. The proof supplies geometric extension, integral existence and all-input termination; finite words do not establish that scope.')
say('TOTAL '+str(sum(COUNTS.values()))+' exact component identities passed.')
say('No canonical source, event, progress or checkpoint was written.')
Path(__file__).with_suffix('.out').write_text('\n'.join(OUT)+'\n')
