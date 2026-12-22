"""Cap maps and the two physical word values.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
import sympy as s

checks = []
def check(name, lhs, rhs=0):
    z = lhs-rhs
    entries = list(z) if isinstance(z, s.MatrixBase) else [z]
    assert all(s.simplify(x) == 0 for x in entries), (name, z)
    checks.append(name)
    print(f"PASS {len(checks):02d} {name}")

v, c, z, x0, r = s.symbols('v c z x0 r', nonzero=True)
X, Y = z*z-1, z*(z*z-1-v)
check('source normalization on selected zero',
      Y**2-X**3-(1-2*v)*X**2-(v*v-2*v)*X-v*v)
check('marked point reciprocal', (-1-c)/(-1+c), -(1+c)**2/(c*c-1))
P = s.symbols('P', nonzero=True)
check('rigidified theta at minus one', (1+1/P)/2, (P+1)/(2*P))
check('marked Cartier coefficient before power', ((1+P)/2)/((P+1)/(2*P)), P)
check('blowup residue factor', ((x0-1)**2-1-x0*r)/x0, x0-2-r)
Zstar=(z-c)/(z+c)
Pstar=-(1+c)/(c-1)
ratio=(1-Zstar/Pstar)/(1-Zstar)
check('global theta ratio on the normalization',ratio,(z+1)/(1+c))
check('change to the vertex frame',(1-Pstar/Zstar)/(2*ratio),-Pstar*c/(z-c))
check('coefficient at the marked point',ratio.subs(z,0),1/(1+c))
h=s.symbols('h')
check('other blowup chart residue factor',((v*h-1)**2-1-v)/v,v*h*h-2*h-1)
check('other blowup chart Jacobian',s.Matrix([v*h-1,v]).jacobian([h,v]).det(),v)
check('first blowup chart Jacobian',s.Matrix([x0-1,x0*r]).jacobian([x0,r]).det(),x0)

x,y,xb,yb = s.symbols('x y xb yb')
R2=x*xb+y*yb
G=s.Matrix([[-yb,-x],[-xb,y]])
Gstar=s.Matrix([[-y,-x],[-xb,yb]])
gbar=s.Matrix([[yb,-x],[xb,y]])
S=s.diag(-1,1)
check('full spinor constant-sign adapter', G, gbar*S)
check('unitary normal matrix inverse', Gstar*G, R2*s.eye(2))
check('normal matrix determinant', G.det(), -R2)
l,lb=s.symbols('l lb',nonzero=True)
check('homogeneous point-frame columns', G.xreplace({x:l*x,y:l*y,xb:lb*xb,yb:lb*yb}),
      G*s.diag(lb,l))
cb, pa,pab, cabs=s.symbols('cb pa pab cabs',nonzero=True)
H0=s.Matrix([[1,1],[-1,1]])
D=s.diag(-pab*cb,c/pa)
G0=s.Matrix([[-cb,c],[cb,c]])
check('marked-point Hopf composite', H0*D,G0*s.diag(pab,1/pa))
for power in (1,2):
    dc=(1+c)**power
    dcb=(1+cb)**power
    check('disc-frame marked square',H0*s.diag(-dcb*cb,c/dc),G0*s.diag(dcb,1/dc))
    Hu=s.Matrix([[1,-x/y],[xb/yb,1]])
    check('unit Cox factors on the finite chart',Hu*s.diag(-yb*dcb,y/dc),G*s.diag(dcb,1/dc))
    check('normal product at the star',(x/y)*(-y*dc)*(y/dc),-x*y)
    check('other star chart coordinates',
          (x/y)*s.Matrix([-y*dc,y/dc]),s.Matrix([-x*dc,x/dc]))
Ac=s.Matrix([[1,-c],[1,c]])
Ai=s.Matrix([[c,c],[-1,1]])/(2*c)
check('sphere-ball coefficient inverse', Ac*Ai,s.eye(2))
check('sphere-ball coefficient determinant', Ac.det(),2*c)
hh,aa,bb=s.symbols('hh aa bb',nonzero=True)
check('Hermitian bundle map reciprocal', (hh*aa)/hh,aa)
check('nonzero-vector reciprocal roundtrip',1/(1/aa),aa)

a,wp,wm=s.symbols('a wp wm')
def pairing(u,w):
    return s.expand(u[0]*w[1]+u[1]*w[0]-u[2]*w[2])
lp=(1,wp,-a);lm=(-1,wm,1-a)
c1=tuple(lp[i]+lm[i] for i in range(3))
c1sq=pairing(c1,c1);c2=pairing(lp,lm)
check('capped determinant square',c1sq,-(1-2*a)**2)
check('capped second Chern pairing',c2,-a*(a-1)+wm-wp)
kB=s.expand(c2-c1sq);ellB=s.expand(3-c1sq+4*c2)
check('projective physical cube',kB,3*a*a-3*a+1+wm-wp)
check('projective physical Pontryagin pair',ellB,4+4*(wm-wp))
cap=s.symbols('cap')
gamma=wm-wp+cap
# The outer component of the orbit boundary is minus the forward family.
# Reflection of the parameter preserves the physical line on Jin's torus.
def charged(r):
    return s.Matrix([-r**3,-4*r])
upper_free=-charged(1)
point=charged(1)
cap4=s.Matrix([cap,4*cap])
forward = {1:-2*charged(1)-cap4,2:-charged(2)+upper_free+point-cap4}
for branch in (1,2):
    forward[branch] -= s.Matrix([kB,ellB]).subs(a,branch)
jin_pair = {}
for branch,(cube,pair) in forward.items():
    expected=1-gamma
    check(f'branch{branch} forward cube',cube,expected)
    check(f'branch{branch} forward Pontryagin',pair,4*expected)
    jin_pair[branch]=s.Matrix([-cube,-pair]).subs(cap,wp-wm)
    check(f'branch{branch} physical pair on the Jin torus',jin_pair[branch],
          s.Matrix([-1,-4]))

mu,nu,cc,ee,central=s.symbols('mu nu cc ee central')
cv=-2-2*mu-2*nu;dv=-2-2*mu+2*nu
check('single native right from doubled ordinary',(dv-cv)/4,nu)
check('single native left from doubled ordinary',-(cv+dv+4)/4,mu)
check('selected reset variation',cv.subs({mu:mu+2*nu,nu:-nu}, simultaneous=True),cv)
check('selected reset derivative',dv.subs({mu:mu+2*nu,nu:-nu}, simultaneous=True),2*cv-dv)
check('selected reset central inverse',central+(ee-cc)/4+((2*cc-ee)-cc)/4,central)

Q0=s.Matrix([[1,-1],[0,1]]);Q1=s.Matrix([[1,0],[-1,1]])
for i,Q in enumerate((Q0,Q1)):
    check(f'Q{i} integer inverse',Q*Q.inv(),s.eye(2))
    check(f'Q{i} positive determinant',Q.det(),1)
U11,U12,U21,U22=s.symbols('U11 U12 U21 U22',nonzero=True)
Us=s.Matrix([[U11,U12],[U21,U22]])
def transform(A,P):
    R=P.inv()
    return s.Matrix(2,2,lambda i,j:s.prod(A[h,k]**(R[i,h]*P[k,j]) for h in range(2) for k in range(2)))
for i,Q in enumerate((Q0,Q1)):
    check(f'Q{i} all four full-unit roundtrips',transform(transform(Us,Q),Q.inv()),Us)

z,n0,n1,A,D=s.symbols('z n0 n1 A D',nonzero=True)
zeta,u,w=n0/n1,z*n1,n1
check('other-ruling full source product',zeta*u*w,z*n0*n1)
check('other-ruling source inverse z',u/w,z)
check('other-ruling source inverse n0',zeta*w,n0)
check('four-weight Cox full height',A*(A*D)**-1*D,1)
E=s.symbols('E',nonzero=True)
St=s.Matrix([[1+E,1-E],[1-E,1+E]])/2
check('normal interchange exact reciprocal',St*St.xreplace({E:1/E}),s.eye(2))
check('normal interchange endpoint',St.subs(E,-1),s.Matrix([[0,1],[1,0]]))
theta=s.symbols('theta',real=True)
check('native left-degree volume integral t=-1',
      4*s.pi/(2*s.pi**2)*s.integrate(-s.sin(theta)**2,(theta,0,2*s.pi)),-2)

def traces(a,P):
    W=s.Matrix([[1,s.Rational(2,a)],[-a,-2]])
    B=2*P.inv()*W*P
    lam=[B[1,1]-B[1,0],B[0,0]-B[0,1],B[1,1]]
    xx,yy=P.inv()*s.Matrix([0,1])
    w=s.Matrix([xx,yy,-xx-yy]);d=s.Matrix([-xx-2*yy,-2*xx-yy,xx-yy])
    I=s.Matrix([-w[i]+d[i]*(lam[i]+1) for i in range(3)])
    J=s.Matrix([-w[i]-d[i]*(lam[i]+1) for i in range(3)])
    return B,w,d,I,J

def prism(V,delta,w,I,J):
    e=s.eye(3)
    vals=[]
    for j in [1,2]:
        vals.extend(V*(w[j]*e[:,j]-w[0]*e[:,0])-I[j]*e[:,j]+I[0]*e[:,0])
        vals.append(w[j]*delta[j]-w[0]*delta[0]-J[j]+J[0])
    return s.Matrix(vals)

for branch in [1,2]:
    V=s.Matrix([[-2-2*mu,4*branch-6,6-4*branch],
                [4*branch-6,2-2*branch,0],[6-4*branch,0,-4]])
    delta=s.Matrix([-2-2*mu,2-2*branch,4*branch-4])
    B,w,d,I,J=traces(branch,s.eye(2))
    check(f'branch{branch} complete initial prisms',prism(V,delta,w,I,J),s.zeros(8,1))
    B,w,d,I,J=traces(branch,Q0)
    xs=s.symbols('v00 v01 v02 v11 v12 v22 d0 d1 d2')
    v00,v01,v02,v11,v12,v22,d0,d1,d2=xs
    unknownV=s.Matrix([[v00,v01,v02],[v01,v11,v12],[v02,v12,v22]])
    unknownd=s.Matrix([d0,d1,d2])
    equations=list(prism(unknownV,unknownd,w,I,J))
    equations += [v22-V[0,0],d2-(2*V[0,0]-delta[0])]
    solution=s.linsolve(equations,xs)
    assert len(solution)==1
    sol=next(iter(solution));assert not set(xs)&set().union(*(x.free_symbols for x in sol))
    solvedV=unknownV.subs(dict(zip(xs,sol)));solvedd=unknownd.subs(dict(zip(xs,sol)))
    expected=s.Matrix([[-8*mu-(8 if branch==1 else 20),-8*mu-4,4*mu+2],
                       [-8*mu-4,-8*mu-(8 if branch==1 else 2),4*mu+2],
                       [4*mu+2,4*mu+2,-2*mu-2]])
    expectedd=s.Matrix([4*mu+(4 if branch==1 else 16),
                        4*mu+(4 if branch==1 else -2),-2*mu-2])
    check(f'branch{branch} full nine-unknown target solve',solvedV,expected)
    check(f'branch{branch} all target derivatives',solvedd,expectedd)
    increments=[s.simplify((solvedd[i]-solvedV[i,i])/4) for i in [0,1]]
    target=[3*mu+3,3*mu+3] if branch==1 else [3*mu+9,3*mu]
    check(f'branch{branch} both second-word increments',s.Matrix(increments),s.Matrix(target))
    seed=jin_pair[branch][0]
    check(f'branch{branch} two physical word values',s.Matrix(increments).subs(mu,seed),
          s.Matrix([0,0] if branch==1 else [6,-3]))

print(f'PASS TOTAL {len(checks)} named exact symbolic checks.')
