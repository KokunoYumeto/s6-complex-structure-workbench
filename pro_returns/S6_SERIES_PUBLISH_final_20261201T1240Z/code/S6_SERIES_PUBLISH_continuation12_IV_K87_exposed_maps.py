"""Exposed K87 source/formula comparison and complete finite witnesses.

This program has seen the printed statement and proof.  It supplies no
independent-check, whole-atlas, final-build or criterion-closure credit.
"""
from collections import deque
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "agents/continuation12_IV_K87_text"
checks = []

def check(name, lhs, rhs=0):
    if isinstance(lhs, s.MatrixBase) and rhs == 0:
        rhs = s.zeros(*lhs.shape)
    diff = lhs-rhs
    entries = list(diff) if isinstance(diff, s.MatrixBase) else [diff]
    assert all(s.simplify(x) == 0 for x in entries), (name, diff)
    checks.append(name)
    print(f"PASS {len(checks):02d} {name}")

M,n,L,J,ep,theta,tau,qq,jab,Ds,Dl = s.symbols(
    "M n L J ep theta tau qq jab Ds Dl", nonzero=True)
Hchange=s.Matrix([[-1,-1],[3,2]])
check("marked H K determinant",Hchange.det(),1)
check("marked H K inverse",Hchange.inv(),s.Matrix([[2,1],[-3,-1]]))
sigma=s.Matrix([-ep*tau*Ds,-ep*tau*Dl-ep*M*tau*(tau-1)-tau*jab])
origin=s.Matrix([ep*qq*Ds/(2*M),
                 ep*qq*Dl/(2*M)+ep*qq**2/(4*M)+ep*qq*tau-tau*jab])
K=s.Matrix([Ds,Dl+qq+2*M*tau])
closing=s.Matrix([0,ep*qq-jab])
check("ordinary-origin full closing difference",origin.subs(tau,tau+1)-origin,closing)
check("cusp-origin full closing difference",sigma.subs(tau,tau+1)-sigma,closing-ep*K)
cut=(sigma-origin).subs(tau,tau+theta)-(sigma-origin)
check("ordinary-to-cusp whole-cut difference",cut,
      -ep*theta*K-s.Matrix([0,ep*M*theta*(theta-1)]))
bounded=-theta*closing-cut
check("bounded forward logarithm with terminal marking",bounded,
      ep*theta*(K-s.Matrix([0,qq]))+s.Matrix([0,theta*jab+ep*M*theta*(theta-1)]))
check("bounded forward reciprocal",bounded+theta*closing+cut)
check("moving-period quadratic adapter",bounded,
      ep*theta*(K.subs(tau,tau+theta)-s.Matrix([0,qq]))
      +s.Matrix([0,theta*jab-ep*M*theta*(theta+1)]))
eold,uold,g,eta,u=s.symbols("eold uold g eta u",nonzero=True)
order,ncap,dcap=s.symbols("order ncap dcap",nonzero=True)
Aminus=s.eye(4)
Aminus[0,3]=-1/order;Aminus[1,3]=ncap/order;Aminus[2,3]=dcap/order
Aplus=s.eye(4)
Aplus[0,3]=1/order;Aplus[1,3]=-ncap/order;Aplus[2,3]=-dcap/order
Hcap=s.eye(4);Hcap[1,0]=ncap;Hcap[2,0]=dcap
untwisted=s.eye(4);untwisted[0,3]=-1/order
check("full angular suspension physical inverse-generator map",Aminus*Aplus,s.eye(4))
check("complete cap-to-ordinary angular square",Hcap*Aminus*Hcap.inv(),untwisted)
check("complete root-overlap inverse",Hcap*Hcap.inv(),s.eye(4))
check("cut endpoint full first factor",g**(-ep)*g**ep,1)
check("cut endpoint full line factor",u**-1*eta**(-ep)*u*eta**ep,1)

A,D,a,b,c,aa,bb,cc=s.symbols("A D a b c aa bb cc",nonzero=True)
vertex=s.Matrix([a/(A*D),A*b,D*c])
check("first vertex full height",s.prod(vertex),a*b*c)
check("first vertex exact inverse",
      s.Matrix([A*D*vertex[0],vertex[1]/A,vertex[2]/D]),s.Matrix([a,b,c]))
vertex2=s.Matrix([A*D*aa,bb/D,cc/A])
check("second vertex full height",s.prod(vertex2),aa*bb*cc)
check("second vertex exact inverse",
      s.Matrix([vertex2[0]/(A*D),D*vertex2[1],A*vertex2[2]]),s.Matrix([aa,bb,cc]))
