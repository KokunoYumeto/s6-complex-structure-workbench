"""Exact exposed checks for K89's full source/line/cap/phase comparison.

The printed theorem and all its proofs were read before this program.
This program supplies local algebra, orientation and composition checks only.
It creates no fresh or independent proof credit and mutates no paper or table.
"""
from itertools import permutations
from pathlib import Path
import json
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "agents/continuation12_IV_K89_text"
NAME = "S6_SERIES_PUBLISH_IV_K89_exposed_maps"
records = []

def equal(name, left, right):
    if isinstance(left, s.MatrixBase):
        residue = (left - right).applyfunc(s.simplify)
        assert residue == s.zeros(*left.shape), (name, residue)
    else:
        residue = s.simplify(s.expand(left - right))
        assert residue == 0, (name, residue)
    records.append(dict(name=name, left=str(left), right=str(right),
                        method="exact symbolic identity", residue=str(residue)))
    print("PASS", name)

def truth(name, value, detail):
    assert value, (name, detail)
    records.append(dict(name=name, detail=detail, method="exact discrete check"))
    print("PASS", name)

j, a, b, p, m, n, c, k = s.symbols(
    "j a b p m n c k", integer=True)
rho, theta = s.symbols("rho theta", real=True)
W = s.Matrix([[1, b], [-a, -2]])
P = s.Matrix([[1, 0], [j, 1]])
expected = s.Matrix([[1+b*j, b], [-a-3*j-b*j*j, -2-b*j]])
equal("full period winding conjugation", P.inv()*W*P, expected)
for aa, bb in [(1, 2), (2, 1)]:
    equal("rank-one winding factor branch "+str(aa),
          expected.subs({a:aa,b:bb}),
          s.Matrix([1,-aa-j])*s.Matrix([[1+bb*j,bb]]))

kap, ups, g, eta, q, Z, xi = s.symbols(
    "kap ups g eta q Z xi", nonzero=True)
equal("source-period line multiplier",
      s.expand_power_base(ups*(q*eta)**j/(kap*q*g**j)**j),
      ups*eta**j*kap**(-j)*g**(-j*j))
# Integer powers are verified in the free exponent lattice as well.
old_exp = s.Matrix([[1,0,1,0,0], [0,1,0,0,0],
                    [0,0,0,1,0], [0,0,1,0,1]])
new_exp = s.Matrix([[1,0,1,j,0],[-j,1,0,-j*j,j],
                    [0,0,0,1,0],[0,0,0,-j,1]])
equal("full height exponents", new_exp[0,:], old_exp[0,:]+j*old_exp[2,:])
equal("full line exponents",
      old_exp[1,:]+j*old_exp[3,:]-j*(old_exp[0,:]+j*old_exp[2,:]),
      new_exp[1,:])
equal("contracting line exponents", old_exp[3,:]-j*old_exp[2,:],
      new_exp[3,:]+s.Matrix([[0,0,1,0,0]]))

u, v, d, gam = s.symbols("u v d gam", real=True)
coef = s.Matrix([u,v,gam-j*v,d-j*u])
back = s.Matrix([coef[0],coef[1],coef[2]+j*coef[1],coef[3]+j*coef[0]])
equal("real period map and inverse", back, s.Matrix([u,v,gam,d]))
tau, G, varrho, zeta, logq = s.symbols("tau G varrho zeta logq")
logeta, logkap = s.symbols("logeta logkap")
varrho_j = varrho+j*logeta-j*logkap-j*j*G
zeta_j = logq+logeta-j*G
equal("complete source connection identity",
      varrho_j-varrho-j*zeta_j, -j*(logq+logkap))
equal("complete suspension connection identity",
      zeta_j-(logq+logeta), -j*G)
equal("q deck for sheared line",
      (d-gam)-j*(u-v), (d-j*u)-(gam-j*v))
equal("theta deck for sheared line",
      d+a*v+2*gam-j*(u-v-b*gam),
      (d-j*u)+(a+3*j+b*j*j)*v+(2+b*j)*(gam-j*v))

