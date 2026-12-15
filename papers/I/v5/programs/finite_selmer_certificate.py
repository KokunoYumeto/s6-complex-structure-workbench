#!/usr/bin/env python3
"""Independent exact candidate and finite local-square certificate builder.

Input discovery data: certified small cubic fields and principal prime generators.
The script does not invoke ellrank/ell2cover. Mathematical completeness of the
unit/class/S-supported input is proved in IA29 and independently checked in
root_cubic_completeness.py/json; the printed proof carries the theory.
"""
from pathlib import Path
from itertools import product
import sympy as S
from sympy.matrices.normalforms import hermite_normal_form
from fractions import Fraction
import json,math,datetime,hashlib
x=S.Symbol('x');HERE=Path(__file__).resolve().parent
models={6:(-3234,72630),7:(-38,90),8:(-1920270,1024288020),9:(-379260,89898842),10:(-347045930,2488447882842),11:(-75065352465446420,7916029533155605844266842)}
point_witnesses={6:[(0,-270,7,'-3*x**2+4*x-3')],7:[(0,-10,3,'-x**2')],8:[(0,-32005,6,'-5*x**2-8'),(22218,3305456,5,'-87*x**2-70*x-68')],9:[(0,-9482,14,'-x**2-3')],10:[(0,-1577482,15,'-13*x**2+36*x-33')],11:[(0,-2813543945482,63,'-787*x**2+1277*x-6296')]}
def expr(s):return S.sympify(s.replace('^','**'),locals={'x':x})
def vp(n,p):
 if not n:return 999
 k=0
 while n%p==0:n//=p;k+=1
 return k
class Cubic:
 def __init__(self,row):
  self.row=row;self.f=row['f'];self.basis=row['basis'];self.B=S.Matrix.hstack(*[S.Matrix([b.coeff(x,i) for i in range(3)]) for b in self.basis]);self.Bi=self.B.inv()
 def red(self,a):return S.Poly(a,x).rem(S.Poly(self.f,x)).as_expr().expand()
 def coords(self,a):
  a=self.red(a);return self.Bi*S.Matrix([a.coeff(x,i) for i in range(3)])
 def fromcoords(self,v):return sum(a*b for a,b in zip(v,self.basis))
 def mul(self,a,b):return self.red(a*b)
 def matrix(self,a):return S.Matrix.hstack(*[self.coords(self.mul(a,b)) for b in self.basis])
 def norm(self,a):return self.matrix(a).det()
 def inv(self,a):return S.invert(a,self.f,x).expand()
 def power(self,a,n):
  if n<0:return self.power(self.inv(a),-n)
  r=S.Integer(1)
  while n:
   if n&1:r=self.mul(r,a)
   a=self.mul(a,a);n//=2
  return r
class Quotient:
 def __init__(self,K,a):
  self.K=K;M=K.matrix(a);assert all(t.q==1 for t in M);self.H=hermite_normal_form(M.applyfunc(S.Integer));self.diag=[int(self.H[i,i]) for i in range(3)]
 def reduce(self,v):
  v=list(map(int,v))
  for i in range(2,-1,-1):
   q=v[i]//int(self.H[i,i])
   for j in range(3):v[j]-=q*int(self.H[j,i])
  return tuple(v)
 def element(self,a):return self.reduce(self.K.coords(a))
 def mul(self,u,v):return self.element(self.K.mul(self.K.fromcoords(u),self.K.fromcoords(v)))
 def reps(self):return product(*[range(n) for n in self.diag])
def parse():
 rows=[];r=None
 for line in (HERE/'cubic_squareclasses_raw.log').read_text().splitlines():
  if line.startswith('ROW '):r={'row':int(line[4:]),'primegens':[]};rows.append(r)
  elif line.startswith('POL '):r['f']=expr(line[4:])
  elif line.startswith('DISC '):r['disc']=int(line[5:])
  elif line.startswith('BASIS '):r['basis']=expr(line[6:])
  elif line.startswith('UNIT '):r['unit']=expr(line[5:])
  elif line.startswith('THETA '):r['theta']=expr(line[6:])
  elif line.startswith('BAD '):r['bad']=expr(line[4:])
  elif line.startswith('PRIMEGEN '):r['primegens'].append(expr(line[9:]))
 return rows

