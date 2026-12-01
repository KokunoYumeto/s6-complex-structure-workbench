"""Exact algebra for the exposed K93 text review, continuation 12.

One evidence group; no independent or pre-exposure claim. The full Gaussian
target method is the one used in this agent's K92 exposed review. This file
does not import or execute that frozen program, or any historical K93 check.
Only the sixteen stated witnesses are executed; the all-input result is the
symbolic finite-word induction.
"""
from pathlib import Path
import json
import sympy as s

GROUP = "continuation12_IV_K93_exposed_text"
counts = []
name = None
count = 0
histories = []


def begin(title):
    global name, count
    if name is not None:
        counts.append((name, count))
    name, count = title, 0


def zero(value, description):
    global count
    assert s.factor(s.cancel(value)) == 0, (description, value)
    count += 1


def zeros(matrix, description):
    for i, value in enumerate(matrix):
        zero(value, description + ":" + str(i))


E = s.Matrix([[0, 1], [1, 0]])
J = s.diag(-1, 1)
R = s.Matrix([[-1, -1], [1, 0]])
Q = [s.Matrix([[1, -1], [0, 1]]), s.Matrix([[1, 0], [-1, 1]])]
K = s.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 1]])
e2 = s.Matrix([0, 1])
a, j, x, y = s.symbols("a j x y")
r, u = s.symbols("r u", positive=True)
h = s.symbols("h")
P = s.Matrix([[u, -r], [h, (1-r*h)/u]])
Pstar = J * P * E


def norm(x0, y0):
    return x0*x0+x0*y0+y0*y0


def pbin(a0, j0):
    return s.expand((3-a0)*(j0+1)*j0*(j0-1)/3+a0*(j0+1)*j0/2)


def fan_data(P0, kind, a0):
    if kind == "Z":
        B = 2*P0.inv()*s.Matrix([[1, 3-a0], [-a0, -2]])*P0
        tau = -1
    else:
        B = -6*P0.inv()*s.Matrix([[1, 0], [0, 0]])*P0
        tau = -3
    B = B.applyfunc(s.cancel)
    ell = s.Matrix([B[1,1]-B[1,0], B[0,0]-B[0,1], B[1,1]])
    x0, y0 = P0.inv()*e2
    w = s.Matrix([x0, y0, -x0-y0])
    d = s.Matrix([-x0-2*y0, -2*x0-y0, x0-y0])
    I = s.Matrix([tau*w[i]+d[i]*(ell[i]-tau) for i in range(3)])
    L = s.Matrix([tau*w[i]-d[i]*(ell[i]-tau) for i in range(3)])
    return B, ell, w, d, I, L


def gaussian_target(w, I, L, c, e):
    variables = s.symbols("v00 v01 v02 v11 v12 v22 d0 d1 d2")
    z00,z01,z02,z11,z12,z22,d0,d1,d2 = variables
    V = s.Matrix([[z00,z01,z02],[z01,z11,z12],[z02,z12,z22]])
    derivative = s.Matrix([d0,d1,d2])
    equations = []
    for index in (1, 2):
        v = s.zeros(3,1); v[index] = w[index]; v[0] = -w[0]
        target = s.zeros(3,1); target[index] = I[index]; target[0] = -I[0]
        equations.extend(V*v-target)
        equations.append(w[index]*derivative[index]-w[0]*derivative[0]-L[index]+L[0])
    equations += [V[2,2]-c, derivative[2]-(2*c-e)]
    A, b = s.linear_eq_to_matrix(equations, variables)
    solution, parameters = A.gauss_jordan_solve(b)
    assert parameters.rows == 0
    substitution = dict(zip(variables, solution))
    return V.subs(substitution).applyfunc(s.factor), derivative.subs(substitution).applyfunc(s.factor)


begin("fan, index-module and reflected-word morphisms")
zeros(R**3-s.eye(2), "rotation inverse")
zeros(E**2-s.eye(2), "column swap inverse")
zeros(K**2-s.eye(3), "index swap inverse")
for xx, yy in [(y,x), (y,-x-y), (-x,-y)]:
    zero(norm(xx,yy)-norm(x,y), "norm under identical fan")
zeros(s.Matrix([-y-x,x]).subs({x:y,y:-x-y}, simultaneous=True)-s.Matrix([x,y]),
      "inverse coordinate rotation")
zero(P.det()-1, "full canonical determinant")
zeros(P.inv()*e2-s.Matrix([r,u]), "physical coordinates")
zeros(Pstar.inv()*e2-s.Matrix([u,r]), "reflected physical coordinates")
for i in (0, 1):
    zeros(J*(P*Q[i])*E-Pstar*Q[1-i], "complete reflected generator")