z, dz = s.symbols("z dz")
S = s.Matrix([[1,z,-j*z],[0,1,-j],[0,0,1]])
Sinv = s.Matrix([[1,-z,0],[0,1,j],[0,0,1]])
equal("six-frame source block inverse", S*Sinv, s.eye(3))
maurer = Sinv*S.diff(z)*dz
equal("full unipotent Maurer form", maurer,
      s.Matrix([[0,dz,-j*dz],[0,0,0],[0,0,0]]))
equal("source collar curvature trace", s.trace(maurer*maurer), 0)
N = s.symbols("N", real=True)
degree_matrix = s.Matrix([[0,0,2*s.pi*N],[0,1,0],[-1,0,0]])
equal("Hopf preimage orientation determinant", degree_matrix.det(), 2*s.pi*N)
equal("complex fixed curve to Hopf sphere determinant",
      s.Matrix([[0,-2],[-2,0]]).det(), -4)
for integer in [-7,-2,-1,0,1,2,7]:
    rs = range(integer) if integer>0 else range(integer,0)
    points = [s.Rational(2*r+1,2*integer) for r in rs] if integer else []
    truth("signed Hopf degree "+str(integer),
          all(0<t<1 for t in points) and
          len(points)*(1 if integer>0 else -1 if integer<0 else 0)==integer,
          dict(N=integer,preimages=[str(t) for t in points],
               local_sign=1 if integer>0 else -1 if integer<0 else 0))

X,Y,Xb,Yb = s.symbols("X Y Xb Yb")
R2 = X*Xb+Y*Yb
V = s.Matrix([X,-Y])
H = s.Matrix([Yb,Xb])/R2
equal("nodal horizontal dq", (s.Matrix([[Y,X]])*H)[0], 1)
equal("nodal symplectic determinant", s.det(s.Matrix.hstack(V,H)), 1)
equal("fixed-X horizontal", H-Yb/(X*R2)*V, s.Matrix([0,1/X]))
equal("fixed-Y horizontal", H+Xb/(Y*R2)*V, s.Matrix([1/Y,0]))
GN = s.Matrix([[X,Yb],[-Y,Xb]])
GNstar = s.Matrix([[Xb,-Yb],[Y,X]])
equal("normalized nodal frame is unitary", GNstar*GN, R2*s.eye(2))
equal("normalized nodal determinant", GN.det(), R2)
equal("complex first-column real determinant",
      s.diag(1,1,-1,-1).det(), 1)
equal("nodal frame to quaternion determinant",
      s.diag(1,1,-1,1).det(), -1)
equal("quaternion inversion determinant", s.diag(1,-1,-1,-1).det(), -1)
equal("nodal coefficient clutch quaternion degree",
      s.diag(1,1,-1,1).det()*s.diag(1,-1,-1,-1).det(), 1)
T = [s.Matrix([[s.I,0],[0,-s.I]]),
     s.Matrix([[0,1],[-1,0]]),
     s.Matrix([[0,-s.I],[-s.I,0]])]
def permutation_sign(xs):
    return (-1)**sum(xs[i]>xs[j] for i in range(len(xs)) for j in range(i+1,len(xs)))
trace3 = sum(permutation_sign(perm)*s.trace(T[perm[0]]*T[perm[1]]*T[perm[2]])
             for perm in permutations(range(3)))
equal("nodal Maurer orientation", trace3, 12)
equal("inverse coefficient Maurer orientation", -trace3, -12)
f = s.symbols("f")
equal("nodal right-Maurer radial integral",
      s.integrate(-2*(f*f-f),(f,0,1)), s.Rational(1,3))
equal("nodal relative c2", s.Rational(1,3)*24*s.pi**2/(8*s.pi**2), 1)
equal("cap left-Maurer radial integral",
      s.integrate(2*(f*f-f),(f,0,1)), -s.Rational(1,3))
equal("cap oriented c2", -(-s.Rational(1,3))*(-24*s.pi**2*N)/(8*s.pi**2), -N)
equal("two-frame connection gauge and complementary cutoff",
      f-1, -(1-f))
