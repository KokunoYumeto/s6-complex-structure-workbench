#!/usr/bin/env python3
"""Bounded exact check of the four-point period comparison, not a proof of gluing."""
from pathlib import Path
import sympy as s
import hashlib,json,datetime
T=[s.Matrix(a) for a in [
 [[1,0,-2,-1],[0,0,-1,0],[0,1,0,-1],[0,0,0,1]],
 [[1,0,2,2],[0,1,1,1],[0,0,1,0],[0,0,0,1]],
 [[1,0,0,0],[0,1,0,0],[0,-1,1,0],[0,0,0,1]],
 [[1,0,0,-1],[0,1,1,0],[0,0,1,0],[0,0,0,1]]]]
I=s.eye(4);H=[x.inv().T for x in T]
assert T[0]*T[1]*T[2]*T[3]==I and T[0]**4==I
assert all((x-I)**2==s.zeros(4) for x in T[1:])
cvars=s.symbols('c0:16');C=s.Matrix(4,4,cvars)
sol=s.linsolve([v for h in H for v in C*h-h*C],cvars)
assert sol==s.FiniteSet((cvars[15],0,0,0,0,cvars[15],0,0,0,0,cvars[15],0,cvars[12],0,0,cvars[15]))
N=sum((H[0]**k for k in range(4)),s.zeros(4))
assert N==s.Matrix([[4,0,0,0],[-4,0,0,0],[-4,0,0,0],[0,2,-2,4]])
tau,z,beta,c,h=s.symbols('tau z beta c h')
Pi=lambda a,b,d:s.Matrix([[2*b,a,1,0],[d+c,b,0,1]])
P=Pi(tau,z,beta)
triples=[(-1/tau,(z-1)/tau,beta-1-2*(z-1)**2/tau),
         (tau+1,z+1,beta+2),
         (tau/(1-tau),z/(1-tau),beta+2*z*z/(1-tau)),
         (tau+1,z,beta-1)]
G=[s.Matrix([[1/tau,0],[(1-z)/tau,1]]),s.eye(2),
   s.Matrix([[1/(1-tau),0],[z/(1-tau),1]]),s.eye(2)]
for triple,hom,frame in zip(triples,H,G):
 assert all(s.simplify(x)==0 for x in Pi(*triple)*hom-frame*P)
e=[I[:,j] for j in range(4)]
b=-h*(e[1]+e[2])/4;L=-h*e[1]/2
assert (I-H[0])*b-h*e[3]/4-L==s.zeros(4,1)
L1=s.zeros(4,1);L2=h*e[1]/2;L3=-h*e[2]/2
assert L+H[0]*L1+H[0]*H[1]*L2+H[0]*H[1]*H[2]*L3==s.zeros(4,1)
E=s.zeros(4);E[3,0]=1
assert P.subs(c,c+h)*(I-h*E)==P
out={'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
     'status':'pass','sympy':s.__version__,
     'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
     'checks':['ordered monodromy product','fourth power and nilpotence',
       'all rational centralizer equations','integral norm matrix',
       'four symbolic period covariance identities','root translation identity',
       'sphere relation for collar defects','even-shift period identity'],
     'limit':'Finite algebra only. Analytic extension, properness, and cohomological gluing were read in the manuscript and retain their separate proof/source obligations.'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