T = s.Matrix([[1,0],[j,1]])
zeros(J*(T*Q[0])*E-s.Matrix([[1,0],[1-j,1]])*Q[0], "common first factor")
diagonal = s.Matrix.vstack(s.eye(3), K, s.eye(3), s.eye(3))
projection = s.Matrix.hstack(s.eye(3), s.zeros(3,9))
zeros(projection*diagonal-s.eye(3), "inverse on image of combined-index inclusion")

begin("full paired winding and all three prism indices")
BZ,ellZ,w,d,IZ,LZ = fan_data(P,"Z",a)
BS,ellS,ws,ds,IS,LS = fan_data(Pstar,"Z",a)
BC,ellC,wc,dc,IC,LC = fan_data(P,"C",a)
zeros(BZ+E*BS*E+2*BC+8*s.eye(2), "full combined winding")
zero(s.trace(BS)+2, "reflected source-zero trace")
zeros(K*ws-w, "reflected full weight vector")
zeros(K*ds-s.diag(1,1,-1)*d, "reflected full normal vector")
tilde = E*BS*E
ell_tilde = s.Matrix([tilde[1,1]-tilde[1,0],tilde[0,0]-tilde[0,1],tilde[1,1]])
for i in (0,1):
    zero((K*ellS)[i]-ell_tilde[i], "reflected ell first two")
zero((K*ellS)[2]+1+(ell_tilde[2]+1), "reflected ell third trace")
zeros(IZ+K*IS+2*IC+8*w, "combined variation RHS")
zeros(LZ+K*LS+2*LC+8*w, "combined derivative RHS")

begin("complete symbolic common first-target systems and seed")
zero(pbin(a,j)+pbin(a,1-j)-3*j*(j-1)-a, "all-integer seed polynomial")
mu = 2-a


def source_selected(a0, j0):
    return -2-2*(2-a0)-12*pbin(a0,j0), -2-2*(2-a0)+12*pbin(a0,j0)


def cusp_selected(j0):
    return 18*j0*(j0-1), -12-18*j0*(j0-1)


seed_matrices = []
seed_vectors = []
for kind, j0 in [("Z",j), ("Z",1-j), ("C",j)]:
    target = s.Matrix([[1,-1],[j0,1-j0]])
    _,_,wt,_,It,Lt = fan_data(target,kind,a)
    c,e = source_selected(a,j0) if kind=="Z" else cusp_selected(j0)
    V, derivative = gaussian_target(wt,It,Lt,c,e)
    seed_matrices.append(V)
    seed_vectors.append(derivative)
common_V = seed_matrices[0]+K*seed_matrices[1]*K+2*seed_matrices[2]
common_D = seed_vectors[0]+K*seed_vectors[1]+2*seed_vectors[2]
expected_V = s.Matrix([
    [-8*(4*a+3),-16*(2*a+1),8*(2*a+1)],
    [-16*(2*a+1),-8*(4*a+3),8*(2*a+1)],
    [8*(2*a+1),8*(2*a+1),-4*(2*a+3)]])
expected_D = s.Matrix([16*(4*a-3),16*(4*a-3),-4*(8*a-3)])
zeros(common_V-expected_V, "all nine combined first entries")
zeros(common_D-expected_D, "all three combined first derivatives")
c0,e0 = cusp_selected(j)
zero(6*pbin(a,j)+6*pbin(a,1-j)+(e0-c0)/2-6*(a-1), "first class increment")


def closed(a0, S0):
    return 1-a0-3*(a0-1)*(S0-1)-s.Rational(1,4)*(2*a0+1)*(S0-1)*(S0-3)


def combined_state(a0, r0, u0):
    weights = s.Matrix([r0,u0,-r0-u0])
    Delta = r0*u0*(r0+u0)
    S0 = norm(r0,u0)
    c = -4*(2*a0+1)*Delta**2
    e = 4*Delta*((2*a0+1)*S0+2*a0-8)
    matrix = s.Matrix(3,3,lambda i,j0:
                      (-8 if i==j0 else 0)+c/(weights[i]*weights[j0]))
    derivative = s.Matrix([-8+e/weights[i] for i in range(3)])
    return weights,Delta,S0,matrix,derivative