equal("source relative p1", 0-2*1, -2)
equal("ordered Psi p1 pairing", (-1)*(-2), 2)
equal("ordered Wang swap determinant", s.Matrix([[0,1],[1,0]]).det(), -1)

# Exterior algebra on (alpha,u,v,gamma,theta); coefficients are arbitrary symbols.
def add(*forms):
    out={}
    for form in forms:
        for key,value in form.items():out[key]=s.expand(out.get(key,0)+value)
    return {key:s.simplify(value) for key,value in out.items() if value!=0}
def scale(form,value):return {key:s.expand(value*coef) for key,coef in form.items()}
def wedge(left,right):
    out={}
    for x,vx in left.items():
        for y,vy in right.items():
            if set(x)&set(y):continue
            z=x+y; key=tuple(sorted(z))
            sign=permutation_sign(z)
            out[key]=out.get(key,0)+sign*vx*vy
    return {key:s.expand(value) for key,value in out.items() if value!=0}
alpha = s.symbols("alpha")
forms=[{(i,):1} for i in range(5)]
da,du,dv,dg,dt = forms
Rext = add(scale(du,j),scale(dg,alpha-2*theta),
           scale(dv,j*alpha-(2*j+a)*theta))
beta = add(scale(du,-j),scale(dv,-j*(alpha+(1+b*j)*theta)),
           scale(dg,-j*b*theta))
def derivative(form):
    result={}
    for key,coefficient in form.items():
        for coordinate,oneform in [(alpha,da),(theta,dt)]:
            result=add(result,wedge(scale(oneform,s.diff(coefficient,coordinate)),{key:1}))
    return result
Fext=derivative(Rext); dbeta=derivative(beta)
affine=add(Fext,scale(dbeta,rho))
density=wedge(beta,wedge(affine,affine)).get((0,1,2,3,4),0)*3
collar=s.integrate(density,(rho,0,1))
equal("complete Euler collar polynomial", collar, -6*a*j-9*j*j-2*b*j**3)
equal("piece-to-exterior collar orientation", -collar, 6*a*j+9*j*j+2*b*j**3)
interior_k=-9*j-3*b*j*j; interior_l=-4*b*j
cap_k=b*j;cap_l=4*b*j
total=s.expand(interior_k+cap_k-collar)
Pb=2*b*(j+1)*j*(j-1)/6+(3-b)*(j+1)*j/2
equal("fixed-source integer assembly", total.subs(a,3-b), 6*Pb)
equal("Pontryagin cancellation", interior_l+cap_l, 0)
equal("good vertical polynomial", Pb.subs(b,2), j*(j+1)*(4*j-1)/6)
equal("reduced vertical polynomial", Pb.subs(b,1), j*(j+1)*(j+2)/3)
for bb in (1,2):
    vals=[s.simplify(Pb.subs({b:bb,j:jj})) for jj in range(-8,9)]
    truth("negative and zero index integrality branch "+str(bb),
          all(value.is_Integer for value in vals), [str(value) for value in vals])

A,D,zz,n0,n1 = s.symbols("A D zz n0 n1",nonzero=True)
Dj=D*A**(-j)
native=s.Matrix([A*zz,n0/(A*Dj),Dj*n1])
equal("native source height", s.prod(native), zz*n0*n1)
equal("native reciprocal inverse",
      s.Matrix([native[0]/A,native[1]*A*Dj,native[2]/Dj]),
      s.Matrix([zz,n0,n1]))
second=s.Matrix([1/native[0],native[0]*native[1],native[0]*native[2]])
equal("second-chart full coefficient square", second,
      s.Matrix([1/(A*zz),zz*n0/Dj,A*Dj*zz*n1]))
L,R,zbar = s.symbols("L R zbar",nonzero=True)
LR=s.diag(L,1/L);RR=s.diag(R,1/R)
WN=s.Matrix([[n0,-n1],[s.Symbol("n1bar"),s.Symbol("n0bar")]])
newWN=LR*WN*RR
equal("unitary native normal coefficients", newWN[0,:],
      s.Matrix([[L*R*n0,-L/R*n1]]))
