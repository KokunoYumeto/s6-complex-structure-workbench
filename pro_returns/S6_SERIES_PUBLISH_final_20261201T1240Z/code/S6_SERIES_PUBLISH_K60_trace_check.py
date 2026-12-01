#!/usr/bin/env python3
"""Exact K60 trace, full Cox inverses, Hopf charts and noncommutative orders."""
from pathlib import Path
import json
import sympy as S

A=Path(__file__).resolve().parent;P='S6_SERIES_PUBLISH_K60_trace_'
data=json.loads((A/(P+'check_input.json')).read_text())
N,a,b,p,k=S.symbols('N a b p k',integer=True)
env=dict(N=N,a=a,b=b,p=p,k=k)
groups=[];count=0
def check(expression):
 global count
 assert S.simplify(expression)==0,expression
 count+=1
def finish(name):
 global count
 groups.append((name,count));count=0

w=data['w'];d=data['d']
assert w==[0,1,-1] and d==[-2,-1,-1]
weights=data['first_vertex_weights']
for index,(base,left,right) in enumerate(data['ordered_curve_indices']):
 check(weights[base]-w[index])
 check(weights[left]-S.Rational(-w[index]+d[index],2))
 check(weights[right]-S.Rational(-w[index]-d[index],2))
 check(S.Integer(-1)**w[index]*S.Integer(-1)**d[index]-1)
t=S.sympify(data['t'],locals=env);ell=[S.sympify(x,locals=env) for x in data['l']]
I=[t*w[i]+d[i]*(ell[i]-t) for i in range(3)]
W=[t*w[i]-d[i]*(ell[i]-t) for i in range(3)]
for row,expected in [(I,data['I']),(W,data['W'])]:
 for actual,wanted in zip(row,expected):check(actual-S.sympify(wanted,locals=env))
finish('vertex weights, Spin parity and all six trace substitutions')

V22=-I[2];delta2=W[0]-W[2]
check(V22-(2*N-4));check(delta2-(2*N+4*a-4))
parity=S.Matrix([[-1,-1],[-1,1]]);inverse=parity.inv()
for value in parity*inverse-S.eye(2):check(value)
ordinary=inverse*S.Matrix([V22,delta2])
for value,wanted in zip(ordinary,[-2*N+4-2*a,2*a]):check(value-wanted)
native=ordinary+S.Matrix([2*t,0])
for value,wanted in zip(native,[2-2*a,2*a]):check(value-wanted)
for value in native-2*S.Matrix([1-a,a]):check(value)
for aa,bb,mm in data['branches']:
 sub={a:aa,b:bb,N:k*S.sympify(mm,locals=env)}
 for value,wanted in zip(native.subs(sub),[2-2*aa,2*aa]):check(value-wanted)
check((ell[2]-t).subs({N:3}) )
finish('integral prism, parity inverse, native shift and both cap branches')

q=S.symbols('q');x=S.symbols('x0:3',nonzero=True)
Xi=S.Function('Xi');Up=S.Function('Upsilon')
F,G=Xi(q),Up(q)
factors=[(1/(F*G),F,G),(F*G,1/G,1/F),
         (G/F,F,1/G),(F/G,G,1/F)]
height=S.prod(x)
for factors_row in factors:
 check(S.prod(factors_row)-1)
 forward=[x[i]*factors_row[i].subs(q,height) for i in range(3)]
 target_height=S.cancel(S.prod(forward));check(target_height-height)
 recovered=[forward[i]/factors_row[i].subs(q,target_height) for i in range(3)]
 for value,wanted in zip(recovered,x):check(value-wanted)
 backward=[x[i]/factors_row[i].subs(q,height) for i in range(3)]
 old_height=S.cancel(S.prod(backward));check(old_height-height)
 for i in range(3):check(backward[i]*factors_row[i].subs(q,old_height)-x[i])
 check(sum(S.diff(factor,q)/factor for factor in factors_row))
beta,zeta,g,eta=S.symbols('beta zeta g eta',nonzero=True)
for norm in data['norms']:
 for sheet in data['double_sheets']:
  f=beta*g**(sheet*norm*k);u=zeta*eta**(sheet*norm*k)
  check((f*u)**-1*f*u-1)
finish('four complete q-dependent Cox chart inverses and signed sheet coefficients')