begin("full closed arrays, both generators and all-input increments")
weights,Delta,S0,V0,D0 = combined_state(a,r,u)
_,_,_,seedV,seedD = combined_state(a,s.Integer(1),s.Integer(1))
zeros(seedV-expected_V, "closed full first seed")
zeros(seedD-expected_D, "closed derivative seed")
zero(closed(a,1)-(1-a), "vertical seed")
zero(closed(a,3)-7*(1-a), "first seed class")
for i in (1,2):
    q=s.zeros(3,1);q[i]=weights[i];q[0]=-weights[0]
    zeros(V0*q+8*q, "complete combined prism")
    zero(weights[i]*D0[i]-weights[0]*D0[0]+8*(weights[i]-weights[0]),
         "combined derivative prism")
for expr in list(V0)+list(D0):
    assert s.denom(s.cancel(expr)) == 1
for i,(rr,uu) in enumerate([(r+u,u),(r,r+u)]):
    wt,Dt,St,Vt,derivative_t = combined_state(a,rr,uu)
    q=s.cancel(Delta/weights[i])
    zero(St-S0-2*q, "full norm update")
    zero(Dt/wt[2]+q, "full product-weight update")
    zero(Vt[2,2]-V0[i,i], "selected variation reset")
    zero(derivative_t[2]-2*V0[i,i]+D0[i], "selected derivative reset")
    inc=-(D0[i]-V0[i,i])/4
    zero(inc+(2*a+1)*q*q+q*((2*a+1)*S0+2*a-8), "native class increment")
    zero(closed(a,St)-closed(a,S0)-inc, "closed class recurrence")
reset=s.Matrix([[1,0],[2,-1]])
zeros(reset**2-s.eye(2), "selected reset inverse")
native=s.Matrix([[1,2,0],[0,-1,0],[0,1,1]])
zeros(native**2-s.eye(3), "native coordinate inverse")

begin("complete parity and residue quotient")
t=s.symbols("t",integer=True)
for xx,yy in [(1,0),(0,1),(1,1)]:
    assert norm(xx,yy)%2==1
zero(closed(1,2*t+1)+3*t*(t-1), "good integer polynomial")
zero(closed(2,2*t+1)+5*t*t+t+1, "reduced integer polynomial")
zero(closed(1,2*(t+28)+1)-closed(1,2*t+1)+28*(6*t+81), "good exact period")
zero(closed(2,2*(t+28)+1)-closed(2,2*t+1)+28*(10*t+141), "reduced exact period")
images={1:{0,6,8,10,14,20,22,24},2:{5,7,9,13,19,21,23,27}}
for branch in (1,2):
    assert {int(closed(branch,2*v+1)%28) for v in range(28)}==images[branch]
    assert {int(closed(branch,2*v+1)%4) for v in range(4)}==({0,2} if branch==1 else {1,3})
    assert {int(closed(branch,2*v+1)%7) for v in range(7)}==({0,1,3,6} if branch==1 else {0,2,5,6})


def canonicalize(P0):
    P0=s.Matrix(P0)
    assert P0.det() in (-1,1)
    if P0.det()==-1:
        P0=P0*E
    candidates=[sign*P0*(R**power) for sign in (1,-1) for power in range(3)]
    candidates=[M for M in candidates if
                (M[0,0]==1 and M[0,1]==0 and M[1,1]==1)
                or (M[0,0]>0 and M[0,1]<0)]
    assert len(candidates)==1
    return candidates[0]


def factorize(P0):
    C=canonicalize(P0);target=C.copy();reverse=[]
    while C[0,1]!=0:
        uu,rr=C[0,0],-C[0,1]
        assert uu>0 and rr>0
        i=0 if rr>=uu else 1
        C=C*Q[i].inv()
        assert C[0,0]-C[0,1]<uu+rr
        reverse.append(i)
    assert C==s.Matrix([[1,0],[C[1,0],1]])
    word=list(reversed(reverse));product=C.copy()
    for i in word:
        product=product*Q[i]
    assert product==target
    return C[1,0],word,target


