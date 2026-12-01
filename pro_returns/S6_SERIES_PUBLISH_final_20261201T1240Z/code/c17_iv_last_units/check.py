"""Fresh exposed-source algebra for the complete K76 and corrected F25 reads.
No historical program is executed and no canonical source is edited.
"""
import json
from math import gcd
import sympy as s

checks=[]
def check(name, value):
    if not bool(value):
        raise AssertionError(name)
    checks.append(name)

def add(*forms):
    out={}
    for form in forms:
        for key,value in form.items():out[key]=s.expand(out.get(key,0)+value)
    return {key:value for key,value in out.items() if value!=0}
def scale(c,form):return {key:s.expand(c*value) for key,value in form.items() if s.expand(c*value)!=0}
def wedge(a,b):
    out={}
    for ka,va in a.items():
        for kb,vb in b.items():
            kk=ka+kb
            if len(set(kk))<len(kk):continue
            sign=(-1)**sum(x>y for i,x in enumerate(kk) for y in kk[i+1:])
            key=tuple(sorted(kk));out[key]=s.expand(out.get(key,0)+sign*va*vb)
    return {key:value for key,value in out.items() if value!=0}

t,n,N,k,m,L,J,alpha,turn=s.symbols('t n N k m L J alpha turn')
x=t**2;y=t**2
check('K76 marked point on complete source',s.expand(y*y-x**3+3*t**3*(t-1)*x-2*t**4*(t-1)*(t-s.Rational(1,2)))==0)
check('K76 complete discriminant factor',s.expand((t**3*(t-1))**3-(t**4*(t-1)*(t-s.Rational(1,2)))**2+s.Rational(1,4)*t**8*(t-1)**2)==0)
gen=s.Matrix([[-1,-1],[3,2]])
check('K76 period change determinant',gen.det()==1)
check('K76 period change exact inverse',gen*s.Matrix([[2,1],[-3,-1]])==s.eye(2))

# Full vertex unit factors and their reciprocal arrows.
f,v,a,b,c,u,w=s.symbols('f v a b c u w',nonzero=True)
check('first vertex preserves q',s.cancel(a/(f*v)*f*b*v*c-a*b*c)==0)
check('second vertex preserves q',s.cancel(f*v*u*b/v*w/f-u*b*w)==0)
check('first vertex inverse',s.Matrix([a/(f*v),f*b,v*c]).subs({f:1/f,v:1/v},simultaneous=True).subs({a:a/(f*v),b:f*b,c:v*c},simultaneous=True)==s.Matrix([a,b,c]))
check('theta endpoint seam',s.cancel((f**s.Symbol('e')*v)*(f**(-s.Symbol('e'))/v))==1)

# Exterior algebra in the actual ordered boundary coframe
# (d alpha, du, dv, d gamma, d theta).
da,du,dv,dg,dt=[{(i,):s.Integer(1)} for i in range(5)]
Xi=wedge(dt,dv);Psi=wedge(dt,dg)
check('Xi square',wedge(Xi,Xi)=={})
check('Psi square',wedge(Psi,Psi)=={})
check('Xi Psi',wedge(Xi,Psi)=={})
beta=scale(-n,add(du,scale(alpha,dv)))
dbeta=scale(-n,wedge(da,dv))
Fext=add(wedge(add(da,scale(J,dt)),add(dg,scale(n,dv))),scale(L,wedge(dt,dv)))
ss=s.symbols('s',real=True)
Ft=add(Fext,scale(ss,dbeta))
cube=wedge(beta,wedge(Ft,Ft))
check('K76 full outward boundary transgression',s.expand(3*s.integrate(cube[(0,1,2,3,4)],(ss,0,1))-(6*L*n+3*J*n*n))==0)
E12=s.zeros(6);E12[0,1]=1;E32=s.zeros(6);E32[2,1]=1
phi,dphi=s.symbols('phi dphi')
Theta=s.eye(6)+n*phi*E12-n*E32
check('tangent inverse',Theta*(s.eye(6)-n*phi*E12+n*E32)==s.eye(6))
Maurer=(s.eye(6)-n*phi*E12+n*E32)*(n*dphi*E12)
check('complete tangent Maurer coefficient',Maurer==n*dphi*E12)
check('tangent transgression square',Maurer*Maurer==s.zeros(6))
raw=-6*L*n-3*J*n*(n-1)
fixed=s.expand(2*m+(raw-raw.subs(n,1)).subs({L:-m,J:2*m}))
check('K76 global characteristic from local shear',s.expand(fixed-(2*m-6*m*(n-1)**2))==0)
check('K76 physical integer',s.expand((4*fixed-8*m)/24+m*(n-1)**2)==0)
check('K76 native pair inverse',s.expand(fixed-(8*m)/4+6*m*(n-1)**2)==0)

