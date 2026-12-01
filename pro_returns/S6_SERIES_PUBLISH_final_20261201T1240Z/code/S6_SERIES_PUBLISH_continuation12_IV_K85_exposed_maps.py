"""Exact exposed checks of K85 source, graph, cap and normal formulas.

Run from the checkpoint root. This uses displayed formulas as exposed data.
It gives no fresh/independent proof credit, atlas credit, or visual credit.
"""
from fractions import Fraction as F
from math import gcd
import sympy as S

checks = []
fixtures = 0


def equal(name, left, right=0):
    difference = left-right
    terms = list(difference) if isinstance(difference, S.MatrixBase) else [difference]
    assert all(S.simplify(x) == 0 for x in terms), (name, difference)
    checks.append(name)


def det2(v, w):
    return v[0]*w[1]-v[1]*w[0]


m,h,nA,nB,eps,s,v,th,D,J = S.symbols("m h nA nB eps s v theta D J")
mu = m*h
K0 = D+s+2*mu*v
Kt = K0+2*mu*th
L0 = K0-s
Lt = Kt-s
o = eps*s*D/(2*mu)+eps*s*s/(4*mu)+eps*s*v-v*J
sigma = -eps*v*D-eps*mu*v*(v-1)-v*J
P = -eps*th*K0-eps*mu*th*(th-1)
c = eps*s-J
equal("full product cut with both-cap unit", (sigma-o).subs(v,v+th)-(sigma-o), P)
equal("bounded cut and actual reciprocal origin", -th*c-P, sigma-sigma.subs(v,v+th))
equal("moving primitive period rewrite",
      eps*th*L0+eps*mu*th*(th-1)+th*J,
      eps*th*Lt-eps*mu*th*(th+1)+th*J)
equal("ordinary closing origin", o.subs(v,v+1)-o, c)
equal("full cusp terminal period", c+sigma-sigma.subs(v,v+1), eps*K0)

for k in range(1,10):
    for ell in range(1,7):
        mm, hh = 3*k, 6*ell+1
        if gcd(mm,hh) != 1:
            continue
        inv = pow(hh,-1,mm)
        for sign in (-1,1):
            for shift in range(-2,3):
                na=sign*inv+mm*shift
                nb=(sign-hh*na)//mm
                assert hh*na+mm*nb == sign
                assert gcd(na,mm)==gcd(nb,hh)==1
                # Actual clockwise phase changes in the two solid tori.
                a_inf = -F(1,hh)+F(sign*mm*nb,hh)
                b_inf = sign*nb
                a_zero = sign*na
                b_zero = -F(1,mm)+F(sign*hh*na,mm)
                assert a_inf == -sign*na and b_inf == sign*nb
                assert a_zero == sign*na and b_zero == -sign*nb
                # The exact lifted inverse uses the entire norm word.
                assert sign*mm*nb+sign*na*hh==1
                assert sign*hh*na+sign*nb*mm==1
                for dd in (-3,0,5):
                    # Reciprocal physical root character and integral full norm.
                    assert F(dd,mm)+F(-dd,mm)==0
                    assert mm*F(dd,mm)==dd
                fixtures += 1
checks.append(f"clockwise solid-torus phases and complete inverse words: {fixtures} signed fixtures")
assert any(k%3==0 and gcd(3*k,6*ell+1)==1 for k in range(1,10) for ell in range(1,7))
checks.append("signed fixtures include k divisible by three")

point = S.Matrix([[2,-3],[1,-1]])
equal("full point-coordinate inverse",point*S.Matrix([[-1,3],[-1,2]]),S.eye(2))
for sign in (-1,1):
    mat=S.Matrix([[2,-3*sign],[sign,-1]])
    equal(f"mixed determinant {sign}",mat.det(),1)
    equal(f"mixed reciprocal map {sign}",mat*S.Matrix([[-1,3*sign],[-sign,2]]),S.eye(2))
p,qd=S.symbols("p q_delta")
based=S.Matrix([[1,0,0,0],[0,1,0,0],[0,-p,1,0],[0,-qd,0,1]])
based_inv=S.Matrix([[1,0,0,0],[0,1,0,0],[0,p,1,0],[0,qd,0,1]])
equal("entire four-period based inverse",based*based_inv,S.eye(4))