def execute(P0,kind,branch):
    j0,word,target=factorize(P0)
    current=s.Matrix([[1,0],[j0,1]])
    _,_,w0,_,I0,L0=fan_data(current,kind,branch)
    if kind=="Z":
        c,e=source_selected(branch,j0)
        matrix=s.Matrix([[c,-I0[0],I0[0]],[-I0[0],I0[1],0],[I0[0],0,-I0[2]]])
        derivative=s.Matrix([e,L0[1]-L0[0],L0[0]-L0[2]])
        total=pbin(branch,j0);divisor=4
    else:
        matrix=s.Matrix([[18*j0*(j0-1),6-12*j0,12*j0-6],
                         [6-12*j0,0,0],[12*j0-6,0,0]])
        derivative=s.Matrix([-12-18*j0*(j0-1),12*j0-12,-12*j0])
        total=-1-3*j0*(j0-1);divisor=2
    records=[dict(step="seed",P=list(current),V=list(matrix),delta=list(derivative),value=total)]
    for index in word:
        c,e=matrix[index,index],derivative[index]
        increment=(e-c)/divisor
        assert increment.q==1
        current=current*Q[index]
        _,_,weights0,_,I0,L0=fan_data(current,kind,branch)
        matrix,derivative=gaussian_target(weights0,I0,L0,c,e)
        C=weights0[2]**2*c-weights0[2]*I0[2]
        F=weights0[2]*(2*c-e)-L0[2]
        explicit=s.Matrix(3,3,lambda i,j0:
                          (I0[i]/weights0[i] if i==j0 else 0)+C/(weights0[i]*weights0[j0]))
        explicit_d=s.Matrix([(L0[i]+F)/weights0[i] for i in range(3)])
        zeros(matrix-explicit,"full witness Gaussian variation")
        zeros(derivative-explicit_d,"full witness Gaussian derivative")
        zero(matrix[2,2]-c,"witness selected inverse variation")
        zero(2*matrix[2,2]-derivative[2]-e,"witness selected inverse derivative")
        assert all(v.q==1 for v in list(matrix)+list(derivative))
        total+=increment
        records.append(dict(step=int(index),increment=increment,P=list(current),
                            V=list(matrix),delta=list(derivative),value=total))
    assert current==target
    return dict(input=list(P0),kind=kind,branch=branch,vertical=j0,word=word,
                states=records,value=total)


WITNESSES=[
 (1,0,0,1,1,[1,0,0,1]),(1,6,3,4,37,[4,-3,-1,1]),
 (1,8,2,3,19,[3,-2,-1,1]),(1,10,1,2,7,[2,-1,1,0]),
 (1,14,1,5,31,[5,-1,1,0]),(1,20,7,10,219,[10,-7,3,-2]),
 (1,22,1,3,13,[3,-1,1,0]),(1,24,3,5,49,[5,-3,2,-1]),
 (2,5,2,3,19,[3,-2,-1,1]),(2,7,1,2,7,[2,-1,1,0]),
 (2,9,1,3,13,[3,-1,1,0]),(2,13,3,4,37,[4,-3,-1,1]),
 (2,19,2,9,103,[9,-2,-4,1]),(2,21,1,1,3,[1,-1,1,0]),
 (2,23,2,5,39,[5,-2,-2,1]),(2,27,0,1,1,[1,0,0,1]),
]
begin("all sixteen stated fans through three complete integral algorithms")
for branch,expected,rr,uu,ss,entries in WITNESSES:
    P0=s.Matrix(2,2,entries)
    zero(P0.det()-1,"witness determinant")
    zeros(P0.inv()*e2-s.Matrix([rr,uu]),"witness physical coordinates")
    zero(norm(rr,uu)-ss,"witness norm")
    runs=[execute(P0,"Z",branch),execute(J*P0,"Z",branch),execute(P0,"C",branch)]
    integer=-sum(run["value"] for run in runs)
    residue=int(integer%28)
    assert residue==expected==int(closed(branch,ss)%28)
    histories.append(dict(branch=branch,P=entries,physical=[rr,uu],norm=ss,
                          expected=expected,integer=integer,residue=residue,runs=runs))
for branch in (1,2):
    assert {h0["residue"] for h0 in histories if h0["branch"]==branch}==images[branch]
if name is not None:
    counts.append((name,count))
output=[f"PASS {title}: {number} exact component identities" for title,number in counts]
output.append(f"PASS total {sum(v for _,v in counts)} exact component identities")
output.append("PASS exact full parity and mod-28 quotient enumeration; no bounded parameter sampling")
for record in histories:
    output.append("FULL_WITNESS "+json.dumps(record,default=lambda v:int(v),separators=(",",":")))
output.append("PASS sixteen original witnesses, each with all three full Gaussian algorithm histories")
output.append("All-input geometry, finite-word termination, full line/root/cochain scope and integral maps are proved in the receiving text and full supplying proofs.")
output.append("Evidence group "+GROUP+"; exposed text work, no fresh independence claim.")
Path(__file__).with_suffix(".out").write_text("\n".join(output)+"\n")
print("\n".join(output))
