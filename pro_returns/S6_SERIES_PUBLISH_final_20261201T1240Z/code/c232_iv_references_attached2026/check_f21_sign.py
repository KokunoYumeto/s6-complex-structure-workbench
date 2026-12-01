"""Fresh exposed F21 suspension-sign and affected page computation.

Source read first. No independent-proof credit. Generic arithmetic uses
v=y/sqrt(3), so v^2=(x^3-3*f*x+2*g)/3 over Q(t,x).
This bounded program checks the source/translation maps and page arithmetic;
it does not claim to rerun unrelated Todd–Coxeter or global Leray computations.
"""
from pathlib import Path
import sympy as S
import json
t,x=S.symbols('t x');f=1+8*t+40*t**2+48*t**3;g=1+12*t+84*t**2+280*t**3+504*t**4
cubic=(x**3-3*f*x+2*g)/3
assert S.expand(g*g-f**3+1728*t**7*(64*t*t+13*t+2))==0
def point_add(P,Q):
 a,b=P;c,d=Q
 m=S.cancel((a*a-f)/(2*b)) if P==Q else S.cancel((b-d)/(a-c))
 u=S.cancel(3*m*m-a-c);v=S.cancel(-b+m*(a-u))
 return u,v
G=(1+4*t,12*t*t);Q=point_add(G,G)
assert Q==(1+4*t+12*t*t,24*t**3)
assert S.cancel(G[1]**2-cubic.subs(x,G[0]))==0
assert S.cancel(Q[1]**2-cubic.subs(x,Q[0]))==0
R=point_add(point_add(Q,G),point_add(Q,Q))
assert S.cancel(R[0]+(140*t**3-609*t**2-420*t+92)/(t+10)**2)==0
assert S.cancel(R[1]**2-cubic.subs(x,R[0]))==0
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
  d=S.cancel(u.a*u.a-u.b*u.b*cubic);return E(u.a/d,-u.b/d)
 def __truediv__(u,v):
  if not isinstance(v,E):v=E(v)
  return u*v.inv()
 def __pow__(u,n):
  if n<0:return u.inv()**(-n)
  z=E(1)
  for _ in range(n):z=z*u
  return z
 def zero(u):return u.a==0 and u.b==0
def translate(P,T):
 a,b=P;c,d=T;m=(b-d)/(a-c);u=3*m*m-a-c;return u,-b+m*(a-u)
P=(E(x),E(0,1));Qf=(E(Q[0]),E(Q[1]));nQf=(E(Q[0]),E(-Q[1]))
for first,second in [(nQf,Qf),(Qf,nQf)]:
 target=translate(P,first)
 assert (3*target[1]**2-target[0]**3+3*f*target[0]-2*g).zero()
 back=translate(target,second)
 assert (back[0]-P[0]).zero() and (back[1]-P[1]).zero()
mat=S.Matrix([[-1,4],[-2,7]]);inv=S.Matrix([[7,-4],[2,-1]])
assert mat.det()==1 and mat*inv==S.eye(2)
assert (S.Matrix([[7,-4]])*mat)==S.Matrix([[1,0]])
e=4*7+8;chi=S.Rational(e,12);sig=-S.Rational(2,3)*e
hG=S.Rational(1,14);hR=4*49*hG;RO=(hR-2*chi)/2
line=-2*chi-2*RO;p1=3*sig;index=(p1-12*line)/24
assert (e,chi,sig,hR,RO,line,p1,index)==(36,3,-24,14,4,-14,-72,4)
out={'scope':'Fresh exposed bounded source/suspension and affected page arithmetic; unrelated global proof computations are not claimed.','source_G_v_coordinates':list(map(str,G)),'two_G_v_coordinates':list(map(str,Q)),'seven_G_x':str(R[0]),'generic_translation_by_minus_Q_and_plus_Q_are_inverse':True,'Hom_fibre_at_p':'M_(p+Q) -> M_p','suspension_and_inverse':['(p,z) -> (p-Q, lambda*a(p-Q)*z)','(p,z) -> (p+Q,z/(lambda*a(p)))'],'I7_valuation_and_unimodular_change':{'original':[7,-4],'new':[1,0],'determinant':1},'page':dict(Euler=e,chi=str(chi),signature=str(sig),height_R=str(hR),R_dot_O=str(RO),line_square=str(line),relative_p1=str(p1),physical_index=str(index))}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