alpha=s.symbols("alpha")
at,ag,am,az=s.symbols("at ag am az")
period=s.Matrix([[at,ag],[am,az]])
period_inverse=s.Matrix([[az,-ag],[-am,at]])/(at*az-ag*am)
check("full imaginary-period inverse right composition",period*period_inverse,s.eye(2))
check("full imaginary-period inverse left composition",period_inverse*period,s.eye(2))
# Coefficients of (d xi,du,dv,d gamma,d theta).
conn=s.Matrix([1,0,L*theta,alpha+J*theta,0])
transformed=s.Matrix([1,-n,(L+n*J)*theta-n*(alpha+J*theta),alpha+J*theta,0])
check("entire shear connection primitive",transformed-conn,s.Matrix([0,-n,-n*alpha,0,0]))
phi,dphi=s.symbols("phi dphi")
E12=s.zeros(6);E12[0,1]=1
E32=s.zeros(6);E32[2,1]=1
G=s.eye(6)+n*phi*E12-n*E32
check("whole tangent matrix inverse",G.inv(),s.eye(6)-n*phi*E12+n*E32)
MC=G.inv()*(n*dphi*E12)
check("whole tangent Maurer matrix",MC,n*dphi*E12)
check("whole tangent transgression square",MC*MC,s.zeros(6))

# Exterior algebra in (d alpha,du,dv,d gamma,d theta).
def add(*forms):
    result={}
    for form in forms:
        for word,value in form.items():
            result[word]=s.expand(result.get(word,0)+value)
    return {word:value for word,value in result.items() if value!=0}
def scale(form,value):
    return {word:s.expand(value*coefficient) for word,coefficient in form.items()}
def wedge(left,right):
    result={}
    for a0,x in left.items():
        for b0,y in right.items():
            word=a0+b0
            if len(set(word))!=len(word):
                continue
            inversions=sum(word[i]>word[j] for i in range(len(word)) for j in range(i+1,len(word)))
            key=tuple(sorted(word))
            result[key]=s.expand(result.get(key,0)+(-1)**inversions*x*y)
    return {word:value for word,value in result.items() if value!=0}
da,du,dv,dgamma,dtheta=[{(i,):s.Integer(1)} for i in range(5)]
Xi=wedge(dtheta,dv);Psi=wedge(dtheta,dgamma)
check("theta b tensor square",sum(wedge(Xi,Xi).values()),0)
check("theta gamma tensor square",sum(wedge(Psi,Psi).values()),0)
check("both tensor mixed square",sum(wedge(Xi,Psi).values()),0)
check("ordered Wang coordinate swap",s.Matrix([[0,1],[1,0]]).det(),-1)
F=add(wedge(add(da,scale(dtheta,J)),add(dgamma,scale(dv,n))),
      scale(wedge(dtheta,dv),L))
beta=add(scale(du,-n),scale(dv,-n*alpha))
dbeta=scale(wedge(da,dv),-n)
t=s.symbols("t")
Ft=add(F,scale(dbeta,t))
integrand=scale(wedge(beta,wedge(Ft,Ft)),3)
assert set(integrand)=={(0,1,2,3,4)}
collar=s.integrate(integrand[(0,1,2,3,4)],(t,0,1))
check("complete relative cubic collar",collar,6*L*n+3*J*n*n)
change=3*n*J-collar
check("interior plus outward collar",change,-6*L*n-3*J*n*(n-1))
check("component winding subtraction at positive fan",
      (change-change.subs(n,1)).subs({L:-M,J:2*M}),-6*M*(n-1)**2)
chi,A0=s.symbols("chi A0")
mu=6*chi
rho=2*M-6*chi-6*M*(n-1)**2
ordinary=s.Matrix([2*mu-4*M,2*rho])
check("doubled ordinary variation",-(ordinary[0]+ordinary[1]),12*M*(n-1)**2)
check("doubled derivative with A0= M/3-chi",
      -ordinary[0]+ordinary[1],24*(M/3-chi)-12*M*(n-1)**2)
mun,rhon,sn=s.symbols("mun rhon sn")
vdiag=4*M-2*mun-2*rhon;deriv=4*M-2*mun+2*rhon
check("single native right coordinate",(deriv-vdiag)/4,rhon)
check("selected reset variation",vdiag.subs({mun:mun+2*rhon,rhon:-rhon},simultaneous=True),vdiag)
check("selected reset derivative",deriv.subs({mun:mun+2*rhon,rhon:-rhon},simultaneous=True),2*vdiag-deriv)
check("selected central update inverse",sn+rhon-rhon,sn)