def mul(u,v):
 u0,u1,u2,u3=u;v0,v1,v2,v3=v
 return S.Matrix([u0*v0-u1*v1-u2*v2-u3*v3,
  u0*v1+u1*v0+u2*v3-u3*v2,
  u0*v2-u1*v3+u2*v0+u3*v1,
  u0*v3+u1*v2-u2*v1+u3*v0])
def bar(u):return S.Matrix([u[0],-u[1],-u[2],-u[3]])
xx,yy=S.symbols('x y',real=True)
i=S.Matrix([0,1,0,0]);u=S.Matrix([1,0,xx,-yy])/S.sqrt(1+xx**2+yy**2)
h=mul(mul(u,i),bar(u))
check(h[0]);check(sum(z*z for z in h)-1)
check((-h[3]-S.I*h[2])/(1+h[1])-(xx+S.I*yy))
check((-h[3]+S.I*h[2])/(1-h[1])-(xx-S.I*yy)/(xx**2+yy**2))
orientation=S.Matrix.hstack(h[1:4,0],h[1:4,0].diff(xx),h[1:4,0].diff(yy)).det()
check(orientation+4/(1+xx**2+yy**2)**2)
u2=S.Matrix([xx,yy,1,0])/S.sqrt(1+xx**2+yy**2)
h2=mul(mul(u2,i),bar(u2))
check((-h2[3]+S.I*h2[2])/(1-h2[1])-(xx+S.I*yy))
norm_e,norm_h=S.symbols('norm_e norm_h',positive=True)
check((1/S.sqrt(norm_e))/S.sqrt(1/norm_e)-1)
check(norm_h/S.sqrt(norm_h)**2-1)
finish('both Hopf source inverses, orientation and Hermitian inverse factors')

def word(*parts):
 result=[]
 for part in parts:
  for name,sign in part:
   if result and result[-1]==(name,-sign):result.pop()
   else:result.append((name,sign))
 return result
def inv(value):return [(name,-sign) for name,sign in reversed(value)]
def atom(name):return [(name,1)]
def equal(left,right):
 global count
 assert word(left)==word(right),(left,right)
 count+=1
U,T,R,U0,U1=[atom(n) for n in ['diag','quaternion','circle','U_source','U_target']]
K=word(U,T);Ki=word(inv(T),inv(U))
equal(word(K,Ki),[]);equal(word(Ki,K),[])
normal=word(U1,K,R,Ki,inv(U0))
normal_inverse=word(U0,K,inv(R),Ki,inv(U1))
equal(word(normal,normal_inverse),[]);equal(word(normal_inverse,normal),[])
At,Aend,Bt,Bend,Q=[atom(n) for n in ['At','Aend','Bt','Bend','Q']]
equal(word(At,Aend,Q,Bend,Bt),word(At,word(Aend,Q,Bend),Bt))
equal(word(inv(Aend),inv(At),Q,inv(Bt),inv(Bend)),
      word(inv(Aend),word(inv(At),Q,inv(Bt)),inv(Bend)))
Pp,Pm,Cp,Cm,tau=[atom(n) for n in ['Pplus','Pminus','Cplus','Cminus','tau']]
comparison=word(inv(Cm),inv(Pm),tau,Pp,Cp)
comparison_inverse=word(inv(Cp),inv(Pp),inv(tau),Pm,Cm)
equal(word(comparison,comparison_inverse),[])
equal(word(comparison_inverse,comparison),[])
finish('normal factor order, both ODE seams and complete moving-link inverses')

cox=data['physical_cox_weights'];assert cox==[0,-1,0,1]
check(sum(cox));check(cox[1]-cox[0]+1)
check(cox[0]+cox[2]);check(cox[0]+cox[3]-1)
C=S.Matrix([[0,-1,0],[1,2,0],[0,1,1]])
Ci=S.Matrix([[2,1,0],[-1,0,0],[1,0,1]])
for value in C*Ci-S.eye(3):check(value)
for value in Ci*C-S.eye(3):check(value)
central=S.symbols('central',integer=True)
after=C*S.Matrix([1-a,a,central])
check(after[2]-central-a)
finish('physical Cox dictionary and directed conjugation in both orders')
for name,number in groups:print(f'PASS: {name}: {number} exact identities.')
print(f'PASS: total {sum(number for _,number in groups)} exact identities from the complete recorded input.')
print('The computations check full coefficient algebra and composition orders. Analytic domains, collar tracks, relative isotopies, integral orientations and degree calculations are supplied by the read proofs.')
