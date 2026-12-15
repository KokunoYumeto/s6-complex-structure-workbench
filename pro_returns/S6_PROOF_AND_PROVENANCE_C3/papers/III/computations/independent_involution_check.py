"""Independent exact algebra for the printed 02LY involution proof.

No author helper or saved matrix is imported. Matrices and forms are
transcribed from the independently read receiving proof and its02LX supplier.
This verifies the listed algebra, not the analytic construction or classification.

Program independently implemented by GPT-6 Astra (OpenAI), ChatGPT Pro mode, run S6_PROOF_AND_PROVENANCE_C2,
13 December 2026. Portable input/output adaptation
by GPT-6 Astra (OpenAI), ChatGPT Pro mode, run S6_PROOF_AND_PROVENANCE_C2 in the same model setting and run. The independent
mathematical implementation and assertions are unchanged.
"""
from pathlib import Path
import sympy as s
import itertools,json,datetime,hashlib

import argparse

_parser=argparse.ArgumentParser(description=__doc__)
_parser.add_argument('--paper',type=Path,default=Path(__file__).resolve().parent.parent/'paper.tex',help='Adjacent manuscript by default; the involution program uses explicitly transcribed inputs.')
_parser.add_argument('--receipt',type=Path,help='Optional full JSON receipt; no file is written by default.')
_args=_parser.parse_args()

def _save_receipt(value):
 value['credit']='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
 value['mathematical_implementation_agent']='GPT-6 Astra (OpenAI), ChatGPT Pro mode, run S6_PROOF_AND_PROVENANCE_C2'
 value['portable_adaptation_agent']='GPT-6 Astra (OpenAI), ChatGPT Pro mode, run S6_PROOF_AND_PROVENANCE_C2'
 value['run']='S6_PROOF_AND_PROVENANCE_C2'
 if _args.receipt is not None:
  _args.receipt.write_text(json.dumps(value,indent=2)+'\n')

checks=[]
def ck(name,truth):
 assert truth,name
 checks.append(name)
A=[s.Matrix(a) for a in [
 [[1,0,0,0],[-6,0,-1,0],[-6,1,-1,0],[2,1,0,1]],
 [[1,0,0,0],[0,1,0,0],[-6,-2,1,0],[-3,-1,0,1]],
 [[1,0,0,0],[0,0,1,0],[0,-1,2,0],[0,0,0,1]],
 [[1,0,0,0],[0,1,0,0],[0,-1,1,0],[1,0,0,1]]]]
E=s.eye(4);e=[E[:,i] for i in range(4)]
J=s.Matrix([[0,0,0,6],[0,0,1,0],[0,-1,0,0],[-6,0,0,0]])
form=lambda x,y:(x.T*J*y)[0]
Q=lambda x:(x[1]*x[2]+x[1]+x[2])%2
tau=e[3]/2
ck('four monodromies product identity',A[0]*A[1]*A[2]*A[3]==E)
ck('finite linear monodromy cube identity',A[0]**3==E)
for i,a in enumerate(A):
 ck(f'monodromy{i} preserves xi',a.T*J*a==J)
 ck(f'monodromy{i} fixes e3',a*e[3]==e[3])
 for v in itertools.product(range(2),repeat=4):
  x=s.Matrix(v);ck(f'Q invariant{i}:{v}',Q(a*x)==Q(x))
for u in itertools.product(range(2),repeat=4):
 for v in itertools.product(range(2),repeat=4):
  x=s.Matrix(u);y=s.Matrix(v)
  ck(f'polar:{u}:{v}',(Q(x+y)-Q(x)-Q(y)-form(x,y))%2==0)
for i in range(4):ck(f'halfphase integral pairing{i}',form(tau,e[i])==(-3 if i==0 else 0))
ck('halfphase square semicharacter',Q(e[3])==0)
ck('I2 even normal degree',form(2*e[2]+e[3],-e[1])==2)
ck('elliptic fixed curve degree',form(-e[2],e[0]-3*e[1])==-3)
ck('cusp even normal degree',form(e[3],e[0])==-6)
ck('integral correction sign',Q(-e[2])==1)
ck('elliptic weight parity',(2//2+Q(-e[2]))%2==0)
ck('cusp weight parity',(-6//2)%2==1)

# Derive the vertical-curve degree directly from the six-ray dP6 fan.
rays=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
psi=lambda r,t:s.Rational(r*(r-1),2)-3*t*t
values=[psi(*v) for v in rays]
ck('six support values',values==[0,-3,-2,1,-3,-3])
for i,v in enumerate(rays):
 a=s.Matrix(rays[i-1]);b=s.Matrix(v);c=s.Matrix(rays[(i+1)%6])
 ck(f'hexagon adjacent determinant{i}',s.det(s.Matrix.hstack(b,c))==1)
 ck(f'hexagon self intersection minus one{i}',a+c==b)
# The vertical positive ray has adjacent values0,-2 and value-3.
# For the divisor with these Cartier values, D.D_vertical = 0-2-(-3)=1.
ck('vertical fixed curve degree',values[0]+values[2]-values[1]==1)

# Full graded localization ring: E has exterior degree-one generators u,v;
# C has its degree-two generator a. Work over F2 with exterior multiplication.
def plus(p,q):
 z=dict(p)
 for m,c in q.items():
  z[m]=(z.get(m,0)+c)%2
 return {m:c for m,c in z.items() if c}
def mul(p,q):
 z={}
 for (mask,t),c in p.items():
  for (mask2,t2),d in q.items():
   if mask&mask2:continue
   m=(mask|mask2,t+t2);z[m]=(z.get(m,0)+c*d)%2
 return {m:c for m,c in z.items() if c}
for bu,bv,c in itertools.product(range(2),repeat=3):
 x={(3,0):1}
 if bu:x=plus(x,{(1,1):1})
 if bv:x=plus(x,{(2,1):1})
 if c:x=plus(x,{(0,2):1})
 cube=mul(mul(x,x),x)
 ck(f'localization all mixed terms:{bu}{bv}{c}',cube.get((3,4),0)==c)
 ck(f'no other curve-degree-two term:{bu}{bv}{c}',all(mask!=3 or t==4 for mask,t in cube))

# The corrected order-two Andrus equations and both source counterchecks.
ck('Case2 example first equation',6*4+3==3**3*(6*0+1))
ck('Case2 corrected multiplier',4*3==4*3*1)
ck('Case2 printed omission fails',4*3!=4*1)
ck('Lemma5 printed countercheck cubic orbit excludes zero',{(6*u**3)%18 for u in [1,5]}=={6,12})
result={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'assertions':len(checks),'result':'pass','checks':checks,'six_ray_values':list(map(int,values)),'method':'Independently transcribed matrices and coordinate form; direct support-function intersection; explicit mod-two exterior ring. No writer code or matrices imported.','limits':'The full receiving proof and original-source statements/proofs have separate reading receipts. This algebra does not establish analytic gluing or reprove Andrus surgery classification.'}
_save_receipt(result)
print(json.dumps({'assertions':len(checks),'result':'pass'}))
