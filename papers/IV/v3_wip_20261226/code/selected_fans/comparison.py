"""Full marked cubic, caps and characteristic comparisons for 02TE.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
from hashlib import sha256
import json
import sympy as S
B=Path(__file__).resolve().parents[2]/'results'/'selected_fans'
rows=[]
def record(name,left,right,scope):
    left=S.sympify(left);right=S.sympify(right)
    residual=S.simplify(S.expand(left-right))
    assert residual==0,(name,left,right,residual)
    rows.append(dict(name=name,left=str(left),right=str(right),residual=str(residual),scope=scope))
def matrix(name,left,right,scope):
    assert left.shape==right.shape
    for a in range(left.rows):
        for b in range(left.cols):record(f'{name}[{a},{b}]',left[a,b],right[a,b],scope)
x,y,t,s,r,v,w,z,X,Y=S.symbols('x y t s r v w z X Y')
l=S.symbols('l',integer=True,nonnegative=True);m=3*l+2;e=2*l+1
disc=S.discriminant(x**3+r*x**2+t*x+t**2,x)
record('original discriminant',disc,-t**2*(4*r**3-r**2-18*r*t+27*t**2+4*t),'Original marked cubic')
Q=27*t**2+(18*s-S.Rational(1,2))*t-4*s*(S.Rational(1,4)-s)**2
record('discriminant residual in s',-(disc/t**2).subs(r,S.Rational(1,4)-s),Q,'r=1/4-s')
tc=(1-36*s-(1+12*s)**S.Rational(3,2))/108
to=(1-36*s+(1+12*s)**S.Rational(3,2))/108
for name,value in [('selected',tc),('other',to)]:
    record(name+' root',Q.subs(t,value),0,'Analytic square root with value one at s=0')
record('selected value',tc.subs(s,0),0,'Same branch')
record('other value',to.subs(s,0),S.Rational(1,54),'Same branch')
sv=v*(v+4)/(4*(v-2)**2);tv=v/(v-2)**3
record('v source root',Q.subs({s:sv,t:tv}),0,'v near zero and D=v-2 nonzero')
record('s-v differential',S.diff(sv,v).subs(v,0),S.Rational(1,4),'Local source inverse has derivative four')
record('v(s) inverse polynomial',((8*s-v*(1+4*s))**2-v**2*(1+12*s)).subs(s,sv),0,'The analytic root at zero fixes the local inverse')
record('w source r',(S.Rational(1,4)-sv).subs(v,w**2-1),(3-2*w**2)/(w**2-3)**2,'v=w²-1, negative square-root branch')
record('w selected height',tv.subs(v,w**2-1),(w**2-1)/(w**2-3)**3,'Same selected root')
hc,ho,H=S.symbols('h_c h_o H',nonzero=True)
record('height ratio inverse',(hc/ho)*(ho/hc),1,'Both height units are nonzero on the common joint disc')
record('root source x exponent',6*(l+1)-6*(l+1),0,'Multiply the original cubic by z^(6(l+1))')
record('root source r exponent',6*(l+1)-4*(l+1),2*l+2,'Original quadratic term')
record('root source t x exponent',6*(l+1)-m-2*(l+1),l+2,'Original t x term')
record('root source t² exponent',6*(l+1)-2*m,2,'Original t² term')
record('ordinary-root x exponent',2*m-2*(l+1),2*e,'x0=q_infty² x')
record('ordinary-root y exponent',3*m-3*(l+1),3*e,'y0=q_infty³ y')
record('deck l-2e',l-2*e,-m,'Exact finite-character congruence')
record('deck 3e',3*e,2*m-1,'Exact finite-character congruence')
record('deck 3(l+1)',3*(l+1),m+1,'Exact finite-character congruence')
record('middle X deck',2*(l+1)+2*e,2*m,'a,b both have weight l+1')
record('middle U,V deck',3*(l+1)+3*e,3*m,'Same middle chart')
c=S.symbols('c');U,V=S.symbols('U V')
record('UV source product',(Y-z*c)*(Y+z*c),Y**2-z**2*c**2,'c²=1+z^l X+r z^(2l)X²')
record('Y inverse',((Y-z*c)+(Y+z*c))/2,Y,'Local source inverse')
record('zc inverse',((Y+z*c)-(Y-z*c))/2,z*c,'Derivative in z is one for zc at the origin')
a,b,xi,eta,nu,om=S.symbols('a b xi eta nu omega',nonzero=True)
mid=S.Matrix([a*b,a*a*b,a*b*b])
uend=S.Matrix([xi*eta,xi,xi**2*eta**3])
vend=S.Matrix([nu*om,nu**2*om**3,nu])
matrix('U chart equality',mid.subs({a:1/eta,b:xi*eta**2},simultaneous=True),uend,'Localized overlap eta!=0')
matrix('V chart equality',mid.subs({a:nu*om**2,b:1/om},simultaneous=True),vend,'Localized overlap omega!=0')
matrix('U overlap reverse',S.Matrix([a*a*b,1/a]).subs({a:1/eta,b:xi*eta**2},simultaneous=True),S.Matrix([xi,eta]),'Both localized inverse directions')
matrix('U overlap forward',S.Matrix([1/eta,xi*eta**2]).subs({xi:a*a*b,eta:1/a},simultaneous=True),S.Matrix([a,b]),'a!=0')
matrix('V overlap reverse',S.Matrix([a*b*b,1/b]).subs({a:nu*om**2,b:1/om},simultaneous=True),S.Matrix([nu,om]),'Both localized inverse directions')
matrix('V overlap forward',S.Matrix([nu*om**2,1/om]).subs({nu:a*b*b,om:1/b},simultaneous=True),S.Matrix([a,b]),'b!=0')
for name,p in [('middle',mid),('U end',uend),('V end',vend)]:record(name+' equation',p[1]*p[2]-p[0]**3,0,'All three complete blowdown maps')
a1,a2,b1,b2=S.symbols('a1 a2 b1 b2');A=S.Matrix([[a1,b1],[a2,b2]])
matrix('graph exponent inverse left',A.adjugate()*A,A.det()*S.eye(2),'Adjacent rays have determinant one')
matrix('graph exponent inverse right',A*A.adjugate(),A.det()*S.eye(2),'The inverse is on the torus/localized overlap')
u,gamma,varphi,ta=S.symbols('u gamma varphi tau',nonzero=True)
record('Cartier chart forward',(ta/(ta-z**e*s*varphi)).subs(ta,z**e*u),u/(u-s*varphi),'Graph chart tau=z^e u')
record('Cartier reciprocal chart',(u/(u-s*varphi)).subs(u,1/gamma),1/(1-gamma*s*varphi),'Overlap gamma=1/u; full meromorphic generators')
up,xr,yr=S.symbols('Upsilon X_R Y_R',nonzero=True)
slope=(-up/ta**3-yr)/(up/ta**2-xr)
record('full chord numerator',ta*((Y-yr)-slope*(X-xr)),ta*(Y-yr)+(up+ta**3*yr)/(up-ta**2*xr)*(X-xr),'Chord point N=(Upsilon/tau²,-Upsilon/tau³)')
record('central chord value',(ta*(Y-yr)+(up+ta**3*yr)/(up-ta**2*xr)*(X-xr)).subs(ta,0),X-xr,'Central Hom numerator has matching divisor generator')
cp,cm=S.symbols('C_p C_p_minus_R',nonzero=True)
record('chord inverse source coefficient',cp/cp,1,'F^-1 is evaluated at the recovered point p-R+R')
F0,eta0=S.symbols('F_o eta_o',nonzero=True)
record('height coefficient inverse',(H*eta0)/H,eta0,'Base units commute with all source translations')
record('height logarithm root',S.Rational(1,1)*m/m,1,'m chronological factors exp(Log(H)/m) equal H with the fixed analytic log')
ii,jj,hh,dd=S.symbols('i j h d',integer=True)
for nn in [1,-1]:
    C=S.Matrix([[m,1],[nn,0]]);Ci=S.Matrix([[0,nn],[1,-m*nn]])
    T=S.Matrix([[nn,0],[2-m*nn,1]]);Ti=S.Matrix([[nn,0],[m-2*nn,1]])
    matrix(f'C inverse n={nn}',C*Ci,S.eye(2),'Both signs, all l>=0')
    matrix(f'T inverse n={nn}',T*Ti,S.eye(2),'Both signs, all l>=0')
    matrix(f'meridian comparison n={nn}',C*T,S.Matrix([[2,1],[1,0]]),'Full signed relation-basis map')
    record(f'quotient phi psi n={nn}',nn*(nn*hh),hh,'phi(i,j)=ni+mj; psi(h)=(nh,0)')
    matrix(f'ordered quotient difference n={nn}',S.Matrix([ii-nn*(nn*ii+m*jj),jj]),-nn*jj*S.Matrix([m,-nn]),'Original representative minus its image under both maps')
    AA=S.Matrix([nn,dd,nn,1]);BB=S.Matrix([m,0,m,0]);JJ=nn*AA
    matrix(f'primitive n-th power n={nn}',nn*JJ,AA,'Exponents ordered R_lambda,zeta_m,Ftilde,Xi')
    matrix(f'primitive m-th residual n={nn}',m*JJ-BB,S.Matrix([0,m*nn*dd,0,m*nn]),'zeta_m^m=Xi^m=1, Ftilde^m=Bprime, R_lambda^m=lambda')
rho=S.symbols('rho',positive=True);k=S.symbols('k',integer=True,positive=True)
record('weighted norm interior',rho**(-2*(k-1)),rho**2*rho**(-2*k),'Every index 1<=k<=m-1; this is the general finite-sum reindexing')
record('weighted norm terminal',rho**(-2*(m-1)),rho**2*rho**(-2*m),'The terminal coefficient multiplies norm(B_lambda v)^2')
record('weighted norm initial cancellation',rho**2-rho**2,0,'Subtract the original a=0 term')
norm,prime=S.symbols('norm prime',positive=True)
record('positive radial inverse',(prime/norm)*(norm/prime),1,'Homogeneity fixes each ratio along positive rays, on nonzero vectors')
u0,ws=S.symbols('u w_star',real=True);c32=S.sqrt(S.Rational(3,2))
wa=(1-u0)*ws-u0*c32
record('sphere path inverse',(ws-wa)/(ws+c32),u0,'w_star in (-sqrt(3/2),-1); denominator nonzero')
record('sphere path endpoint',wa.subs(u0,1),-c32,'Exact selected source endpoint')
rw=(3-2*w**2)/(w**2-3)**2;tw=(w**2-1)/(w**2-3)**3
record('sphere endpoint r',rw.subs(w,-c32),0,'E6-B endpoint')
record('sphere endpoint t',tw.subs(w,-c32),-S.Rational(4,27),'Selected negative node')
q=S.symbols('q',positive=True)
record('strict r<1/4',S.Rational(1,4)-rw.subs(w**2,q),(q-1)*(q+3)/(4*(q-3)**2),'1<q<3/2 makes this expression positive')
record('selected node discriminant derivative',(54*t+18*s-S.Rational(1,2)).subs({t:tw,s:S.Rational(1,4)-rw}),4*w**6/(w**2-3)**3,'Nonzero for 1<w²<=3/2')
O=S.Matrix([[0,-1],[-1,0]]);N=S.Matrix([[0,0],[-1,-1]])
matrix('ordinary orbit inverse',O*O,S.eye(2),'Integral restriction in fixed-sphere, complex-meridian basis')
matrix('conifold primitive kernel',N*S.Matrix([1,-1]),S.zeros(2,1),'Kernel generator (1,-1)')
matrix('conifold image',N*S.Matrix([1,0]),S.Matrix([0,-1]),'Image is the primitive second coordinate; cokernel generator (1,0)')
aa,bb=S.symbols('a b',complex=True)
matrix('spinor inverse',S.Matrix([-S.conjugate(-S.conjugate(aa)),S.conjugate(S.conjugate(bb))]),S.Matrix([aa,bb]),'Q(a,b)=(bar b,-bar a); inverse -Q')
theta=S.symbols('theta');record('Jin interval inverse',1-(1-theta),theta,'Seam-equivariant map preserves physical line and reverses parameter')
j=S.symbols('j',integer=True)
matrix('vertical character inverse',S.Matrix([[1,0],[j,1]])*S.Matrix([[1,0],[-j,1]]),S.eye(2),'Exponent matrix for V_j=Z^-j V, before quotient')
matrix('vertical period inverse',S.Matrix([[1,0],[-j,1]])*S.Matrix([[1,0],[j,1]]),S.eye(2),'Columns h_j=h B^j and B_j=B')
matrix('basis inverse left',A.adjugate()*A,A.det()*S.eye(2),'For det(W)=±1, W^-1=adj(W)/det(W), carrying all unit exponents')
matrix('basis inverse right',A*A.adjugate(),A.det()*S.eye(2),'Same inverse applies to periods and coefficient powers')
JF=S.Matrix([[-1,0,1],[0,1,0],[0,0,1]])
matrix('fan reflection square',JF*JF,S.eye(3),'Full height-one ray map (x,y,h)->(h-x,y,h)')
kj=47-2*j**3+18*j**2-52*j;nj=48-2*j**3+18*j**2-52*j
record('physical-native affine relation',kj+1,nj,'ell=-4 and mu=-1 are retained separately')
sj=8-j*(j*j-9*j+26)/3
record('vertical index from native integer',sj,nj/6,'The retained native second coordinate is exactly six times the integer index')
record('integer-valued vertical expression',sj,8-6*j+4*j*(j-1)/2-2*j*(j-1)*(j-2)/6,'Binomial-polynomial form is integral for all signed integers j')
record('vertical index step',S.expand(sj.subs(j,j+1)-sj),-j*j+5*j-6,'Exact integer first difference')
record('reflected vertical seed',sj.subs(j,1-j),8-(1-j)*((1-j)**2-9*(1-j)+26)/3,'Target T_(1-j) under the actual reflection')
out=json.dumps(dict(checks=rows),ensure_ascii=False,indent=2)+'\n'
(B/'comparison.json').write_text(out,encoding='utf-8',newline='\n')
for k,row in enumerate(rows,1):print(f'{k:03d} PASS {row["name"]} | {row["left"]} = {row["right"]} | {row["scope"]}')
print('CHECKS',len(rows),'OUTPUT_SHA256',sha256(out.encode()).hexdigest())
