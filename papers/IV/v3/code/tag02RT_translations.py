"""Two translations on the generic cubic and the inverse line maps.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
import json
from pathlib import Path
import sympy as S
t,x=S.symbols('t x');lam,c=S.symbols('lambda c', nonzero=True)
def field(A,B):
 cubic=x**3+A*x+B
 class E:
  def __init__(self,a,b=0):self.a=S.cancel(a);self.b=S.cancel(b)
  def __add__(u,v):
   if not isinstance(v,E):v=E(v)
   return E(u.a+v.a,u.b+v.b)
  __radd__=__add__
  def __neg__(u):return E(-u.a,-u.b)
  def __sub__(u,v):return u+-v
  def __rsub__(u,v):return -u+v
  def __mul__(u,v):
   if not isinstance(v,E):v=E(v)
   return E(u.a*v.a+u.b*v.b*cubic,u.a*v.b+u.b*v.a)
  __rmul__=__mul__
  def inv(u):
   d=S.cancel(u.a**2-u.b**2*cubic)
   return E(u.a/d,-u.b/d)
  def __truediv__(u,v):
   if not isinstance(v,E):v=E(v)
   return u*v.inv()
  def __pow__(u,n):
   if n<0:return u.inv()**(-n)
   r=E(1)
   for _ in range(n):r=r*u
   return r
  def zero(u):return u.a==0 and u.b==0
 def add(P,Q):
  X,Y=P;U,V=Q;m=(Y-V)/(X-U);X1=m*m-X-U
  return X1,-Y+m*(X-X1)
 return E,add

results=[]
for name,A,B,P in [('Viaclovsky',t,1,(0,1)),('Liu-Rollenske',S.Rational(27,4)*t**3*(1-t),S.Rational(27,4)*t**5*(1-t),(-t**2,S.I*t**3))]:
 E,add=field(A,B);px,py=map(S.sympify,P)
 assert S.cancel(py**2-px**3-A*px-B)==0
 slope=S.cancel((3*px**2+A)/(2*py));qx=S.cancel(slope**2-2*px);qy=S.cancel(-py+slope*(px-qx))
 assert S.cancel(qy**2-qx**3-A*qx-B)==0
 generic=(E(x),E(0,1));Q=(E(qx),E(qy));minusQ=(E(qx),E(-qy))
 minus=add(generic,minusQ);plus=add(generic,Q)
 for first,second in [(minus,Q),(plus,minusQ)]:
  back=add(first,second)
  assert (back[0]-generic[0]).zero() and (back[1]-generic[1]).zero()
 for point in [minus,plus]:
  assert (point[1]**2-point[0]**3-A*point[0]-B).zero()
 # eta_D represents Hom(t_{2P}^*M,M); the local source index is p+2P.
 # At input p, phi must consequently be evaluated at p-2P.
 # g is the tangent quotient with horizontal divisor D.
 def g(point):return (point[1]-py-slope*(point[0]-px))/(point[0]-px)
 base_factor=t-c if name=='Viaclovsky' else S.Integer(1)
 forward=E(lam*base_factor)/g(minus)
 inverse_at_target=g(minus)/E(lam*base_factor)
 assert (forward*inverse_at_target-E(1)).zero()
 inverse=g(generic)/E(lam*base_factor)
 forward_after_inverse=E(lam*base_factor)/g(generic)
 assert (inverse*forward_after_inverse-E(1)).zero()
 results.append({'source':name,'P':list(map(str,P)),'two_P':[str(qx),str(qy)],
  'tangent_slope':str(slope),'generic_curve_preserved_both_directions':True,
  'translations_plus_twoP_and_minus_twoP_are_exact_inverses':True,
  'Hom_fibre_at_p':'M_(p+2P) -> M_p',
  'suspension':'(p,z) -> (p-2P, lambda*a(p-2P)*z)',
  'inverse':'(p,z) -> (p+2P, z/(lambda*a(p)))',
  'meromorphic_Hom_coefficient':'a(p) = ('+str(base_factor)+')/g(p)',
  'g':'(y-y(P)-tangent_slope*(x-x(P)))/(x-x(P))',
  'line_coefficients_compose_to_one':True})
assert 4*3 == 4*2+4 == 12
assert S.Rational(12,12)==1 and -S.Rational(2,3)*12==-8
assert 4*S.Rational(1,2)==2 and -2*S.Rational(12,12)==-2
out={'scope':'Translation sign and reciprocal line coefficient over the generic point.',
 'results':results,'horizontal_divisor_of_g':'P + (-2P) - (-P) - O = (P-O)-t_(2P)^*(P-O)',
 'physical_page_values_retained':{'degree':4,'Euler':12,'chi':1,'signature':-8,'height_P':2,'line_square':-2}}
result_root = Path(__file__).resolve().parents[1] / 'results'
result_root.mkdir(parents=True, exist_ok=True)
path=(result_root / 'tag02RT_translations.json');path.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