EZ=s.Matrix([[1,-zbar],[zz,1]])
equal("Hopf representative phase conjugation", LR*EZ*LR.inv(),
      s.Matrix([[1,-L**2*zbar],[zz/L**2,1]]))
equal("unitary native height character", L**(-2)*(L*R)*(L/R), 1)
equal("phase left-square exponent", -b, (2+b*j-b)-(2+b*j))
equal("phase right-square exponent", 4+2*b*j-b, (2+b*j-b)+(2+b*j))
equal("half-phase endpoint parity difference", (4+2*b*j-b)-(-b), 2*(2+b*j))
truth("integer quadratic seam parity",
      all((cc*(cc-1))%2==0 and (cc*(cc+1))%2==0 for cc in range(-20,21)),
      "Products of consecutive integers; reverse and zero winding included.")
Glog,Hlog = s.symbols("Glog Hlog")
cut_log=lambda rr:s.Matrix([n*rr*Glog,n*rr*Hlog+s.pi*s.I*n*m*rr*(rr-1)])
lap_difference=cut_log(k+rho)-cut_log(rho)-s.Matrix([n*k*Glog,n*k*Hlog])
equal("full lap delta gauge", lap_difference,
      s.Matrix([0,s.pi*s.I*n*m*k*(k-1)+2*s.pi*s.I*n*m*k*rho]))
ordinary=s.Matrix([n*c*theta*Glog,n*c*theta*Hlog+2*s.pi*s.I*n*m*c*c*theta*theta])
equal("diagonal physical delta gauge", ordinary-cut_log(c*theta),
      s.Matrix([0,s.pi*s.I*n*m*(c*c*theta*theta+c*theta)]))
sinfty,logh = s.symbols("sinfty logh")
equal("ordinary-to-cap logarithmic deck square",
      n*sinfty+n*(-sinfty+logh), n*logh)
for aa,bb,mm,mu0,ep in [(1,2,4*p,1,0),(2,1,4*p-1,0,3)]:
    HH=mm*aa*aa/2
    equal("page Euler characteristic branch "+str(aa), (3*mm+ep)/12,p)
    scalar_right=3*HH-6*p-3*mm*j*(j-1)
    scalar_index=(aa-1)*(3*p-1)-mm*j*(j-1)/2
    equal("scalar free-pair branch "+str(aa), scalar_right,6*scalar_index)
    Pbranch=Pb.subs(b,bb);mu=mu0+6*c*p;Index=Pbranch+c*scalar_index
    equal("coupled Euler characteristic branch "+str(aa),
          mu+6*Index,mu0+6*Pbranch+c*(3*HH-3*mm*j*(j-1)))
    equal("coupled Pontryagin branch "+str(aa),4*mu,4*mu0+24*c*p)
t,mu,Index=s.symbols("t mu Index")
native_double=s.Matrix([2*mu,12*Index])
ordinary_pair=native_double-s.Matrix([2*t,0])
V00=-sum(ordinary_pair);Delta=2*ordinary_pair[1]+V00
equal("ordinary fixed variation",V00,2*t-2*mu-12*Index)
equal("ordinary fixed derivative",Delta,2*t-2*mu+12*Index)
equal("ordinary-to-native inverse mu",t-(V00+Delta)/4,mu)
equal("ordinary-to-native inverse index",(Delta-V00)/24,Index)

result=dict(scope="Exposed local source/line/cap/phase algebra only",
            evidence_group="C12-IV-K89-exposed-source",independent_credit=0,
            check_count=len(records),checks=records,
            euler_collar_density=str(s.factor(density)),
            euler_collar_integral=str(s.factor(collar)))
(OUT/(NAME+".json")).write_text(json.dumps(result,indent=2)+"\n")
print("CHECKS",len(records))
print("EULER_COLLAR_DENSITY",s.factor(density))
print("EULER_COLLAR_INTEGRAL",s.factor(collar))
print("SCOPE exposed local algebra; zero independent credit")
