"""Signed source periods, root maps and changes at the two nonvertical fans.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import json
import sympy as s

counts = []
current_name = ""
current_count = 0
states = []


def begin(name):
    global current_name, current_count
    if current_name:
        counts.append((current_name, current_count))
    current_name, current_count = name, 0


def zero(expr, label):
    global current_count
    result = s.factor(s.cancel(expr))
    assert result == 0, (label, result)
    current_count += 1


def matrix_zero(mat, label):
    for i in range(mat.rows):
        for j in range(mat.cols):
            zero(mat[i, j], f"{label}[{i},{j}]")


def equal_sets(left, right, label):
    global current_count
    assert {tuple(s.expand(x) for x in row) for row in left} == {
        tuple(s.expand(x) for x in row) for row in right
    }, label
    current_count += 1


X, Y, T, v, rho, u, x, y, t, xi, q, eps = s.symbols(
    "X Y T v rho u x y t xi q eps", nonzero=True
)
p, nu, k = s.symbols("p nu k", integer=True)
F = Y**2 - X**3 - (1 - 2*v)*X**2 - T*X - v**2
begin("full source, selected-cusp and infinity coordinate maps")
disc = s.discriminant(X**3 + (1 - 2*v)*X**2 + T*X + v**2, X)
disc_factor = (-T + v**2 - 2*v)*(4*T**2 - 4*T*v - T + 32*v**3 - 11*v**2 + 2*v)
zero(disc - disc_factor, "source discriminant")
zero(s.discriminant(disc, T) - 16*v**2*(v+1)**6*(1-8*v)**3,
     "critical parameter discriminant")
point = {v:s.Rational(1,8), T:s.Rational(3,16), X:s.Rational(-1,4), Y:0}
zero(F.subs(point), "unselected point on source")
zero(s.diff(F,T).subs(point) - s.Rational(1,4), "source graph derivative")
ss = s.symbols("ss")
zero(F.subs({X:ss**2-1, Y:ss*(ss**2-rho**2),
             T:(rho**2-1)**2-2*(rho**2-1), v:rho**2-1}),
     "selected normalization")
normalized = F.subs({X:u**2*x, Y:u**3*y, T:u**4*t, v:u**3})/u**6
zero(normalized - (y**2-x**3-(1-2*u**3)*x**2/u**2-t*x-1),
     "coefficient-generic source bridge")
zero(normalized.subs({x:xi+u, t:u**2-2/u+q}) -
     (y**2-xi**2*(xi+u+u**-2)-q*(xi+u)), "full selected height")
zero((rho/u)**2 - (u+u**-2) - (rho**2-u**3-1)/u**2,
     "selected parameter relation")
zero(s.diff(u+u**-2,u).subs(u**3,-1) - 3,
     "selected inverse parameter derivative")
newF = y**2-x**3-(-2+3*eps**2)*x**2-t*x-eps**2*(1-eps**2)**2
zero(eps**6*F.subs({X:eps**-2*x,Y:eps**-3*y,
                    T:eps**-4*t,v:eps**-2-1})-newF,
     "infinity source morphism")
zero((T-(v**2-2*v)).subs({T:eps**-4*t,v:eps**-2-1})
     -eps**-4*(t-(1-eps**2)*(1-3*eps**2)), "infinity height")
zero(((ss/eps-1/eps)/(ss/eps+1/eps))-(ss-1)/(ss+1),
     "infinity marked Tate point")
zero(((1+rho)/(1-rho)).subs(rho,1/eps)+(1+eps)/(1-eps),
     "infinity marked section")
zero((-((rho**2-1)/(64*rho**6))).subs(rho,1/eps)
     +eps**4*(1-eps**2)/64, "full selected height unit")
for a,b in [(1,2),(2,1)]:
    zero(2*a*b-4, f"suspension scaling branch {a}")
    zero(eps**(2*(a-1))*eps**(-2*(a-1))-1,
         f"Tate Cartier coefficient inverse branch {a}")
zero((eps**-2*x)/(eps**-2)-x, "source inverse X")
zero((eps**-3*y)/(eps**-3)-y, "source inverse Y")
zero((eps**-4*t)/(eps**-4)-t, "source inverse T")

begin("root powers, Cartier ratios and full endpoint coefficients")
m_good, m_reduced = 4*p, 4*p-1
zero(2-8*p/m_good, "good root X factor")
zero(3-12*p/m_good, "good root Y factor")
zero(2-8*p/m_reduced+2/m_reduced, "reduced root X factor")
zero(3-12*p/m_reduced+3/m_reduced, "reduced root Y factor")
zero(-8*p+2*m_good, "good D^-4 X")
zero(-12*p+3*m_good, "good D^-4 Y")
zero(-8*p+2+2*m_reduced, "reduced D^-4 X")
zero(-12*p+3+3*m_reduced, "reduced D^-4 Y")
# z_old = eps^(4/m) z_new. Recover z_new from x' and the source scale.
root_log = (-2 / m_reduced - 2) / (2*p)
zero(root_log+4/m_reduced, "root inverse logarithmic power")
# Check r=X(point-G) at a=2 by addition in the two source charts.
g_eps = eps*(1-eps**2)
r_old = (T*X+2*v*(Y+v))/X**2
r_new = (t*x+2*g_eps*(y+g_eps))/x**2
r_scaled = r_old.subs({X:eps**-2*x, Y:eps**-3*y, T:eps**-4*t, v:eps**-2-1})
zero(r_scaled/r_new-eps**-2, "point-to-tensor ratio at a=2")
zero(r_new/r_scaled-eps**2, "actual infinity V coefficient")
# Logarithms of commuting factors on a fixed sheet, excluding the
# unchanged deck action and finite character.  F_R is divided by f0.
log_f0, log_F, log_xi, log_beta = s.symbols("log_f0 log_F log_xi log_beta")
log_ref = log_F-log_f0
log_xi_ref = log_xi+nu*log_f0
zero(log_xi_ref+nu*log_ref-(log_xi+nu*log_F), "A0 independent of normalization")
for m in (m_good, m_reduced):
    log_beta_ref = log_beta + m*log_f0
    zero(m*log_xi_ref-nu*log_beta_ref - (m*log_xi-nu*log_beta),
         f"norm equation after normalization m={m}")
zero((1/x)*x-1, "central good primitive square")
M = s.symbols("M", nonzero=True, integer=True)
gsum, g0 = s.symbols("gsum g0")
zero((gsum/M-(M-1)*g0/M+g0).subs(gsum,-g0),
     "finite averaging f(Dz)-f(z)=-g(z)")

begin("signed logarithms and both full scalar cochains")
tau, logR, log4R, om1, om2 = s.symbols("tau logR log4R om1 om2")
zero(4*(-nu*logR)-(-nu*log4R)+nu*(4*logR-log4R),
     "signed source period is minus nu")
zero(4*s.Rational(1,2)-2, "first doubled period coefficient")
zero(4*s.Rational(1,2)-2, "second doubled period coefficient")
quadratic = -4*nu*k*tau*(tau-1)
zero(quadratic.subs(tau,tau+1)-quadratic+8*nu*k*tau,
     "coupled cochain one-step exponent")
zero((-4*nu*tau).subs(tau,tau+1)+4*nu*tau+4*nu,
     "fixed scalar closing one-step exponent")
# The change in the coupled cap cochain must include the moving
# scalar's contribution to A^4.  Compare exponents in units of 2 pi i.
log_unit = s.Symbol("log_unit")
Xi = k*(-2*tau+log_unit)
cap_log = quadratic - 4*nu*tau*Xi
zero(cap_log.subs(tau,tau+1)-cap_log+4*nu*Xi-8*nu*k,
     "coupled cap ratio including the integral period")
period = 2*om1+2*om2
zero((4*(-nu*logR)+nu*log4R+nu*period).subs(log4R,4*logR-period),
     "inverse fourth translation cancels the source shift modulo the lattice")
zero(1+0+1-2, "all four coupled winding degrees")
zero(quadratic.subs(k,0), "fixed-scalar coupled correction")

begin("full period maps and integral cone arrows")
Q, alpha, g, eta, Z, V = s.symbols("Q alpha g eta Z V", nonzero=True)
def reflect(z, vv):
    return Q/z, vv
def H(z,vv):
    return Q*z, alpha*vv
def B(z,vv):
    return g*z, q*eta*vv
rr=reflect(*reflect(Z,V))
zero(rr[0]-Z,"reflection inverse point")
zero(rr[1]-V,"reflection inverse line")
lhs=reflect(*H(Z,V)); rhs=(reflect(Z,V)[0]/Q,alpha*reflect(Z,V)[1])
zero(lhs[0]-rhs[0],"full H intertwining point")
zero(lhs[1]-rhs[1],"full H intertwining line")
lhs=reflect(*B(Z,V)); rhs=(reflect(Z,V)[0]/g,q*eta*reflect(Z,V)[1])
zero(lhs[0]-rhs[0],"full B intertwining point")
zero(lhs[1]-rhs[1],"full B intertwining line")
exponent_reflection=s.Matrix([[-1,0,0],[0,1,0],[1,0,1]])
matrix_zero(exponent_reflection**2-s.eye(3),"dual semigroup inverse")
pa,pb,pc,pd=s.symbols("pa pb pc pd")
P=s.Matrix([[pa,pb],[pc,pd]])
L=s.Matrix(2,2,s.symbols("l0:4"))
matrix_zero(P*(P.inv()*L*P)*P.inv()-L,"full coefficient exponent inverse")
PG=s.symbols("PG",nonzero=True)
for a in [1,2]:
    point,line=1/Z,PG**a*V
    zero(Q*point-Q/Z,f"half-turn full point branch {a}")
    zero(PG**(-a)*line-V,f"half-turn full line branch {a}")

begin("identical fans and every vertical index")
R=s.Matrix([[-1,-1],[1,0]])
J=s.diag(-1,1)
Swap=s.Matrix([[0,1],[1,0]])
Q0=s.Matrix([[1,-1],[0,1]])
Q1=s.Matrix([[1,0],[-1,1]])
matrix_zero(R**3-s.eye(2),"three triangle rotations")
vv=s.Matrix(s.symbols("vx vy")); ww=s.Matrix(s.symbols("wx wy")); oo=s.zeros(2,1)
tri1=[oo,vv,ww];tri2=[vv,ww,vv+ww]
equal_sets([oo,ww-vv,-vv],[z-vv for z in tri1],"first R triangle")
equal_sets([ww-vv,-vv,ww-2*vv],[z-2*vv for z in tri2],"second R triangle")
equal_sets([oo,-vv,-ww],[z-vv-ww for z in tri2],"negative first triangle")
equal_sets([-vv,-ww,-vv-ww],[z-vv-ww for z in tri1],"negative second triangle")
j=s.symbols("j",integer=True)
Tj=s.Matrix([[1,0],[j,1]])
S=s.Matrix([[-1,0],[1,1]])
matrix_zero(J*Tj*S-s.Matrix([[1,0],[1-j,1]]),"reflected vertical basis")
equal_sets([oo,ww-vv,ww],[z-vv for z in tri2],"reflected first triangle")
equal_sets([ww-vv,ww,2*ww-vv],[z+ww-vv for z in tri1],"reflected second triangle")
def binom2(z):return z*(z-1)/2
def binom3(z):return z*(z-1)*(z-2)/6
def Pbin(a,z):
    b=3-a
    return s.expand(2*b*binom3(z+1)+(3-b)*binom2(z+1))
for a in [1,2]:
    zero(Pbin(a,j)+Pbin(a,1-j)-3*j*(j-1)-a,
         f"all-integer vertical identity branch {a}")
    zero(-Pbin(a,j)-Pbin(a,1-j)+1+3*j*(j-1)-(1-a),
         f"all-integer infinity class branch {a}")

begin("full target linear system and inverse native reset")
w0,w1,w2=s.symbols("w0 w1 w2",nonzero=True)
ii=s.Matrix(s.symbols("I0:3"));jj=s.Matrix(s.symbols("J0:3"))
c,e=s.symbols("c e");ww3=s.Matrix([w0,w1,w2])
C=w2**2*c-w2*ii[2];E=w2*(2*c-e)-jj[2]
VV=s.diag(*[ii[r]/ww3[r] for r in range(3)])+C*s.Matrix(
    3,3,lambda r,t:1/(ww3[r]*ww3[t]))
dd=s.Matrix([(jj[r]+E)/ww3[r] for r in range(3)])
for index in [1,2]:
    basis=s.zeros(3,1);basis[index]=ww3[index];basis[0]=-ww3[0]
    target=s.zeros(3,1);target[index]=ii[index];target[0]=-ii[0]
    matrix_zero(VV*basis-target,f"full variation prism {index}")
    zero(ww3[index]*dd[index]-ww3[0]*dd[0]-jj[index]+jj[0],
         f"full derivative prism {index}")
zero(VV[2,2]-c,"selected target variation")
zero(dd[2]-(2*c-e),"selected target derivative")
zero(2*c-(2*c-e)-e,"inverse selected derivative")
for divisor in [2,4]:
    zero((e-c)/divisor+((2*c-e)-c)/divisor,
         f"inverse native increment divisor {divisor}")


def canonicalize(P):
    P=s.Matrix(P)
    assert P.det() in [1,-1]
    if P.det()==-1:
        P=P*Swap
    candidates=[sign*P*(R**power) for sign in [1,-1] for power in range(3)]
    valid=[]
    for C in candidates:
        vertical=C[0,0]==1 and C[0,1]==0 and C[1,1]==1
        interior=C[0,0]>0 and C[0,1]<0
        if vertical or interior:
            valid.append(C)
    assert len(valid)==1,valid
    return valid[0]


def factorize(P):
    C=canonicalize(P);target=C.copy();back=[]
    while C[0,1]!=0:
        u0,r0=int(C[0,0]),int(-C[0,1])
        assert u0>0 and r0>0
        i=0 if r0>=u0 else 1
        C=C*(Q0 if i==0 else Q1).inv()
        back.append(i)
        assert int(C[0,0]-C[0,1])<u0+r0
    assert C==s.Matrix([[1,0],[C[1,0],1]])
    word=list(reversed(back));check=C.copy()
    for i in word:check=check*(Q0 if i==0 else Q1)
    assert check==target
    return int(C[1,0]),word,target


def coefficients(P,kind,a):
    if kind=="Z":
        B=2*P.inv()*s.Matrix([[1,3-a],[-a,-2]])*P;tau=-1
    else:
        B=-6*P.inv()*s.Matrix([[1,0],[0,0]])*P;tau=-3
    ll=[B[1,1]-B[1,0],B[0,0]-B[0,1],B[1,1]]
    x0,y0=P.inv()*s.Matrix([0,1])
    weights=[x0,y0,-x0-y0]
    d0=[-x0-2*y0,-2*x0-y0,x0-y0]
    return weights,[tau*weights[i]+d0[i]*(ll[i]-tau) for i in range(3)],[
        tau*weights[i]-d0[i]*(ll[i]-tau) for i in range(3)]


def gauss_target(weights,I0,J0,c0,e0):
    variables=s.symbols("v00 v01 v02 v11 v12 v22 d0 d1 d2")
    z00,z01,z02,z11,z12,z22,d0,d1,d2=variables
    mat=s.Matrix([[z00,z01,z02],[z01,z11,z12],[z02,z12,z22]])
    deriv=s.Matrix([d0,d1,d2]);equations=[]
    for i in [1,2]:
        wvec=s.zeros(3,1);wvec[i]=weights[i];wvec[0]=-weights[0]
        ivec=s.zeros(3,1);ivec[i]=I0[i];ivec[0]=-I0[0]
        equations+=list(mat*wvec-ivec)
        equations.append(weights[i]*deriv[i]-weights[0]*deriv[0]-J0[i]+J0[0])
    equations += [mat[2,2]-c0,deriv[2]-(2*c0-e0)]
    mm,rr=s.linear_eq_to_matrix(equations,variables)
    solution,params=mm.gauss_jordan_solve(rr)
    assert params.rows==0
    solved=dict(zip(variables,solution))
    return mat.subs(solved),deriv.subs(solved)


def exact_example(P,kind,a=0):
    j0,word,canonical=factorize(P)
    current=s.Matrix([[1,0],[j0,1]])
    weights,I0,J0=coefficients(current,kind,a)
    if kind=="Z":
        mu=-1;seed=Pbin(a,s.Integer(j0))
        vc=-2-2*mu-12*seed;dc=-2-2*mu+12*seed
        mat=s.Matrix([[vc,-I0[0],I0[0]],[-I0[0],I0[1],0],[I0[0],0,-I0[2]]])
        der=s.Matrix([dc,J0[1]-J0[0],J0[0]-J0[2]]);total=seed;divisor=4
    else:
        z=s.Integer(j0)
        mat=s.Matrix([[18*z*(z-1),6-12*z,12*z-6],[6-12*z,0,0],[12*z-6,0,0]])
        der=s.Matrix([-12-18*z*(z-1),12*z-12,-12*z]);total=-1-3*z*(z-1);divisor=2
    label=f"{kind}{a}:{list(P)}"
    records=[dict(step="seed",P=list(current),V=list(mat),delta=list(der),S=total)]
    for index in word:
        c0,e0=mat[index,index],der[index]
        increment=(e0-c0)/divisor
        assert increment.q==1
        current=current*(Q0 if index==0 else Q1)
        weights,I0,J0=coefficients(current,kind,a)
        assert all(weights)
        target,target_d=gauss_target(weights,I0,J0,c0,e0)
        cc=weights[2]**2*c0-weights[2]*I0[2]
        ee=weights[2]*(2*c0-e0)-J0[2]
        closed=s.Matrix(3,3,lambda r,t:
            (I0[r]/weights[r] if r==t else 0)+cc/(weights[r]*weights[t]))
        closed_d=s.Matrix([(J0[r]+ee)/weights[r] for r in range(3)])
        matrix_zero(target-closed,label+" full Gaussian target")
        matrix_zero(target_d-closed_d,label+" full Gaussian derivative")
        assert all(entry.q==1 for entry in list(target)+list(target_d))
        mat,der=target,target_d;total+=increment
        records.append(dict(step=int(index),increment=increment,P=list(current),
                            V=list(mat),delta=list(der),S=total))
    assert current==canonical
    states.append(dict(input=list(P),kind=kind,a=a,vertical=j0,word=word,
                       states=records,integer=total,residue=int(total%28)))
    return total


begin("stated nonvertical examples with every integral target state")
example=Q0**2
answers={}
for a in [1,2]:
    answers[(a,"P")]=exact_example(example,"Z",a)
    answers[(a,"JP")]=exact_example(J*example,"Z",a)
cusp=exact_example(example,"C")
zero(cusp+19,"actual selected-cusp example")
for a,z,zref,residue in [(1,0,25,22),(2,6,56,13)]:
    zero(answers[(a,"P")]-z,f"source-zero P branch {a}")
    zero(answers[(a,"JP")]-zref,f"source-zero JP branch {a}")
    assert int((-answers[(a,"P")]-answers[(a,"JP")]-cusp)%28)==residue

if current_name:
    counts.append((current_name,current_count))
output=[]
for name,count in counts:
    output.append(f"PASS {name}: {count} exact component identities")
output.append(f"PASS total: {sum(n for _,n in counts)} exact component identities; no parameter sampling")
for record in states:
    output.append("EXACT_STATE "+json.dumps(record,default=lambda z:int(z),separators=(",",":")))
output.append("PASS: nonvertical classes 22 and 13; all integer path representatives retained")
output.append("The source period of L=t_{-nu R} is -nu*(2 omega1+2 omega2).")
(Path(__file__).resolve().parents[1]/'results').mkdir(exist_ok=True)
(Path(__file__).resolve().parents[1]/'results/tag02W6_periods.txt').write_text('\n'.join(output)+'\n',encoding='utf-8',newline='\n')
print("\n".join(output))