Q0=s.Matrix([[1,-1],[0,1]]);Q1=s.Matrix([[1,0],[-1,1]])
R=s.Matrix([[-1,-1],[1,0]])
check("fan rotation order",R**3,s.eye(2))
vx,vy,wx,wy=s.symbols("vx vy wx wy")
v=s.Matrix([vx,vy]);w=s.Matrix([wx,wy]);P=s.Matrix.hstack(v,w)
check("rotation first column",P*R[:,0],w-v)
check("rotation second column",P*R[:,1],-v)
units=s.Matrix(2,2,s.symbols("u11 u12 u21 u22",nonzero=True))
def unit_change(U,P):
    inv=P.inv()
    return s.Matrix(2,2,lambda i,j:s.prod(
        U[h,k]**(inv[i,h]*P[k,j]) for h in range(2) for k in range(2)))
for i,Q in enumerate((Q0,Q1)):
    check(f"Q{i} exact matrix inverse",Q*Q.inv(),s.eye(2))
    check(f"Q{i} all four unit roundtrips",unit_change(unit_change(units,Q),Q.inv()),units)
z,n0,n1=s.symbols("z n0 n1",nonzero=True)
z1,p1,p2=n0/n1,z*n1,n1
check("first other-ruling full height",z1*p1*p2,z*n0*n1)
check("first ruling reciprocal inverse",
      s.Matrix([p1/p2,z1*p2,p2]),s.Matrix([z,n0,n1]))
z2,q1,q2=n1/n0,z*n0,n0
check("second other-ruling full height",z2*q1*q2,z*n0*n1)
check("second ruling reciprocal inverse",
      s.Matrix([q1/q2,q2,z2*q2]),s.Matrix([z,n0,n1]))
ee=s.symbols("ee",nonzero=True)
S=s.Matrix([[1+ee,1-ee],[1-ee,1+ee]])/2
check("normal-interchange unitary inverse",S*S.xreplace({ee:1/ee}),s.eye(2))
check("normal-interchange final matrix",S.subs(ee,-1),s.Matrix([[0,1],[1,0]]))

