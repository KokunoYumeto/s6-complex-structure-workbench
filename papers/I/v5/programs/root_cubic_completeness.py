#!/usr/bin/env python3
"""Independent exact maximal-order, class-number and unit-squareclass checks.

No PARI output, agent certificate module, database or floating arithmetic is
imported.  The six printed candidate fields and generators are the input.
Minkowski and Dirichlet are the named mathematical inputs; the finite steps
below supply their required witnesses.  This is not a check of the local
Selmer matrices or of the complete descent theorem.
"""
from pathlib import Path
from itertools import product
import datetime, hashlib, json
import sympy as S

x, T = S.symbols('x T')
R = S.Rational
DATA = [
 (6, x**3-x*x+x+1, -44, [1,x,x*x-x+1], -x, 1-x, {}, (7,2,5)),
 (7, x**3-2*x-2, -76, [1,x*x-x-1,x], x*x-x-1, x, {2:x}, (3,1,2)),
 (8, x**3-2, -108, [1,x,x*x], x-1, x, {2:x}, (5,3,2)),
 (9, x**3-x*x-x+3, -172, [1,x,x*x-1], 2-x*x, 1-x, {2:x-1,3:x}, (3,0,2)),
 (10, x**3-x*x-3*x+5, -268, [1,x,x*x-2], x+2, 1-x, {2:x-1,3:2-x}, (5,0,2)),
 (11, x**3-x*x+7*x+5, -652,
  [1,x,R(1,2)*x*x-x+R(5,2)], x*x-x-1,
  R(1,2)*x*x-x+R(9,2),
  {2:-R(1,2)*x*x+x-R(9,2),3:-R(1,2)*x*x+x-R(7,2),5:-x,7:-R(1,2)*x*x+x+R(1,2)},
  (3,1,2)),
]

def main():
 out=[]
 for row,f,D,basis,u,pi,small,witness in DATA:
  basis=list(map(S.sympify,basis))
  B=S.Matrix([[b.expand().coeff(x,j) for b in basis] for j in range(3)])
  Bi=B.inv()
  def red(a): return S.rem(S.sympify(a),f,x).expand()
  def co(a):
   z=red(a)
   return Bi*S.Matrix([z.coeff(x,j) for j in range(3)])
  def mat(a): return S.Matrix.hstack(*[co(a*b) for b in basis])
  def norm(a): return mat(a).det()
  assert S.Poly(f,x).is_irreducible
  assert all(t.q==1 for a in basis for b in basis for t in co(a*b))
  trace=S.Matrix([[mat(a*b).trace() for b in basis] for a in basis])
  assert trace.det()==D
  maximal=[]
  for p,e in S.factorint(abs(D)).items():
   if e<2: continue
   integral=[]
   tested=0
   for c in product(range(p),repeat=3):
    if not any(c):continue
    tested+=1
    a=sum(z*b for z,b in zip(c,basis))/p
    cp=mat(a).charpoly(T).all_coeffs()
    if all(v.q==1 for v in cp):integral.append(c)
   assert not integral,(row,p,integral)
   maximal.append({'prime':int(p),'nonzero_cosets_tested':tested,'integral_cosets':integral})
  # With pi > 157/50, the cubic Minkowski bound is strictly below
  # (400/1413)*sqrt(abs(D)); determine its integer part without a float.
  m2=R(400**2*abs(D),1413**2)
  floor=0
  while (floor+1)**2<=m2:floor+=1
  assert m2 < (floor+1)**2
  assert abs(norm(pi))==2
  ratio=red(pi**3/2)
  assert all(z.q==1 for z in co(ratio)) and abs(norm(ratio))==1
  prime_ideals=[]
  for p in S.primerange(2,floor+1):
   if p==2:
    # (2)=(pi)^3, since pi^3/2 is an integral unit and N(pi)=2.
    assert p in small and abs(norm(small[p]))==p
    prime_ideals.append({'p':2,'residue_degree':1,'ramification_degree':3,'generator':str(small[p]),'norm':int(norm(small[p]))})
    continue
   assert S.discriminant(f,x)%p != 0
   factors=S.factor_list(f,modulus=p)[1]
   for factor,e in factors:
    degree=S.degree(factor,x)
    if p**degree>floor:continue
    assert degree==1 and e==1
    assert p in small and abs(norm(small[p]))==p
    root=(-int(factor.coeff(x,0))*pow(int(factor.coeff(x,1)),-1,p))%p
    val=small[p].subs(x,root)
    assert int(val.p)*pow(int(val.q),-1,p)%p==0
    assert all(v.q==1 for v in co(small[p]))
    prime_ideals.append({'p':int(p),'residue_degree':int(degree),'ramification_degree':int(e),'residue_root':root,'generator':str(small[p]),'norm':int(norm(small[p]))})
  # Degree-one prime witnesses establish nonsquareness independently of
  # the dyadic Selmer calculations. A square unit has square residue.
  p,r,v=witness
  assert norm(u)==1
  assert all(z.q==1 for z in co(u))
  assert int(f.subs(x,r))%p==0 and S.discriminant(f,x)%p != 0
  assert int(u.subs(x,r))%p==v and pow(v,(p-1)//2,p)==p-1
  out.append({'row':row,'polynomial':str(f),'integral_basis':list(map(str,basis)),
    'discriminant':D,'maximal_order_checks':maximal,
    'minkowski_upper_bound_squared':str(m2),'maximum_possible_ideal_norm':floor,
    'prime_ideals_within_bound':prime_ideals,'uniformizer_above_2':str(pi),
    'pi_cubed_over_2_integral_unit':str(ratio),
    'norm_one_unit':str(u),'unit_nonsquare_witness':{'p':p,'root':r,'residue':v,'euler_power':p-1},
    'conclusions':['maximal order','class number one','unit generates norm-one units modulo squares']})
 result={'identity':'GPT-6 Astra (OpenAI), ChatGPT Pro mode',
  'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
  'scope':'Independent exact completeness checks for six cubic squareclass inputs; descent theorem and local image matrices are separate obligations.',
  'reasoning':'The negative discriminant gives signature (1,1). Roots of unity are plus/minus one. Dirichlet makes the norm-one unit group infinite cyclic; a nonsquare unit has odd exponent and generates its quotient by squares. Maximality is checked by every possible integral coset in (1/p)O/O. Every prime ideal within the Minkowski bound is principal, so every ideal class is principal.',
  'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'rows':out,'all_pass':True}
 Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
 print(json.dumps({'all_pass':True,'rows':len(out),'maximal_order_cosets':sum(t['nonzero_cosets_tested'] for r in out for t in r['maximal_order_checks']),'norm_bounds':[r['maximum_possible_ideal_norm'] for r in out],'prime_ideals_checked':sum(len(r['prime_ideals_within_bound']) for r in out)},indent=2))

if __name__=='__main__':main()