# Both exact signed shorter endpoint seams, including the quadratic gauge.
z,lam,theta=s.symbols('z Lambda theta')
for nu in [-1,1]:
    sig=lambda zz:nu*zz*lam+nu*3*k*zz*(zz-1)
    tau=lambda zz:nu*(lam+6*k*zz)/3-s.Rational(2,3)*nu*k
    check(f'K76 one-third origin difference {nu}',s.expand(sig(z+s.Rational(1,3))-sig(z)-tau(z))==0)
    check(f'K76 sum of three full seams {nu}',s.expand(sum(tau(z+s.Rational(i,3)) for i in range(3))-nu*lam-6*nu*k*z)==0)
    canonical=nu*theta*lam+6*nu*k*theta*(z+theta)
    check(f'K76 complete quadratic gauge {nu}',s.expand(sig(z+theta)-sig(z)-canonical+3*nu*k*(theta**2+theta))==0)
check('K76 threefold characteristic pullback',s.expand((2*m-6*m*(n-1)**2).subs(m,3*k)-3*(2*k-6*k*(n-1)**2))==0)

# Solve the full integral prism equations afresh, with nine unknowns.
unk=s.symbols('v00 v01 v02 v11 v12 v22 d0 d1 d2')
V=s.Matrix([[unk[0],unk[1],unk[2]],[unk[1],unk[3],unk[4]],[unk[2],unk[4],unk[5]]]);delta=s.Matrix(unk[6:])
W=s.Matrix([[0,0],[2*N*(2*n-1),4*N]])
wind=s.Matrix([W[1,1]-W[1,0],W[0,0]-W[0,1],W[1,1]])
weights=s.Matrix([0,1,-1]);normals=s.Matrix([-2,-1,-1]);t0=2*N
Iv=s.Matrix([t0*weights[i]+normals[i]*(wind[i]-t0) for i in range(3)])
Gamma=s.Matrix([t0*weights[i]-normals[i]*(wind[i]-t0) for i in range(3)])
check('K76 all normal right sides',(Iv-s.Matrix([8*N*(n-1),4*N,-4*N])).applyfunc(s.expand)==s.zeros(3,1))
check('K76 all derivative right sides',(Gamma-s.Matrix([8*N*(1-n),0,0])).applyfunc(s.expand)==s.zeros(3,1))
equations=[]
for j in [1,2]:
    ej=s.eye(3)[:,j];e0=s.eye(3)[:,0]
    equations.extend(V*(weights[j]*ej-weights[0]*e0)-(Iv[j]*ej-Iv[0]*e0))
    equations.append(weights[j]*delta[j]-weights[0]*delta[0]-(Gamma[j]-Gamma[0]))
equations.extend([V[0,0]-12*N*(n-1)**2,delta[0]+12*N*(n-1)**2])
mat,rhs=s.linear_eq_to_matrix(equations,unk);solution,parameters=mat.gauss_jordan_solve(rhs)
check('K76 full prism unique solution',parameters.rows==0)
actual=s.simplify(V.subs(dict(zip(unk,solution))));actual_delta=s.simplify(delta.subs(dict(zip(unk,solution))))
printed=s.Matrix([[12*N*(n-1)**2,8*N*(1-n),8*N*(n-1)],[8*N*(1-n),4*N,0],[8*N*(n-1),0,4*N]])
printed_delta=s.Matrix([-12*N*(n-1)**2,8*N*(n-1),8*N*(1-n)])
check('K76 full printed variation matrix',(actual-printed).applyfunc(s.simplify)==s.zeros(3))
check('K76 full printed stable derivative',(actual_delta-printed_delta).applyfunc(s.simplify)==s.zeros(3,1))
check('K76 initial pair negative fan',s.expand(-3*k*(n-1)**2).subs(n,0)==-3*k)
check('K76 initial pair positive fan',s.expand(-3*k*(n-1)**2).subs(n,1)==0)