def mul(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
Q=(((1,-1),(0,1)),((1,0),(-1,1)))
def inverse(P):
    a,b=P[0];c,d=P[1]
    assert a*d-b*c==1
    return ((d,-b),(-c,a))
def trace_data(P,M):
    inv=inverse(P)
    B=mul(mul(inv,((0,0),(-1,2))),P)
    B=tuple(tuple(2*M*x for x in row) for row in B)
    lam=(B[1][1]-B[1][0],B[0][0]-B[0][1],B[1][1])
    x,y=inv[0][1],inv[1][1]
    weights=(x,y,-x-y);normal=(-x-2*y,-2*x-y,x-y)
    I=tuple(2*M*weights[i]+normal[i]*(lam[i]-2*M) for i in range(3))
    W=tuple(2*M*weights[i]-normal[i]*(lam[i]-2*M) for i in range(3))
    return dict(B=B,lam=lam,w=weights,d=normal,I=I,W=W,t0=2*M)
def initial(n,M=21,A0=3):
    V=((12*M*(n-1)**2,8*M*(1-n),8*M*(n-1)),
       (8*M*(1-n),4*M,0),(8*M*(n-1),0,4*M))
    derivative=(24*A0-12*M*(n-1)**2,8*M*(n-1),8*M*(1-n))
    return dict(n=n,word=[],P=((1,0),(n,1)),V=V,delta=derivative,
                S=A0-M*(n-1)**2,steps=[])
def integral(q):
    q=Fraction(q)
    assert q.denominator==1,q
    return q.numerator
def advance(state,i,M=21):
    P=mul(state["P"],Q[i])
    td=trace_data(P,M)
    w,I,W=td["w"],td["I"],td["W"]
    assert all(w),w
    a,b=state["V"][i][i],state["delta"][i]
    C=w[2]**2*a-w[2]*I[2]
    E=w[2]*(2*a-b)-W[2]
    V=tuple(tuple(integral((Fraction(I[j],w[j]) if j==k else 0)
                             +Fraction(C,w[j]*w[k])) for k in range(3)) for j in range(3))
    derivative=tuple(integral(Fraction(W[j]+E,w[j])) for j in range(3))
    increment=integral(Fraction(b-a,4))
    step=dict(i=i,P=P,selected=(a,b),increment=increment,V=V,delta=derivative,
              S=state["S"]+increment,**td)
    return dict(n=state["n"],word=state["word"]+[i],P=P,V=V,delta=derivative,
                S=step["S"],steps=state["steps"]+[step])
def prism_equations(V,derivative,td):
    w,I,W=map(s.Matrix,(td["w"],td["I"],td["W"]))
    basis=s.eye(3);equations=[]
    for j in (1,2):
        equations.extend(V*(w[j]*basis[:,j]-w[0]*basis[:,0])-I[j]*basis[:,j]+I[0]*basis[:,0])
        equations.append(w[j]*derivative[j]-w[0]*derivative[0]-W[j]+W[0])
    return equations
for n0 in (-2,0,1,3):
    state=initial(n0)
    equations=prism_equations(s.Matrix(state["V"]),s.Matrix(state["delta"]),
                              trace_data(state["P"],21))
    check(f"vertical n={n0} all integral prism equations",s.Matrix(equations),s.zeros(8,1))

example=advance(advance(initial(0),0),1)
check("printed worked fan matrix",s.Matrix(example["P"]),s.Matrix([[2,-1],[-1,1]]))
check("printed worked fan variation",s.Matrix(example["V"]),
      s.Matrix([[9912,6300,-4200],[6300,3864,-2100],[-4200,-2100,1512]]))
check("printed worked fan derivative",s.Matrix(example["delta"]),s.Matrix([-12000,-8016,4896]))
check("printed worked fan integer",s.Integer(example["S"]),-972)

# Find finite witnesses, then derive every retained target by its complete
# nine-unknown linear system.  The finite search is not the all-fan proof.
witnesses={}
queue=deque(initial(n0) for n0 in (1,0,2,-1,3,-2,4,-3))
visited=0
while queue and len(witnesses)<28:
    state=queue.popleft();visited+=1
    residue=state["S"]%28
    if residue not in witnesses:
        witnesses[residue]=state
    if len(state["word"])<8:
        for i in ((0,) if not state["word"] else (0,1)):
            queue.append(advance(state,i))
assert set(witnesses)==set(range(28)),sorted(witnesses)
unknowns=s.symbols("v00 v01 v02 v11 v12 v22 d0 d1 d2")
v00,v01,v02,v11,v12,v22,d0,d1,d2=unknowns
unknownV=s.Matrix([[v00,v01,v02],[v01,v11,v12],[v02,v12,v22]])
unknownD=s.Matrix([d0,d1,d2])
solve_count=0
for residue,state in sorted(witnesses.items()):
    start=initial(state["n"])
    product=start["P"]
    for step in state["steps"]:
        product=mul(product,Q[step["i"]])
        assert product==step["P"]
        a,b=step["selected"]
        equations=prism_equations(unknownV,unknownD,step)+[v22-a,d2-(2*a-b)]
        solutions=s.linsolve(equations,unknowns)
        assert len(solutions)==1
        solution=next(iter(solutions))
        assert not set(unknowns)&set().union(*(entry.free_symbols for entry in solution))
        values=dict(zip(unknowns,solution))
        assert unknownV.subs(values)==s.Matrix(step["V"])
        assert unknownD.subs(values)==s.Matrix(step["delta"])
        assert all(value.is_Integer for value in solution)
        solve_count+=1
    assert product==state["P"] and state["S"]%28==residue
    print(f"WITNESS {residue:02d} n={state['n']} word={''.join(map(str,state['word'])) or 'empty'} "
          f"P={state['P']} S={state['S']} pairs={[tuple(z['selected']) for z in state['steps']]} "
          f"increments={[z['increment'] for z in state['steps']]}")
record=dict(scope="Exposed current K87 finite witnesses, no independent or all-atlas credit.",
            degree_M=21,seed_A0=3,cap_tuple=[3,7,1,-2,0,0],
            formula_checks=checks,search_states=visited,complete_target_linear_solves=solve_count,
            witnesses={str(residue):state for residue,state in sorted(witnesses.items())})
target=OUT/"S6_SERIES_PUBLISH_IV_K87_witnesses.json"
target.write_text(json.dumps(record,indent=2)+"\n")
print(f"PASS TOTAL {len(checks)} named exact symbolic checks.")
print(f"PASS all 28 residues; {solve_count} complete nine-unknown target solves; {visited} finite search states.")
print("WITNESS_JSON_SHA256",sha256(target.read_bytes()).hexdigest())
print("Scope: exposed K87 source/formula comparison and finite witnesses only; no independent or closure credit.")
