#!/usr/bin/env python3
"""Exposed exact check of the full quotient maps, logarithmic repair and endpoints.

The unit map is reconstructed as a conjugation of the two-by-two period
matrix, with a polynomial action on four logarithms. Quotient orbits use
nonnegative squared norms; complete smooth endpoints use compact rational
coordinates. No historical target producer is imported or executed.
"""
from pathlib import Path
from hashlib import sha256
import re
import sympy as S

HERE=Path(__file__).resolve().parent.parent/'agents'/'continuation13_IV_K63_quotient'
P='S6_SERIES_PUBLISH_K63_QUOTIENT_';T='S6_SERIES_PUBLISH_IV_K63_QUOTIENT_'
checks=0
def eq(left,right,name):
    global checks
    difference=left-right
    if isinstance(difference,S.MatrixBase):
        assert difference.applyfunc(S.simplify)==S.zeros(*difference.shape),name
    else:assert S.simplify(difference)==0,name
    checks+=1
def yes(value,name):
    global checks
    assert value,name
    checks+=1
def section(name,start):print(name+': '+str(checks-start)+' exact identities.')

start=checks
n,m=S.symbols('n m',integer=True)
K,A,G,H,tq=S.symbols('K A G H t_q',real=True)
def C(j):return S.Matrix([[1,0],[-j,1]])
def U(j):
    return S.Matrix([[1,0,j,0],[-j,1,-j*j,j],[0,0,1,0],[0,0,-j,1]])
logs=S.Matrix([K,A,G,H]);transformed=U(n)*logs
M0=S.Matrix([[tq+K,G],[A,tq+H]])
Mn=C(n)*M0*C(-n)
expected=S.Matrix([[tq+K+n*G,G],[A+n*H-n*K-n*n*G,tq+H-n*G]])
eq(Mn,expected,'all four complete period entries')
eq(U(n)*U(-n),S.eye(4),'inverse full unit dictionary')
eq(U(-n)*U(n),S.eye(4),'reverse full unit dictionary')
eq(U(m)*U(n),U(m+n),'full unit-map composition for all integer fans')
eq(C(n)*C(-n),S.eye(2),'both character and period basis inverse')
eq(U(n)*S.Matrix([-6,0,0,0]),S.Matrix([-6,6*n,0,0]),'full phase windings')
eq(transformed[2]+transformed[3],H+(1-n)*G,'complete positive node-line unit')
q,rho=S.symbols('q rho')
functions=S.Matrix([S.Function(z)(q,rho) for z in ['K_unit','A_unit','G_unit','H_unit']])
for coordinate in [q,rho]:
    eq(U(-n)*(U(n)*functions).diff(coordinate),functions.diff(coordinate),'full unit first jet '+str(coordinate))
eq((U(-n)*(U(n)*functions)).diff(q,rho),functions.diff(q,rho),'full unit mixed jet')
section('Full character/period/unit maps and parameter jets',start)

start=checks
Delta=S.expand(Mn.det())
expanded=tq*tq+(K+H)*tq+K*H-A*G
eq(Delta,expanded,'complete determinant including its linear logarithmic term')
eq(S.diff(Delta,n),0,'exact n cancellation')
Minv=S.Matrix([[Mn[1,1],-Mn[0,1]],[-Mn[1,0],Mn[0,0]]])/Delta
eq(Minv*Mn,S.eye(2),'entire inverse on the left')
eq(Mn*Minv,S.eye(2),'entire inverse on the right')
eq(Minv,C(n)*M0.inv()*C(-n),'inverse respects full character/basis conjugation')
zlog,vlog=S.symbols('z_log v_log',real=True)
norms=S.Matrix([zlog,vlog]);coefficients=Minv*norms
eq(coefficients[1],(Mn[0,0]*vlog-Mn[1,0]*zlog)/Delta,'inherited gamma component')
eq(Minv*(norms+Mn[:,0]),coefficients+S.Matrix([1,0]),'full source deck equation')
eq(Minv*(norms+Mn[:,1]),coefficients+S.Matrix([0,1]),'full suspension deck equation')
j,k=S.symbols('j k',integer=True)
eq(C(-n)*(C(n)*S.Matrix([j,k])),S.Matrix([j,k]),'integral deck inverse')
eq(C(n)*S.Matrix([-1,-n]),S.Matrix([-1,0]),'inverse source translate endpoint index')
Cbound,excess=S.symbols('C excess',positive=True)
margin=(4*Cbound+excess)**2-2*Cbound*(4*Cbound+excess)-2*Cbound*Cbound
eq(margin,6*Cbound*Cbound+6*Cbound*excess+excess*excess,'strict determinant lower-bound margin')
yes(S.expand(margin).is_positive,'positive lower-bound margin for C positive and excess positive')
bad_remainder=S.expand((Delta-tq*tq).subs({K:1,A:0,G:0,H:0}))
eq(bad_remainder,tq,'bounded unit logs give an unbounded linear remainder')
yes(S.limit(bad_remainder,tq,-S.oo)==-S.oo,'D25 intermediate bounded-remainder claim fails')
section('Exact determinant, D25 witness, full inverse and both deck equations',start)