def dot(a,b):return (a&b).bit_count()%2
def independent(vectors):
 basis={}
 for v in vectors:
  w=v
  while w:
   k=w.bit_length()-1
   if k in basis:w^=basis[k]
   else:basis[k]=w;break
 return sorted(basis.values())
def annihilator(allowed,d):return independent([v for v in range(1,2**d) if all(dot(v,w)==0 for w in allowed)])
def local_odd(K,a,p,precision=8):
 f=K.f;cs=[int(f.coeff(x,j)) for j in range(4)]
 roots=[r for r in range(p) if sum(cs[j]*pow(r,j,p) for j in range(4))%p==0]
 assert len(roots)==1,(K.row['row'],p,roots)
 r=roots[0];m=p
 for j in range(1,precision):
  m*=p;fr=sum(cs[k]*r**k for k in range(4));df=sum(k*cs[k]*r**(k-1) for k in range(1,4));r=(r-fr*pow(df,-1,m))%m
 coeff=[int(a.coeff(x,j).p)*pow(int(a.coeff(x,j).q),-1,m)%m for j in range(3)]
 v=sum(coeff[j]*pow(r,j,m) for j in range(3))%m;vl=vp(v,p);assert vl<precision
 cl=0 if pow((v//p**vl)%p,(p-1)//2,p)==1 else 1
 B=(cs[2]+r)%m;C=(cs[1]+cs[2]*r+r*r)%m
 u=(coeff[0]-coeff[2]*C)%m;v=(coeff[1]-coeff[2]*B)%m;vq=min(vp(u,p),vp(v,p));assert vq<precision
 u=u//p**vq%p;v=v//p**vq%p
 def mul(z,w):return ((z[0]*w[0]-C*z[1]*w[1])%p,(z[0]*w[1]+z[1]*w[0]-B*z[1]*w[1])%p)
 e=(p*p-1)//2;z=(1,0);base=(u,v)
 while e:
  if e&1:z=mul(z,base)
  base=mul(base,base);e//=2
 assert z in [(1,0),(p-1,0)],(p,z)
 return (vl%2,cl,vq%2,int(z==(p-1,0)))

def main():
 result=[]
 for row in parse():
  K=Cubic(row);i=row['row'];a,b=models[i];theta=row['theta'];assert K.red(theta**3+16*a*theta+64*b+16)==0
  assert K.norm(row['unit'])==1
  Hcols=[];gs=[row['unit']];gdesc=['unit']
  for p in row['bad']:
   odd=[]
   for q,e,f,g,N in row['primegens']:
    if q!=p:continue
    assert K.norm(g)==N==p**f
    assert all(v.q==1 for v in K.coords(g))
    if f%2:odd.append(g)
    else:gs.append(g);gdesc.append('norm-even prime '+str(p))
   for g in odd[1:]:gs.append(K.mul(odd[0],g));gdesc.append('paired odd-degree primes '+str(p))
  pi=next(g for p,e,f,g,N in row['primegens'] if p==2)
  ring=Quotient(K,K.power(pi,7));residue=Quotient(K,pi);assert math.prod(ring.diag)==128
  units=[v for v in ring.reps() if residue.reduce(v)!=(0,0,0)]
  squares=set(ring.mul(v,v) for v in units);assert len(units)==64 and len(squares)==4
  # E(Q2)/2E(Q2) has order two (no rational 2-torsion over Q2).
  # Find one nontrivial point-image using only the elementary Q2 square test.
  witness=None
  for X in range(1000):
   F=X**3+16*a*X+64*b+16
   if not F:continue
   v=vp(F,2)
   if v%2 or (F//2**v)%8!=1:continue
   delta=K.mul(X-theta,K.power(pi,-v));co=K.coords(delta)
   assert all(t.q==1 for t in co)
   d=ring.element(delta)
   if d not in squares:witness={'X':X,'F':F,'v2F':v,'unit_mod8':(F//2**v)%8,'delta':str(delta),'delta_coords':list(map(int,co)),'residue':d};break
  assert witness,i
  allowed=squares|{ring.mul(witness['residue'],s) for s in squares};assert len(allowed)==8
  candidates=[]
  for mask in range(2**len(gs)):
   alpha=S.Integer(1)
   for j,g in enumerate(gs):
    if mask>>j&1:alpha=K.mul(alpha,g)
   norm=int(K.norm(alpha));assert math.isqrt(norm)**2==norm
   c=K.coords(alpha);assert all(t.q==1 for t in c)
   candidates.append({'mask':mask,'alpha':str(alpha),'coords':list(map(int,c)),'norm':norm,'at2':ring.element(alpha),'passes2':ring.element(alpha) in allowed})
  odd=[];passing={r['mask'] for r in candidates if r['passes2']}
  constraints2=annihilator(passing,len(gs));all_constraints=list(constraints2)
  for p0 in row['bad']:
   p0=int(p0)
   if p0==2 or row['disc']%p0==0:continue
   fac=S.factor_list(row['f'],modulus=p0)[1]
   if sorted(S.degree(g,x) for g,e in fac)==[3]:continue
   assert sorted(S.degree(g,x) for g,e in fac)==[1,2]
   image=local_odd(K,-theta,p0);assert image!=(0,0,0,0)
   genimages=[local_odd(K,g,p0) for g in gs]
   allowed_masks=[]
   for c in candidates:
    v=tuple(sum(genimages[j][k] for j in range(len(gs)) if c['mask']>>j&1)%2 for k in range(4))
    actual=local_odd(K,expr(c['alpha']),p0);assert actual==v
    if v in [(0,0,0,0),image]:allowed_masks.append(c['mask'])
   eq=annihilator(allowed_masks,len(gs));all_constraints+=eq;passing&=set(allowed_masks)
   odd.append({'prime':p0,'known_point_X':0,'point_local_image':image,'basis_local_images':genimages,'annihilator_masks':eq})
  expected=4 if i==8 else 2
  assert len(passing)==expected,(i,passing)
  lower=[]
  for xx,yy,mask,beta in point_witnesses[i]:
   assert yy*yy+yy==xx**3+a*xx+b
   alpha=expr(next(c['alpha'] for c in candidates if c['mask']==mask))
   assert K.red(4*xx-theta-K.mul(alpha,K.power(expr(beta),2)))==0
   assert mask in passing
   lower.append({'original_point':[xx,yy],'X':4*xx,'mask':mask,'beta':beta,'exact_identity_verified':True})
  assert 2**len(independent([w['mask'] for w in lower]))==expected
  rr={'row':i,'field_polynomial':str(row['f']),'field_discriminant':row['disc'],'integral_basis':list(map(str,row['basis'])),'theta':str(theta),'unit':str(row['unit']),'bad_rational_primes':list(map(int,row['bad'])),'norm_square_basis':list(map(str,gs)),'basis_description':gdesc,'pi2':str(pi),'pi7_hermite':[[int(h) for h in row] for row in ring.H.tolist()],'unit_squares_mod_pi7':sorted(squares),'local2_generator':witness,'passes2':[r['mask'] for r in candidates if r['passes2']],'constraints2':constraints2,'odd_local_tests':odd,'all_independent_constraints':independent(all_constraints),'final_passes':sorted(passing),'upper_rank_bound':int(math.log2(len(passing))),'candidates':candidates}
  rr['lower_bound_witnesses']=lower
  result.append(rr);print(json.dumps({k:v for k,v in rr.items() if k not in ['candidates']},indent=2),flush=True)
 out={'identity':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source_sha256':hashlib.sha256((HERE.parents[2]/'papers/I/paper.tex').read_bytes()).hexdigest(),'scope':'Independent exact finite local square tests and lower-bound point square identities for all six algebraic ranks. Complete theory and finite arithmetic rules are printed in IA29. Class/order/unit completeness independently checked in root_cubic_completeness.py/json. Does not close analytic ranks or rank-two integral-basis saturation.','rows':result}
 (HERE/'finite_selmer_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