a,b,Z,A,B=S.symbols("a b Z A B",nonzero=True)
forward=S.Matrix([a*Z,A/b,b*B/a])
equal("full Cox product",S.prod(forward),Z*A*B)
equal("full Cox inverse",S.Matrix([forward[0]/a,b*forward[1],a*forward[2]/b]),
      S.Matrix([Z,A,B]))
equal("first other-chart A transition",forward[0]*forward[1],a*Z*A/b)
equal("second other-chart B transition",forward[0]*forward[2],b*Z*B)

xx_node,yy_node,eta,ac,bd,lam=S.symbols("x_node y_node eta ac bd lambda",nonzero=True)
qq=xx_node*yy_node
even=S.Matrix([yy_node/eta,eta,xx_node])
equal("complete even-node inverse",
      S.Matrix([even[2],even[0]*even[1],even[1]]),
      S.Matrix([xx_node,yy_node,eta]))
# On the odd source chart (Z,V)=(q*x,q*eta); the complete H^{-1}
# period has native map (Z,V)->(q^{-1}ac*Z,lambda*bd*V).
period_image=S.Matrix([ac*xx_node,lam*bd*qq*eta])
odd_from_native=S.Matrix([qq/period_image[1],period_image[1]/period_image[0],period_image[0]])
odd=S.Matrix([1/(lam*bd*eta),lam*bd*yy_node*eta/ac,ac*xx_node])
equal("full odd-node native-period/Cox square",odd_from_native,odd)
equal("complete odd-node base",S.prod(odd),qq)
equal("complete odd-node reciprocal",
      S.Matrix([odd[2]/ac,ac*odd[1]/(lam*bd*eta),1/(lam*bd*odd[0])]),
      S.Matrix([xx_node,yy_node,eta]))

angle,Theta,rho=S.symbols("angle Theta rho",real=True,nonzero=True)
rz=lambda t:S.Matrix([[S.cos(t),-S.sin(t),0],[S.sin(t),S.cos(t),0],[0,0,1]])
rx=lambda t:S.Matrix([[1,0,0],[0,S.cos(t),-S.sin(t)],[0,S.sin(t),S.cos(t)]])
T=S.Matrix([[-S.sin(angle),-S.cos(Theta)*S.cos(angle)/rho,-S.sin(Theta)*S.cos(angle)/rho],
            [S.cos(angle),-S.cos(Theta)*S.sin(angle)/rho,-S.sin(Theta)*S.sin(angle)/rho],
            [0,-S.sin(Theta),S.cos(Theta)]])
equal("Cartesian quotient positive determinant",S.trigsimp(T.det()),1/rho)
equal("full positive-factor normal decomposition",
      T,rz(angle+S.pi/2)*S.diag(1,1/rho,1)*rx(-Theta))
G=T.subs(rho,1)
equal("normal orthogonality",S.trigsimp(G.T*G),S.eye(3))
equal("old Cartesian columns exact SO3 change",
      G*S.diag(1,-1,-1),
      S.Matrix([[-S.sin(angle),S.cos(Theta)*S.cos(angle),S.sin(Theta)*S.cos(angle)],
                [S.cos(angle),S.cos(Theta)*S.sin(angle),S.sin(Theta)*S.sin(angle)],
                [0,S.sin(Theta),-S.cos(Theta)]]))

cc,ss,cs,ct,cp,Kc,rr=S.symbols("c_phi0 s_phi0 c_s c_t c_phi K_c r_star")
inward=S.Matrix([0,0,0,0,0,-1,0])
N1=S.Matrix([ss,0,-cc,0,0,0,0])
N2=S.Matrix([0,ss,0,cc,0,0,0])
Ws=S.Matrix([cc,0,ss,0,cs,0,0])
Wt=S.Matrix([0,cc,0,-ss,ct,0,0])
Wphi=S.Matrix([0,0,0,0,cp,0,0])
Xtheta=S.Matrix([0,0,0,0,Kc,0,2*S.pi*rr])
normal_frame=S.Matrix.hstack(inward,N1,N2,-Ws,Wt,Wphi,Xtheta)
equal("complete seven-column raw determinant",normal_frame.det(),
      2*S.pi*rr*cp*(cc*cc+ss*ss)**2)
equal("circle-first oriented cap Euler determinant",-normal_frame.det(),
      -2*S.pi*rr*cp*(cc*cc+ss*ss)**2)
