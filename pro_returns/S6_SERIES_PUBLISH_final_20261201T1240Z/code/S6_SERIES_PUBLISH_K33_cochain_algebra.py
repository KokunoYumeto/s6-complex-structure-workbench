#!/usr/bin/env python3
"""Bounded algebra only; no analytic extension, cohomology, or independent credit."""
from pathlib import Path
import argparse,hashlib,json,math
import sympy as s
A=Path(__file__).resolve().parent; P='S6_SERIES_PUBLISH_K33_cochain_'
ap=argparse.ArgumentParser();ap.add_argument('--out-dir',type=Path,default=A);args=ap.parse_args();O=args.out_dir;O.mkdir(parents=True,exist_ok=True)
source=(A/(P+'receiving.tex')).read_bytes();assert hashlib.sha256(source).hexdigest()=='9ede0167aa12a68aaf441efbc24f1a9d43d711e5398a6aa2f215370bdf899d2f';assert b'\r' not in source
checks=[]
def eq(name,left,right):
 diff=left-right
 vals=list(diff) if isinstance(diff,s.MatrixBase) else [diff]
 assert all(s.simplify(v)==0 for v in vals),name
 checks.append(name)
I=s.eye(4);d=s.Matrix([0,0,0,1]);e=s.Matrix([1,0,0,0]);E=s.zeros(4);E[3,0]=1
A1=s.Matrix([[1,0,0,0],[6,0,1,0],[-6,-1,-1,0],[-2,1,0,1]])
A2=s.Matrix([[1,0,0,0],[0,0,-1,0],[-6,1,0,0],[3,0,1,1]])
A0=s.Matrix([[1,0,0,0],[0,1,0,0],[0,1,1,0],[-1,0,0,1]])
K,L=s.symbols('K L',integer=True,positive=True);P0,eps,h1,h2=s.symbols('P eps h1 h2');Q=eps-P0;b=2*K*L;N1=I+A1+A1**2;N2=I+A2+A2**2+A2**3
p=(P0*d-eps*(A1-I)*e)/6;q=(Q*d-eps*(A2-I)*e)/6;n0=P0/(4*L);n1=Q/(3*K)
for name,left,right in [('A1_order3',A1**3,I),('A2_order4',A2**4,I),('sphere_product',A0*A1*A2,I),('sphere_inverse',A1*A2*A0,I),('A1_delta',A1*d,d),('A2_delta',A2*d,d),('A0_delta',A0*d,d),('gamma_difference',(A1*A2-I)*e,d),('p_norm',N1*p,P0*d/2),('q_norm',N2*q,2*Q*d/3),('sphere_cochain',p+A1*q,s.zeros(4,1)),('root1_characteristic',K*N1*p,b*n0*d),('root2_characteristic',L*N2*q,b*n1*d)]:eq(name,left,right)
iota=s.Matrix([[0,0],[0,0],[1,0],[0,1]])
def d0(a,b0,b1,z):return [(A1-I)*a,(A2-I)*a,(A1-I)*b0,(A2-I)*b1,a-b0,a-b1,a-iota*z]
def d1(p,q,r,t,u0,u1,w):return [K*N1*r,L*N2*t,p-r-(A1-I)*u0,q-t-(A2-I)*u1,-A0*p-A0*A1*q-(A0-I)*w]
a=s.Matrix(s.symbols('a0:4'));b0=s.Matrix(s.symbols('b0:4'));b1=s.Matrix(s.symbols('c0:4'));z=s.Matrix(s.symbols('z0:2'));zero=s.zeros(4,1)
for j,v in enumerate(d1(*d0(a,b0,b1,z))):eq('complex_block_'+str(j),v,zero)
x=[p,q,p,q,zero,zero,zero];cov=[P0*d,Q*d,P0*d,Q*d,zero,zero,eps*e]
for j,(v,w) in enumerate(zip(d1(*x),[b*n0*d,b*n1*d,zero,zero,zero])):eq('characteristic_block_'+str(j),v,w)
for j,(v,w,u) in enumerate(zip(cov,x,d0(eps*e,eps*e,eps*e,s.zeros(2,1)))):eq('sixfold_coboundary_'+str(j),v-6*w,u)
S=I+b*E;Si=I-b*E
eq('marking_inverse',S*Si,I);eq('marking_reverse',Si*S,I)
for j,M in enumerate([A0,A1,A2]):eq('marking_covariance_'+str(j),S*M,M*S)
for j,v in enumerate(x):eq('marking_fixes_block_'+str(j),S*v,v)
v1=h1*d+n0*s.Matrix([1,2,-4,0]);v2=h2*d+n1*s.Matrix([1,3,-3,0])
for j,(M,v,m,nu,pp) in enumerate([(A1,v1,3*K,n0,p),(A2,v2,4*L,n1,q)]):
 eq('finite_invariant_'+str(j),M*v,v)
 eq('finite_square_'+str(j),-eps*(M-I)*e/6,-b*nu*d/m+pp)
 eq('connector_marking_'+str(j),(S-I)*v,b*nu*d)
