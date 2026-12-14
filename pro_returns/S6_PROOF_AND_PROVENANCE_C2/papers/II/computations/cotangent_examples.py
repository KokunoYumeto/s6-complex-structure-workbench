#!/usr/bin/env python3
"""Exact corroborations for the printed 01AK and 01BL/01BM arguments."""
from pathlib import Path
import datetime, hashlib, json
import sympy as s

x,y,z,t,u,q=s.symbols('x y z t u q')
g=s.Matrix([y*y-x*z,y*z*z-x**4,z**3-x**3*y])
F=4*x**7-15*x**3*y*z**2+10*x*x*y**3*z-3*x*y**5+4*z**5
curve={x:t**5,y:t**6,z:t**7}
rhs=s.Matrix([(17*x*y*z-3*y**3)*g[0]-28*x*x*g[1],
              -15*x*g[0]**2,10*x*x*y*g[0]+20*z*g[2]])
grad=s.Matrix([s.diff(F,v) for v in (x,y,z)])
assert (grad-rhs).applyfunc(s.expand)==s.zeros(3,1)
assert s.expand(5*x*grad[0]+6*y*grad[1]+7*z*grad[2]-35*F)==0
hess=s.hessian(F,(x,y,z)).subs(curve)
w=s.Matrix([7*t*t,0,-5])
assert (hess-2*t**21*w*w.T).applyfunc(s.expand)==s.zeros(3)
assert s.diff(F,y,3).subs(curve)/6==-20*t**17
jac=g.jacobian((x,y,z)).subs(curve)
a=jac.row(0); b=jac.row(1)+2*t**8*a
assert (jac.row(2)+3*t**9*a-t*b).applyfunc(s.expand)==s.zeros(1,3)
v=5*t**8*a-2*b
assert (hess/2-t**(-5)*v.T*v).applyfunc(s.expand)==s.zeros(3)
assert a[1]*t**(-6)==2 and b[1]*t**(-6)==5*t**8
assert s.diff(F,y,3).subs(curve)/6*t**(-18)==-20/t
minors=[]
for i in range(3):
 for j in range(i+1,3):
  for k in range(3):
   for l in range(k+1,3):
    p=s.expand(jac.extract([i,j],[k,l]).det())
    if p: minors.append((str(p),min(m[0][0] for m in s.Poly(p,t).terms())))
assert min(v for _,v in minors)==19
weights=[]
for i,A in enumerate([12,20,21]):
 for j,B in enumerate([12,20,21][i:],i):
  need=35-A-B
  for a0 in range(8):
   for b0 in range(6):
    for c0 in range(6):
     if 5*a0+6*b0+7*c0==need:weights.append([i+1,j+1,a0,b0,c0])
assert weights==[[1,1,1,1,0]]
semigroup={5*a0+6*b0+7*c0 for a0 in range(10) for b0 in range(10) for c0 in range(10)}
gaps=[n for n in range(15) if n not in semigroup]
assert gaps==[1,2,3,4,8,9] and all(n in semigroup for n in range(10,15))
D=31*t**12+12*t**8+12*t**4+4
assert s.gcd(D,s.diff(D,t))==1 and s.gcd(D,t**4+1)==1
p=31*u**3+12*u*u+12*u+4
lam=(q-1)/(q+1)
num=s.factor(s.together(lam*lam+10*lam+1))
assert s.rem(s.fraction(num)[0],3*q*q-2,q)==0
result={
 "recorded_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
 "reader":"GPT-6 Astra (OpenAI), ChatGPT Pro mode",
 "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 "sympy_version":s.__version__,
 "01AK":{"gradient_identities":True,"weighted_Euler":True,"Hessian_and_cubic":True,
          "normalized_conormal_and_radical":True,"minors":minors,"minimum_minor_valuation":19,
          "weight35_square_terms":weights,"semigroup_gaps":gaps,
          "conductor_proof":"10 through14 occur; adding5 gives every later integer;9 is a gap"},
 "01BL_01BM":{"squarefree_discriminant":True,"nonzero_c4_at_roots":True,
               "cubic_discriminant":str(s.discriminant(p,u)),"gluing_identity":str(num)},
 "scope":"Exact corroborations of the printed finite formulas. This does not certify the imported splitting lemma, duality, Grauert theorem or whole-paper argument."
}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