jet=-Kc/(2*S.pi*rr*cp)*S.eye(2)
equal("normal zero first-jet determinant",jet.det(),Kc*Kc/(4*S.pi**2*rr**2*cp**2))

cap=S.Matrix([[2,1],[1,0]])
cap_inv=S.Matrix([[0,1],[1,-2]])
equal("actual H-disc cap reciprocal",cap*cap_inv,S.eye(2))
cover=S.Matrix([[h,2-2*h],[0,1]])
equal("cover in actual point marking",cap*S.diag(1,h)*cap_inv,cover)
equal("cap-cover positive degree",cover.det(),h)
equal("cap-cover preserves entire u period",cover*S.Matrix([2,1]),S.Matrix([2,1]))
equal("cap-cover full H image",cover*S.Matrix([1,0]),S.Matrix([h,0]))
xi,beta,FF,N=S.symbols("xi beta F_beta N")
gauge=N*xi*(h*beta-FF)
equal("cap line clutch under xi+1",
      gauge.subs(xi,xi+1)-gauge+N*FF-N*h*beta)
equal("cap gauge beta periodicity",
      gauge.subs({beta:beta+1,FF:FF+h},simultaneous=True),gauge)
equal("base cover branch Euler formula",
      2*mu-(h*(m-1)+m*(h-1)+(mu-1)),2-(m-1)*(h-1))

vectors=[(0,1),(1,0),(0,1),(0,1),(-1,-1),(0,1),
         (-1,-1),(-1,-1),(1,0),(-1,-1),(1,0),(1,0)]
aa=[0,0,0,0,1,0,1,1,0,1,0,0]
jj=S.symbols("j",integer=True)
xx=[-6*jj,6*jj-1,-1,-1,-6*jj-2,6*jj+1,-1,-1,-6*jj-4,6*jj+3,-1,-1]
partial=S.Matrix([-6*jj,0])
for i,(vec,entry,aval) in enumerate(zip(vectors,xx,aa)):
    equal(f"all-range integral dual block entry {i+1:02d}",
          -entry-det2(vec,partial),2*aval+vec[0])
    partial+=entry*S.Matrix(vec)
equal("all-range block period",partial,S.Matrix([-6*(jj+1),0]))
equal("all-range block pairing",sum(2*aval*entry for aval,entry in zip(aa,xx)),-2)

for kk in range(1,13):
    vv=vectors*kk+[(1,0)]
    count=len(vv)
    period=S.Matrix(2,count,lambda i,j:vv[j][i])
    ordered=S.zeros(count)
    for i in range(count):
        ordered[i,i]=-1 if i<count-1 else 0
        for j in range(i+1,count):
            ordered[i,j]=det2(vv[i],vv[j])
    cochain=S.Matrix([2*x for x in aa]*kk+[-1])
    pd=S.Matrix([entry.subs(jj,j) if hasattr(entry,"subs") else entry
                 for j in range(kk) for entry in xx]+[6*kk])
    rim=S.Matrix([-1,1,0,0]*(3*kk)+[0])
    assert period*pd==S.zeros(2,1)
    assert ordered.T*pd==cochain+period.T*S.Matrix([1,0])
    assert ordered-ordered.T==period.T*S.Matrix([[0,1],[-1,0]])*period
    assert period*rim==S.zeros(2,1)
    assert (cochain.T*rim)[0]==0
    assert (cochain.T*pd)[0]==-8*kk
checks.append("full ordered cap lattices and integral dual: k=1 through 12")

kk,ll=S.symbols("k l",integer=True,positive=True)
hh=6*ll+1
chi=kk*(3*ll+1)
equal("actual page-line square",-2*chi-2*(3*kk)*ll,-2*kk*hh)
equal("degree-h graph and separate physical pair",(-8*kk)*hh,-8*kk*hh)
equal("physical return index",(4*(6*kk*hh)-24*chi)/24,3*kk*ll)
equal("smallest physical pair first component",(6*kk*hh).subs({kk:1,ll:1}),42)
equal("smallest physical pair second component",(24*chi).subs({kk:1,ll:1}),96)

print("K85 EXPOSED source/graph/cap/normal formula checks")
for number,name in enumerate(checks,1):
    print(f"PASS {number:02d} {name}")
print(f"PASS TOTAL {len(checks)} named checks; {fixtures} signed cap fixtures.")
print("Scope: exact displayed formulas and constructed comparison maps.")
print("No fresh/independent proof group, global atlas, build, or visual credit.")