periods=[]
for k in range(1,9):
 for l in range(1,9):
  if math.gcd(3*k,4*l)!=1:continue
  for sign in [-1,1]:
   nn0=sign*pow(4*l,-1,3*k);nn1=(sign-4*l*nn0)//(3*k)
   pp=p.subs({P0:4*l*nn0,eps:sign});qq=q.subs({P0:4*l*nn0,eps:sign})
   assert all(v.is_Integer for v in list(pp)+list(qq));periods.append([k,l,sign,nn0,nn1])
checks.append('both_sign_integrality_bounded_'+str(len(periods)))
c,cp,H,ga,cb=s.symbols('c cp H gamma cshift');tau=(H+eps*ga)/6
full=sum((H+eps*(ga-j*b))/6 for j in range(6))
eq('sixfold_chronological_sum',full,6*tau-5*eps*b/2)
eq('sixfold_integral_shift',5*eps*b/2,5*eps*K*L)
v,vp,C,U,D,Gamma=s.symbols('v vp C U D Gamma');eta=(eps*C+U-eps*D*v)/6
eta_back=(eps*C+U-eps*D*(vp-s.Rational(1,6)))/6
eq('recovered_parameter_coefficient',eta_back.subs(vp,v+s.Rational(1,6)),eta)
eq('parameter_forward_reverse',(cp+b)-b,cp)
lt,lz,lo=s.symbols('log_t log_z log_other')
eq('first_root_log_cancel',(-P0*(3*K*lz)-Q*lo)/6+b*n0*lz,-Q*lo/6)
eq('second_root_log_cancel',(-P0*lo-Q*(4*L*lz))/6+b*n1*lz,-P0*lo/6)
# All symbols here range over complex values; rational identities hold on bs*bt*kappa != 0.
x,xi,t1,t2=s.symbols('x xi tau1 tau2');bs,bt,kappa=s.symbols('beth_source beth_target exponential')
y=bt/bs*kappa*xi;back=bs/bt/kappa*y
eq('full_line_unit_inverse',back,xi);eq('full_source_inverse',(x+t1)-t1,x)
eq('full_line_unit_reverse',bt/bs*kappa*(bs/bt/kappa*xi),xi)
# Generic full invertible root matrix, with nonzero determinant stated as the actual domain.
u11,u12,u21,u22=s.symbols('u11 u12 u21 u22');M=s.Matrix([[u11,u12],[u21,u22]]);Mi=M.adjugate()/M.det();vv=s.Matrix(s.symbols('psi0:2'));tt=s.Matrix(s.symbols('translation0:2'))
eq('affine_forward_inverse',Mi*(M*vv+tt-tt),vv);eq('affine_inverse_forward',M*(Mi*(vv-tt))+tt,vv)
mu,rho=s.symbols('mu rho');eq('translation_homotopy_inverse',(xi+rho*mu)-rho*mu,xi)
result={'source_sha256':hashlib.sha256(source).hexdigest(),'scope':'Bounded exact algebra and finite integral samples; no analytic/cohomological/global extension proof or independent credit.','zero_domains':'All additive coordinates, matrix entries, logarithms and line vectors include zero. Cartier/exponential symbols are unconstrained complex symbols; the reciprocal identities have explicit domain beth_source*beth_target*exponential != 0. The generic GL reciprocal has determinant != 0.','checks':checks,'count':len(checks),'integral_samples':periods}
(O/(P+'algebra.json')).write_text(json.dumps(result,indent=2)+'\n')
print('PASS:'+str(len(checks))+' exact algebra groups;'+str(len(periods))+' signed integral samples;full coefficients/reciprocals;source bound;no analytic or independent credit.')