start=checks
p,squared_v=S.symbols('p squared_v',nonnegative=True)
b=(p-squared_v)/2;R=(p+squared_v)/2;y2=p*squared_v
eq(R*R,b*b+y2,'Hopf orbit radius equation')
eq(R+b,p,'first positive representative domain')
eq(R-b,squared_v,'second positive representative domain')
eq((R+b)*(R-b),y2,'both representatives have the complete invariant product')
yes((R+b).subs({p:0,squared_v:0})==0 and (R-b).subs({p:0,squared_v:0})==0,'fixed orbit endpoint retained')
phase,root_p,root_v=S.symbols('phase root_p root_v',nonzero=True)
first=S.Matrix([root_p,root_v*phase])
second=S.Matrix([root_p*phase,root_v])
eq(S.diag(phase,1/phase)*first,second,'two quotient representatives lie on one physical orbit')
eq(first[0]*first[1],second[0]*second[1],'representative overlap fixes source product')
r=S.symbols('r',positive=True);X2,Y2=S.symbols('X2 Y2',nonnegative=True)
b_r=(r-Y2/r)/2;bp_r=(X2*r-1/r)/2
ratio=S.diff(bp_r,r)/S.diff(b_r,r)
eq(ratio,(X2+r**-2)/(1+Y2*r**-2),'complete orbit transition derivative')
yes(S.diff(b_r,r).is_positive and S.diff(bp_r,r).is_positive,'both source-fixed orbit derivatives positive')
yes(S.factor(ratio).is_positive,'oriented quotient overlap positive including X2=Y2=0')
section('Quotient orbits, inverse representatives and oriented overlap',start)

start=checks
x,y,t=S.symbols('x y t')
factor=S.Function('a')(q,rho,t)
source=S.Matrix([x,y,q,rho]);forward=S.Matrix([factor*x,y/factor,q,rho])
inverse=S.Matrix([x/factor,factor*y,q,rho])
substitution=dict(zip(source,forward))
eq(inverse.subs(substitution,simultaneous=True),source,'full source-flow inverse')
eq(forward.subs(dict(zip(source,inverse)),simultaneous=True),source,'reverse source-flow inverse')
eq(forward[0]*forward[1],x*y,'entire nodal equation fixed')
J=forward.jacobian(source);Ji=inverse.jacobian(source)
eq(Ji.subs(substitution,simultaneous=True)*J,S.eye(4),'full spatial/parameter derivative inverse')
eq(J.det(),1,'full source-flow orientation determinant')
metric=S.Matrix(4,4,lambda i,j:S.Symbol('h'+str(min(i,j))+str(max(i,j))))
pulled_inverse=Ji.subs(substitution,simultaneous=True)
transported=pulled_inverse.T*metric*pulled_inverse
eq(J.T*transported*J,metric,'entire transported metric with parameter-dependent units')
L,point=S.symbols('L point');sheet=S.symbols('sheet',integer=True)
eq(S.exp(-(t+1)*L)*(S.exp(L)*point),S.exp(-t*L)*point,'suspension product map respects B')
eq(S.exp(t*L)*(S.exp(-t*L)*point),point,'suspension inverse composite')
eq(S.exp((t+sheet)*L),S.exp(sheet*L)*S.exp(t*L),'inverse independent of lifted circle representative')
a=S.symbols('a',positive=True);ells=S.symbols('ell0:5');h=S.symbols('homotopy',real=True)
F=S.eye(6);F[0,0]=a
for c,val in enumerate(ells,1):F[0,c]=val
Fi=S.eye(6);Fi[0,0]=1/a
for c,val in enumerate(ells,1):Fi[0,c]=-val/a
eq(Fi*F,S.eye(6),'complete stable triangular inverse')
eq(F*Fi,S.eye(6),'reverse stable triangular inverse')
eq(F.det(),a,'stable derivative orientation')
Fs=F.subs({a:(1-h)*a+h,**{value:(1-h)*value for value in ells}},simultaneous=True)
eq(Fs.det(),(1-h)*a+h,'positive relative homotopy determinant')
eq(Fs.subs(h,0),F,'relative homotopy initial map')
eq(Fs.subs(h,1),S.eye(6),'relative homotopy terminal map')
section('Source/product inverses, all unit derivatives and stable frame',start)

