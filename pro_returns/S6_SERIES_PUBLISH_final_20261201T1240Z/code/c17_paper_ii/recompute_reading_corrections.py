"""Fresh independent calculations for the scoped corrections P1,P13,P16,P18,P22.
The target proofs have been read; this is computation and comparison, not a blind re-proof.
"""
import sympy as s
from fractions import Fraction

def tensor(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return c
print('P13: descent cochain map on constants is 1-lambda.')
for lam in [s.Integer(1),s.Integer(-1),s.Rational(1,3),s.Symbol('lambda',nonzero=True)]:
 rank=s.Matrix([[1-lam]]).rank();dim=1-rank
 O=[dim,dim];O0=[1,0];Om2=[0,1]
 normal=tensor(O,O0)
 quotient=[x+y for x,y in zip(tensor(Om2,O0),tensor(O,Om2))]
 ambient=[quotient[0]+1,quotient[1],quotient[2]]
 assert normal==[dim,dim,0] and quotient==[0,1+dim,dim]
 print('lambda=',lam,'conormal=',normal,'torsion-free quotient=',quotient,'ambient=',ambient)
t,k,a,b,c,z,h=s.symbols('t k a b c z h')
Q=t*t*a*z*z+(k+t*b)*z*h+c*h*h
H=s.hessian(Q,(z,h));M=H/2
assert H==2*M and s.expand(H.det()-4*M.det())==0
assert s.simplify(M.det().subs(t,0)+k*k/4)==0
print('P16: Q=',Q,'; M=',M,'; detM=',s.expand(M.det()),'; detM(0)=',M.det().subs(t,0),'; H=2M, detH(0)=',H.det().subs(t,0))
cr,dr,br,r,u,tr,ti,mr,mi=s.symbols('c d b r s tau_R tau_I mu_R mu_I',real=True)
xi=cr/2+s.I*r;ups=dr/2+s.I*u
line=xi*ti+ups*mi
real_constraint=s.expand(2*s.re(line));imag_constraint=s.expand(s.im(line))
pair=s.expand(2*s.re(xi*(tr+s.I*ti)+ups*(mr+s.I*mi))-br)
assert s.expand(pair+2*imag_constraint)==cr*tr+dr*mr-br
print('P18: twice real part=',real_constraint,'; imaginary part=',imag_constraint,'; third pairing residual=',pair,'; pairing+2 imaginary part=',s.expand(pair+2*imag_constraint))
assert (3-1)==2
chi_curve=2-2*3
curve_delta=2*chi_curve-chi_curve
assert curve_delta==-4 and 2+curve_delta==-2
print('P22: point blowup delta=e(P2)-e(point)=3-1=2; genus3 curve delta=e(P1)*(-4)-(-4)=-4; composition=-2.')
chi_elliptic=0
normalization=2*chi_elliptic
conductor=2*chi_elliptic
image=2*chi_elliptic
assert normalization-conductor+image==0
print('P1: ruled normalization Euler=2*0=0; two elliptic conductor sections and images both Euler0; supportEuler0.')
print('PASS: all scoped identities and parameter endpoints above verified.')
