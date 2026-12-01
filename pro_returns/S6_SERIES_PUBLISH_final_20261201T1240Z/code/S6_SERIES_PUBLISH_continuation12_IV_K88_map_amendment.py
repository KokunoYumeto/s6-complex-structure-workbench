"""K88 exposed Cox/character and physical-coordinate clarification.
All target paragraphs were exposed before this computation.
This supplement does not change the frozen main checker or receiving source.
"""
from pathlib import Path
from hashlib import sha256
import sympy as s

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"agents/continuation12_IV_K88_text"
checks=[]
def eq(x,y):
    return len(x)==len(y) and all(s.cancel(a-b)==0 for a,b in zip(x,y))
def check(name,condition):
    assert condition,name
    checks.append(name)
    print("PASS",name)

z,n0,n1,A,D,q,Z,xi,Zp,xip=s.symbols("z n0 n1 A D q Z xi Zp xip",nonzero=True)
a0,a1,c0,c1,t=s.symbols("a0 a1 c0 c1 t",nonzero=True)
x=(z,n0,n1)
def ruling(i,x):
    z,n0,n1=x
    return (n0/n1,z*n1,n1) if i==0 else (n1/n0,z*n0,n0)
def ruling_inverse(i,y):
    v,u,w=y
    return (u/w,v*w,w) if i==0 else (u/w,w,v*w)
def L(i,x,A,D):
    z,n0,n1=x
    return (A*z,n0/(A*D),D*n1) if i==0 else (D*z,n0/(A*D),A*n1)
def Lt(i,x,A,D):
    v,u,w=x
    return (v/(A*D**2),A*D*u,D*w) if i==0 else (A**2*D*v,u/A,w/(A*D))
def X(i,Z,xi):
    return (Z,q/(Z*xi),xi) if i==0 else (xi,q/(Z*xi),Z)
def Xi(i,x):
    z,n0,n1=x
    return (z,n1) if i==0 else (n1,z)
def Y(i,Zp,xip):
    return (q/(Zp*xip),Zp,xip) if i==0 else (Zp*xip/q,q/Zp,q/xip)
def Yi(i,y):
    v,u,w=y
    return (u,w) if i==0 else (q/u,q/w)
def chi(i,x):
    Z,xi=x
    return (Z*xi,xi) if i==0 else (Z,Z*xi)
def chi_inverse(i,x):
    Zp,xip=x
    return (Zp/xip,xip) if i==0 else (Zp,xip/Zp)
def quotient(x):
    a0,a1,c0,c1=x
    return (a1/a0,a0*c0,a0*c1)
def cox(i,x,A,D):
    a0,a1,c0,c1=x
    return (a0,A*a1,c0/(A*D),D*c1) if i==0 else (a0,D*a1,c0/(A*D),A*c1)
coxpoint=(a0,a1,c0,c1)
action=lambda x:(t*x[0],t*x[1],x[2]/t,x[3]/t)
print("K88 separate exposed map amendment; independent credit=0")
for i in (0,1):
    check(f"Cox{i}: quotient coefficient map",
          eq(quotient(cox(i,coxpoint,A,D)),L(i,quotient(coxpoint),A,D)))
    check(f"Cox{i}: reciprocal and Cstar action",
          eq(cox(i,cox(i,coxpoint,A,D),1/A,1/D),coxpoint)
          and eq(cox(i,action(coxpoint),A,D),action(cox(i,coxpoint,A,D))))
    check(f"ruling{i}: both inverse compositions",
          eq(ruling_inverse(i,ruling(i,x)),x)
          and eq(ruling(i,ruling_inverse(i,x)),x))
    check(f"ruling{i}: full coefficient square",
          eq(ruling(i,L(i,x,A,D)),Lt(i,ruling(i,x),A,D)))
    check(f"ruling{i}: inverse coefficient square",
          eq(ruling(i,L(i,x,1/A,1/D)),Lt(i,ruling(i,x),1/A,1/D)))
    check(f"ruling{i}: all source products",
          s.cancel(s.prod(ruling(i,x))-s.prod(x))==0
          and s.cancel(s.prod(L(i,x,A,D))-s.prod(x))==0
          and s.cancel(s.prod(Lt(i,x,A,D))-s.prod(x))==0)
    check(f"torus{i}: source and target dictionaries",
          eq(Xi(i,X(i,Z,xi)),(Z,xi))
          and eq(Yi(i,Y(i,Zp,xip)),(Zp,xip))
          and s.cancel(s.prod(X(i,Z,xi))-q)==0
          and s.cancel(s.prod(Y(i,Zp,xip))-q)==0)
    check(f"torus{i}: forward and inverse character",
          eq(ruling(i,X(i,Z,xi)),Y(i,*chi(i,(Z,xi))))
          and eq(chi_inverse(i,chi(i,(Z,xi))),(Z,xi))
          and eq(chi(i,chi_inverse(i,(Zp,xip))),(Zp,xip)))
    check(f"torus{i}: source full multiplier",
          eq(L(i,X(i,Z,xi),A,D),X(i,A*Z,D*xi)))
    cp=chi_inverse(i,(Zp,xip))
    conjugated=chi(i,(A*cp[0],D*cp[1]))
    expected=(A*D*Zp,D*xip) if i==0 else (A*Zp,A*D*xip)
    check(f"torus{i}: target full multiplier",
          eq(conjugated,expected)
          and eq(Lt(i,Y(i,Zp,xip),A,D),Y(i,*conjugated)))
Ah,Dh,AB,DB=s.symbols("Ah Dh AB DB",nonzero=True)
U=s.Matrix([[Ah,AB],[Dh,DB]])
Q=[s.Matrix([[1,-1],[0,1]]),s.Matrix([[1,0],[-1,1]])]
expected=[
 s.Matrix([[Ah*Dh,AB*DB/(Ah*Dh)],[Dh,DB/Dh]]),
 s.Matrix([[Ah/AB,AB],[Ah*Dh/(AB*DB),AB*DB]])]
for i in (0,1):
    P=Q[i];Pi=P.inv()
    transformed=s.Matrix(2,2,lambda r,k:s.prod(U[h,j]**(Pi[r,h]*P[j,k]) for h in range(2) for j in range(2)))
    recovered=s.Matrix(2,2,lambda h,j:s.prod(transformed[r,k]**(P[h,r]*Pi[k,j]) for r in range(2) for k in range(2)))
    check(f"period basis{i}: all four full multipliers and inverse",
          eq(list(transformed),list(expected[i])) and eq(list(recovered),list(U)))
y=s.symbols("y0:4");u=s.symbols("u0:4")
rho=lambda y:(-y[0],y[1],y[2],y[3])
J=lambda point:(point[1],rho(point[0]))
Ji=lambda point:(rho(point[1]),point[0])
check("physical piece map: both typed compositions",Ji(J((y,u)))==(y,u) and J(Ji((u,y)))==(u,y))
check("physical reflection determinant",s.diag(-1,1,1,1).det()==-1)
print("PASS_TOTAL",len(checks))
print("No canonical mutation; no refutation; frozen main source/checker unchanged.")