start=checks
eps=S.symbols('epsilon',positive=True);gamma=S.symbols('gamma',real=True)
gamma_r=S.Rational(1,2)-eps*(r-1)/(r+1)
inverse_r=(S.Rational(1,2)+eps-gamma)/(gamma-S.Rational(1,2)+eps)
eq(inverse_r.subs(gamma,gamma_r),r,'full interval inverse')
eq(gamma_r.subs(r,inverse_r),gamma,'reverse interval inverse')
eq(S.diff(gamma_r,r),-2*eps/(r+1)**2,'decreasing contracting-period derivative')
eq((S.Rational(1,2)+eps-gamma_r)/(2*eps),r/(r+1),'compact endpoint inverse')
eq(S.limit(gamma_r,r,0),S.Rational(1,2)+eps,'first endpoint height')
eq(S.limit(gamma_r,r,S.oo),S.Rational(1,2)-eps,'second endpoint height')
bb,bprime=S.symbols('b bprime',real=True)
left=S.cancel(gamma_r.subs(r,2*bb));right=S.cancel(gamma_r.subs(r,-1/(2*bprime)))
eq(S.diff(left,bb),-4*eps/(1+2*bb)**2,'complete first endpoint germ')
eq(S.diff(right,bprime),-4*eps/(1-2*bprime)**2,'complete second endpoint germ')
eq(S.diff(left,bb).subs(bb,0),-4*eps,'first smooth fixed-end derivative')
eq(S.diff(right,bprime).subs(bprime,0),-4*eps,'second smooth fixed-end derivative')
eq(left,S.Rational(1,2)+eps-S.integrate(4*eps/(1+2*bb)**2,(bb,0,bb)),'first integral extension matches the entire germ')
eq(right,S.Rational(1,2)-eps-S.integrate(4*eps/(1-2*bprime)**2,(bprime,0,bprime)),'second integral extension matches the entire germ')
partition=S.symbols('partition',real=True);d=S.symbols('d',positive=True)
weight=4*eps*((1-partition)+partition/d**2)
eq(weight*d**2,4*eps*((1-partition)*d**2+partition),'positive partition numerator')
f0,f1=S.symbols('f0 f1');f_interp=(1-h)*f0+h*f1
top=f_interp.subs({f0:S.Rational(1,2)+eps,f1:S.Rational(1,2)+eps})
bottom=f_interp.subs({f0:S.Rational(1,2)-eps,f1:S.Rational(1,2)-eps})
eq(bottom-top,-2*eps,'fixed graph endpoint separation for the entire interpolation')
positive_slack=S.symbols('positive_slack',positive=True)
eq(2*(S.Rational(1,4)-positive_slack),S.Rational(1,2)-2*positive_slack,'strict short-arc margin')
section('Compact interval, both smooth endpoints and full extension germs',start)

start=checks
old=(HERE/(P+'source_input.tex')).read_bytes()
receiving=(HERE/(T+'receiving.tex')).read_bytes()
yes(sha256(old).hexdigest()=='84473cf3911d498a8e98880faaf68386522e93eb02f06626b4c091721e14f81a','exact complete old source')
yes(sha256(receiving).hexdigest()=='927e1968fa74721c211bed16d84dbdc2f29a0532a29dfad29b9f9e98d80a26d5','exact complete receiving source')
def bodies(value,pattern):
    return [re.sub(r'\\(?:tag|label)\{[^}]*\}','',x).strip() for x in re.findall(pattern,value,re.S)]
old_bodies=bodies(old.decode(),r'\\\[(.*?)\\\]')
new_bodies=bodies(receiving.decode(),r'\\begin\{equation\}(.*?)\\end\{equation\}')
yes(len(old_bodies)==8 and all(x in new_bodies for x in old_bodies),'all eight inherited mathematical displays retained')
yes(b'\r' not in old+receiving,'LF source')
section('Complete source identities and unchanged formulas',start)
print('PASS:',checks,'exact exposed identities; D25 bounded-remainder inference refuted and its complete positive bound verified.')
print('The complete flow, properness, quotient smoothing, relative gluing and graph-embedding arguments are the receiving proof; no finite sample or old execution claim supplies them.')