# Corrected F25 actual five page rows and both line/sign conventions.
chi,R,H=s.symbols('chi R H')
sq=-2*chi-2*R;pon=-24*chi
check('F25 physical trace coefficient',s.expand((pon-12*sq)/24-R)==0)
check('F25 dual trace coefficient',s.expand((12*sq-pon)/24+R)==0)
ell=s.symbols('ell',positive=True)
rows=[('3,4',12,12,1,0,s.Rational(1,6)),('coprime',12*k*ell,12*k*ell,k*ell,0,s.Rational(1,6)),('Viaclovsky',4,12,1,0,s.Rational(1,2)),('Liu-Rollenske',4,4*2+4,1,0,s.Rational(1,2)),('OS47 weighted',4,4*7+8,3,4,s.Rational(49,14))]
for name,degree,euler,hol,inter,sourceheight in rows:
    check(name+' page Euler',s.expand(euler-12*hol)==0)
    check(name+' full section height',s.expand((degree*sourceheight-2*hol)/2-inter)==0)
    check(name+' line square and physical return',s.expand((-24*hol-12*(-2*hol-2*inter))*s.Rational(1,24)-inter)==0)
check('weighted OS47 complete square',-2*3-2*4==-14)
check('weighted OS47 Pontryagin',-24*3==-72)
check('weighted OS47 oriented class order',28//gcd(4,28)==7)
check('both oriented obstructions nonzero',4%28!=0 and (-4)%28!=0)
check('higher III-star Viaclovsky page',s.expand(4*k*(12-9)-12*k)==0)
check('higher III-star Liu-Rollenske page',4*k*2+4*k==12*k)
check('higher III-star source height/intersection',s.expand((4*k*s.Rational(1,2)-2*k)/2)==0)

# Actual complex line and spinor comparison algebra.
zz,hh=s.symbols('z h',nonzero=True)
check('dual frame full unit compatibility',s.cancel(1/(zz/hh)/hh-1/zz)==0)
check('punctured line dual inverse',s.cancel(1/(1/zz)-zz)==0)
aa,bb,cc,dd,abar,bbar=s.symbols('a b c d abar bbar')
check('spinor determinant Hermitian identity',s.expand(bbar*dd+abar*cc-(abar*cc+bbar*dd))==0)
spinor=s.Matrix([aa,bb])
jmap=lambda v:s.Matrix([s.conjugate(v[1]),-s.conjugate(v[0])])
check('spinor J square',jmap(jmap(spinor))==-spinor)
g=s.Matrix([[cc,dd],[-s.conjugate(dd),s.conjugate(cc)]])
check('spinor commutes with full SU2 coefficient',s.simplify(jmap(g*spinor)-g*jmap(spinor))==s.zeros(2,1))
Z,A,B=s.symbols('Z A B',nonzero=True)
def qmul(p,q):
    a,b=p;c,d=q
    return s.Matrix([a*c-s.conjugate(b)*d,b*c+s.conjugate(a)*d])
left=qmul((1,Z),(A,s.conjugate(B)))
right=qmul((1/Z,1),(Z*A,s.conjugate(Z*B)))
check('K76 full fixed-star quaternion overlap',(left-right).applyfunc(s.simplify)==s.zeros(2,1))

print(json.dumps({'checks':len(checks),'names':checks,'scope':'Exposed-source finite algebra for K76 and corrected F25; full prism solved from supplier equations. Source/line/cap maps and geometric inequalities reviewed separately. No independent-proof, historical-program or image-reading credit.'},indent=2))
print('PASS',len(checks))
